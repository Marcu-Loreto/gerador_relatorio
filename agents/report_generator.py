#!/usr/bin/env python3
"""Report generator agent module"""

import json
import csv
from datetime import datetime
from pathlib import Path
from typing import Optional

from docx import Document
from langchain_core.messages import AIMessage, HumanMessage

from agents.cache import AgentCache
from agents.state import AgentState
from prompts.loader import get_prompt_loader


REPORT_OUTPUT_DIR = Path("relatorios")
REPORT_OUTPUT_DIR.mkdir(exist_ok=True)


def read_pdf_file(file_path: str) -> str:
    """Read PDF file content"""
    try:
        import PyPDF2

        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n\n"
            return text
    except ImportError:
        return "Arquivo PDF detectado, mas biblioteca PyPDF2 não está instalada"
    except Exception as e:
        return f"Erro ao ler PDF: {str(e)}"


def read_docx_file(file_path: str) -> str:
    """Read DOCX file content"""
    try:
        doc = Document(file_path)
        text = ""
        for para in doc.paragraphs:
            if para.text.strip():
                text += para.text + "\n"
        for table in doc.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text for cell in row.cells)
                text += row_text + "\n"
        return text
    except Exception as e:
        return f"Erro ao ler DOCX: {str(e)}"


def read_test_file(file_path: str) -> str:
    """Read and extract content from test file"""
    path = Path(file_path)
    content = ""

    try:
        if path.suffix.lower() == ".json":
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                content = json.dumps(data, indent=2, ensure_ascii=False)
        elif path.suffix.lower() == ".csv":
            with open(path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                content = json.dumps(rows, indent=2, ensure_ascii=False)
        elif path.suffix.lower() in [".txt", ".md"]:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
        elif path.suffix.lower() in [".xlsx", ".xls"]:
            try:
                import pandas as pd

                df = pd.read_excel(path)
                content = df.to_json(orient="records", force_ascii=False, indent=2)
            except ImportError:
                content = "Arquivo Excel detectado, mas pandas não está disponível"
        elif path.suffix.lower() == ".pdf":
            content = read_pdf_file(file_path)
        elif path.suffix.lower() == ".docx":
            content = read_docx_file(file_path)
        else:
            content = f"Arquivo: {path.name} (tipo não suportado: {path.suffix})"
    except Exception as e:
        content = f"Erro ao ler arquivo: {str(e)}"

    return content


def validate_content_sufficiency(
    content: str, file_name: str, model: str = None
) -> dict:
    """Check if content is sufficient for report generation"""
    llm = AgentCache.get_llm(model=model, temperature=0.1)

    prompt = f"""Analise o conteúdo do arquivo de dados para verificar se é suficiente para gerar um relatório técnico.

Arquivo: {file_name}
Conteúdo (primeiros 3000 caracteres):
{content[:3000]}

Responda em JSON com:
{{
    "suficiente": true/false,
    "tipo_conteudo": "json_tabela/texto_livre/csv/misto/indeterminado",
    "campos_encontrados": ["lista de campos/colunas identificados"],
    "problemas": ["lista de problemas ou lacunas encontradas"],
    "sugestoes": ["sugestões para melhorar os dados"]
}}"""

    try:
        response = llm.invoke(prompt)
        result = json.loads(response.content)
        return result
    except:
        return {
            "suficiente": len(content) > 100,
            "tipo_conteudo": "indeterminado",
            "campos_encontrados": [],
            "problemas": ["Não foi possível analisar automaticamente"],
            "sugestoes": [],
        }


def extract_report_info(user_input: str, state: AgentState) -> AgentState:
    """Extract report information from user input - seguindo as 4 perguntas do prompt"""
    report_data = state.get("report_data", {})
    lower = user_input.lower()
    existing_test_file = report_data.get("test_file")

    # Seguindo a ordem do prompt: OBJETIVO -> PRODUTO -> DADOS -> PÚBLICO

    if not report_data.get("objetivo"):
        # Primeira pergunta era OBJETIVO
        if any(
            kw in lower
            for kw in [
                "validar",
                "qualidade",
                "analisar",
                "avaliar",
                "apresentar",
                "documentar",
            ]
        ):
            report_data["objetivo"] = "Validar e analisar a qualidade do sistema"
        else:
            report_data["objetivo"] = user_input[:50]

    elif not report_data.get("produto"):
        # Segunda pergunta era PRODUTO - preservar objetivo existente
        if "sisu" in lower:
            report_data["produto"] = "Chatbot SISU"
        elif "chatbot" in lower:
            report_data["produto"] = "Chatbot"
        else:
            # Usar input do usuário como produto se não识别
            if user_input and len(user_input) < 50:
                report_data["produto"] = user_input

    elif not report_data.get("dados_entrada"):
        # Terceira pergunta era DADOS DE ENTRADA - preservar objetivo e produto
        if report_data.get("test_file"):
            report_data["dados_entrada"] = (
                f"Arquivo carregado: {Path(report_data.get('test_file')).name}"
            )
        else:
            report_data["dados_entrada"] = user_input

    elif not report_data.get("publico"):
        # Quarta pergunta era PÚBLICO - preservar dados anteriores
        if any(kw in lower for kw in ["c-level", "ceo", "diretores"]):
            report_data["publico"] = "C-Level"
        elif any(
            kw in lower
            for kw in ["equipe técnica", "equipe de", "dev", "desenvolvedor"]
        ):
            report_data["publico"] = "Equipe Técnica"
        elif "stakeholder" in lower:
            report_data["publico"] = "Stakeholders"
        else:
            report_data["publico"] = "Equipe Técnica"

    # NÃO sobrescrever com dados do arquivo quando já há respostas do usuário
    # Remover dados de entrada grandes do report_data para evitar sobrescrita
    if (
        "conteudo_arquivo" in report_data
        and len(report_data.get("conteudo_arquivo", "")) > 1000
    ):
        # Manter só resumo se já temos respostas do usuário
        if any(
            [
                report_data.get("objetivo"),
                report_data.get("produto"),
                report_data.get("publico"),
            ]
        ):
            report_data["conteudo_arquivo"] = report_data.get("conteudo_arquivo", "")[
                :500
            ]

    if existing_test_file and "test_file" not in report_data:
        report_data["test_file"] = existing_test_file

    state["report_data"] = report_data
    return state


def ask_user_questions(state: AgentState, validation_result: dict) -> AgentState:
    """Generate questions for user based on validation result"""
    report_data = state.get("report_data", {})
    messages = state.get("messages", [])

    missing_info = []

    if not report_data.get("objetivo"):
        missing_info.append("objetivo")
    if not report_data.get("produto"):
        missing_info.append("produto")
    if not report_data.get("tipo_relatorio"):
        missing_info.append("tipo_relatorio")
    if not report_data.get("publico"):
        missing_info.append("publico")

    if validation_result.get("problemas"):
        for problema in validation_result["problemas"]:
            missing_info.append(f"problema: {problema}")

    questions_text = (
        "Para gerar um relatório completo, preciso de algumas informações:\n\n"
    )

    if "objetivo" in missing_info:
        questions_text += "🎯 **Qual é o objetivo do relatório?**\n"
        questions_text += "   (ex: validar qualidade do produto, apresentar resultados de testes, analisar desempenho)\n\n"

    if "produto" in missing_info:
        questions_text += "💡 **Qual produto/sistema será analisado?**\n"
        questions_text += (
            "   (ex: Chatbot SISU, API de pagamentos, Sistema de login)\n\n"
        )

    if "tipo_relatorio" in missing_info:
        questions_text += "📋 **Que tipo de relatório você deseja?**\n"
        questions_text += "   (ex: Relatório técnico de testes, Relatório executivo, Análise de qualidade)\n\n"

    if "detalhes" in missing_info or validation_result.get("sugestoes"):
        questions_text += "📝 **Há algum detalhe específico que você gostaria de ver no relatório?**\n"
        if validation_result.get("sugestoes"):
            questions_text += f"   (Sugestão baseada nos dados: {validation_result['sugestoes'][0]})\n\n"

    if "publico" in missing_info:
        questions_text += "👥 **Qual é o público-alvo do relatório?**\n"
        questions_text += "   (ex: C-Level, equipe técnica, stakeholders, clientes)\n\n"

    messages.append(
        AIMessage(
            content=questions_text, additional_kwargs={"agent_name": "report_generator"}
        )
    )
    state["messages"] = messages
    state["report_status"] = "collecting"

    return state


def generate_report(state: AgentState) -> AgentState:
    """Generate technical report using technical-report-generator skill"""
    report_data = state.get("report_data", {})
    messages = state.get("messages", [])
    selected_model = state.get("selected_model")

    # Verificar as 4 informações necessárias (OBJETIVO, PRODUTO, DADOS, PÚBLICO)
    required = ["objetivo", "produto", "dados_entrada", "publico"]
    missing = [k for k in required if not report_data.get(k)]

    if missing:
        state["report_status"] = "collecting"
        messages.append(
            AIMessage(
                content=f"Faltam informações: {', '.join(missing)}",
                additional_kwargs={"agent_name": "report_generator"},
            )
        )
        state["messages"] = messages
        return state

    test_file = report_data.get("test_file")
    content = ""
    validation = None

    if test_file:
        content = read_test_file(test_file)
        report_data["conteudo_arquivo"] = content[:5000]

        validation = validate_content_sufficiency(
            content, test_file or "sem arquivo", selected_model
        )
        report_data["validacao"] = validation

        if not validation.get("suficiente"):
            messages.append(
                AIMessage(
                    content=f"⚠️ **Atenção**: O conteúdo do arquivo pode não ser suficiente para um relatório completo.\n\n"
                    f"Problemas identificados: {validation.get('problemas', [])}\n\n"
                    f"Deseja continuar mesmo assim ou fornecer dados adicionais?"
                )
            )
            state["messages"] = messages
            state["report_data"] = report_data
            return state

    llm = AgentCache.get_llm(model=selected_model, temperature=0.55)

    # Carregar skill do prompt
    loader = get_prompt_loader()
    skill_prompt = loader.get_report_generator()

    # Criar contexto com dados específicos do usuário
    dados_contexto = f"""
## 📋 DADOS ESPECÍFICOS DO RELATÓRIO

### Informações Coletadas:
- **Objetivo**: {report_data["objetivo"]}
- **Produto/Sistema**: {report_data["produto"]}
- **Dados de Entrada**: {report_data.get("dados_entrada", "Não especificado")}
- **Público-alvo**: {report_data["publico"]}

### Conteúdo do Arquivo Carregado:
{content[:10000] if content else "Nenhum arquivo carregado"}

### Validação dos Dados:
- Tipo de conteúdo: {validation.get("tipo_conteudo", "indeterminado") if validation else "N/A"}
- Campos encontrados: {validation.get("campos_encontrados", []) if validation else []}

---

## 🚀 TAREFA: Gere o relatório técnico

Siga os princípios da skill acima estruturando o relatório com base nos dados fornecidos.
Priorize insights acionáveis, clareza executiva e.visualização (tabelas, gráficos quando aplicável).
"""

    prompt = f"{skill_prompt}\n\n{dados_contexto}"

    try:
        response = llm.invoke(prompt)
        report_content = response.content

        date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_product = "".join(
            c for c in report_data.get("produto", "relatorio") if c.isalnum()
        )[:30]

        # Gerar primeiro em MD (para melhor formatação de tabelas)
        md_filename = f"relatorio_tecnico_{safe_product}_{date_str}.md"
        md_filepath = REPORT_OUTPUT_DIR / md_filename

        with open(md_filepath, "w", encoding="utf-8") as f:
            f.write(f"# Relatório Técnico - {report_data['produto']}\n\n")
            f.write(f"**Data**: {datetime.now().strftime('%Y-%m-%d')}\n")
            f.write(f"**Objetivo**: {report_data['objetivo']}\n")
            f.write(
                f"**Dados de entrada**: {report_data.get('dados_entrada', 'Não especificado')}\n"
            )
            f.write(f"**Público**: {report_data['publico']}\n\n---\n\n")
            f.write(report_content)

        # Converter para DOCX
        docx_filename = f"relatorio_tecnico_{safe_product}_{date_str}.docx"
        docx_filepath = REPORT_OUTPUT_DIR / docx_filename

        doc = Document()
        doc.add_heading(f"Relatório Técnico - {report_data['produto']}", 0)
        doc.add_paragraph(f"Data: {datetime.now().strftime('%Y-%m-%d')}")
        doc.add_paragraph(f"Objetivo: {report_data['objetivo']}")
        doc.add_paragraph(
            f"Dados de entrada: {report_data.get('dados_entrada', 'Não especificado')}"
        )
        doc.add_paragraph(f"Público: {report_data['publico']}")
        doc.add_paragraph("")

        for line in report_content.split("\n"):
            if line.strip().startswith("#"):
                level = line.count("#")
                text = line.replace("#", "").strip()
                doc.add_heading(text, level)
            elif line.strip():
                doc.add_paragraph(line)

        doc.save(docx_filepath)

        # Converter para PDF (usando reportlab que já deve estar instalado)
        pdf_filename = f"relatorio_tecnico_{safe_product}_{date_str}.pdf"
        pdf_filepath = REPORT_OUTPUT_DIR / pdf_filename

        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.platypus import (
                SimpleDocTemplate,
                Paragraph,
                Spacer,
                PageBreak,
            )
            from reportlab.lib.units import inch
            from reportlab.lib.enums import TA_LEFT, TA_CENTER

            doc_pdf = SimpleDocTemplate(
                str(pdf_filepath),
                pagesize=A4,
                leftMargin=1 * inch,
                rightMargin=1 * inch,
            )
            styles = getSampleStyleSheet()

            # Criar estilos personalizados
            title_style = ParagraphStyle(
                "CustomTitle",
                parent=styles["Title"],
                fontSize=18,
                textColor="#1f77b4",
                alignment=TA_CENTER,
                spaceAfter=12,
            )

            heading_style = ParagraphStyle(
                "CustomHeading",
                parent=styles["Heading2"],
                fontSize=14,
                textColor="#2c3e50",
                spaceBefore=12,
                spaceAfter=6,
            )

            story = []

            # Título
            story.append(
                Paragraph(f"Relatório Técnico - {report_data['produto']}", title_style)
            )
            story.append(Spacer(1, 0.2 * inch))

            # Metadados
            meta_style = styles["Normal"]
            story.append(
                Paragraph(
                    f"<b>Data:</b> {datetime.now().strftime('%Y-%m-%d')}", meta_style
                )
            )
            story.append(
                Paragraph(f"<b>Objetivo:</b> {report_data['objetivo']}", meta_style)
            )
            story.append(
                Paragraph(
                    f"<b>Dados de entrada:</b> {report_data.get('dados_entrada', 'Não especificado')}",
                    meta_style,
                )
            )
            story.append(
                Paragraph(f"<b>Público:</b> {report_data['publico']}", meta_style)
            )
            story.append(Spacer(1, 0.3 * inch))

            # Separador
            story.append(Paragraph("<hr/>", meta_style))
            story.append(Spacer(1, 0.2 * inch))

            # Adicionar conteúdo do relatório
            for para in report_content.split("\n"):
                if para.strip():
                    if para.startswith("##"):
                        story.append(
                            Paragraph(para.replace("##", "").strip(), heading_style)
                        )
                    elif para.startswith("#"):
                        story.append(
                            Paragraph(para.replace("#", "").strip(), styles["Heading1"])
                        )
                    else:
                        story.append(Paragraph(para, meta_style))
                    story.append(Spacer(1, 0.1 * inch))

            doc_pdf.build(story)
            pdf_generated = True
        except Exception as pdf_err:
            print(f"Nota: Erro ao gerar PDF: {pdf_err}")
            pdf_generated = False

        state["report_status"] = "completed"
        state["report_output"] = str(docx_filepath)
        state["report_output_md"] = str(md_filepath)
        state["report_output_pdf"] = str(pdf_filepath) if pdf_generated else None

        msg = f"✅ **Relatório técnico gerado com sucesso!**\n\n"
        msg += f"📄 **Arquivos salvos**:\n"
        msg += f"- 📝 **Markdown**: `{md_filepath.name}` (formatação completa)\n"
        msg += f"- 📄 **DOCX**: `{docx_filepath.name}`\n"
        if pdf_generated:
            msg += f"- 📑 **PDF**: `{pdf_filepath.name}`\n"
        msg += f"\nPasta: `{REPORT_OUTPUT_DIR}`\n\n"
        msg += (
            f"Deseja que eu apresente um resumo do conteúdo ou faça alguma modificação?"
        )

        messages.append(
            AIMessage(content=msg, additional_kwargs={"agent_name": "report_generator"})
        )

    except Exception as e:
        state["report_status"] = "error"
        state["error"] = str(e)
        messages.append(
            AIMessage(
                content=f"❌ Erro ao gerar relatório: {str(e)}",
                additional_kwargs={"agent_name": "report_generator"},
            )
        )

    state["messages"] = messages
    state["report_data"] = report_data
    return state


def report_generator_agent(user_input: str, state: AgentState) -> AgentState:
    """Report generator - collects info then generates using LLM"""
    messages = state.get("messages", [])
    report_data = state.get("report_data", {})
    loader = get_prompt_loader()
    prompt_text = loader.get_report_generator()

    test_file = report_data.get("test_file")

    # Get selected model from state
    selected_model = state.get("selected_model")

    # Primeira vez: ler arquivo e analisar conteúdo
    if test_file and not report_data.get("conteudo_lido"):
        content = read_test_file(test_file)
        report_data["conteudo_arquivo"] = content
        report_data["conteudo_lido"] = True

        validation = validate_content_sufficiency(
            content, Path(test_file).name, selected_model
        )
        report_data["validacao"] = validation

        # Primeira pergunta: OBJETIVO
        analysis_msg = f"""📄 **Arquivo analisado: `{Path(test_file).name}`**

O documento foi carregado com sucesso. Vou analisar o conteúdo e fazer algumas perguntas para gerar o relatório.

---

**1️⃣ Pergunta 1/4 - OBJETIVO**

Qual é o objetivo deste relatório técnico?

💡 *Exemplos: validar qualidade do sistema, apresentar resultados de testes, documentar requisitos, analisar performance*"""

        messages.append(
            AIMessage(
                content=analysis_msg,
                additional_kwargs={"agent_name": "report_generator"},
            )
        )
        state["messages"] = messages
        state["report_data"] = report_data
        state["report_status"] = "collecting"
        return state

        messages.append(
            AIMessage(
                content=response.content,
                additional_kwargs={"agent_name": "report_generator"},
            )
        )
        state["messages"] = messages
        state["report_data"] = report_data
        state["report_status"] = "collecting"
        return state

    # Verificar se faltam informações (após respostas do usuário)
    # Usar perguntas FIXAS sequenciais como no prompt
    if not report_data.get("produto"):
        # Segunda pergunta: PRODUTO
        question_msg = """**2️⃣ Pergunta 2/4 - PRODUTO/SISTEMA**

Qual produto/sistema será analisado?

💡 *Exemplos: Chatbot SISU, API de Pagamentos, Sistema de Gestão*"""
        messages.append(
            AIMessage(
                content=question_msg,
                additional_kwargs={"agent_name": "report_generator"},
            )
        )
        state["messages"] = messages
        state["report_status"] = "collecting"
        return state

    if not report_data.get("dados_entrada"):
        # Terceira pergunta: DADOS DE ENTRADA
        question_msg = """**3️⃣ Pergunta 3/4 - DADOS DE ENTRADA**

Quais são os dados de entrada para o relatório?

💡 *Opções: Resultados de testes (JSON/CSV), Documentos de requisitos, Evidências (logs/métricas)*"""
        messages.append(
            AIMessage(
                content=question_msg,
                additional_kwargs={"agent_name": "report_generator"},
            )
        )
        state["messages"] = messages
        state["report_status"] = "collecting"
        return state

    if not report_data.get("publico"):
        # Quarta pergunta: PÚBLICO
        question_msg = """**4️⃣ Pergunta 4/4 - PÚBLICO-ALVO**

Qual é o público-alvo deste relatório?

💡 *Exemplos: C-Level (diretores), Equipe técnica, Stakeholders, Clientes*"""
        messages.append(
            AIMessage(
                content=question_msg,
                additional_kwargs={"agent_name": "report_generator"},
            )
        )
        state["messages"] = messages
        state["report_status"] = "collecting"
        return state

    # Todas informações coletadas
    state["report_status"] = "generating"
    messages.append(
        AIMessage(
            content="✅ Todas as informações coletadas! Gerando relatório técnico..."
        )
    )

    state["messages"] = messages
    state["report_data"] = report_data
    return state
