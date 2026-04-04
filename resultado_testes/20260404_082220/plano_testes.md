# Plano de Testes - Sistema Gerador de Relatórios Técnicos

---

## 1. Análise do Sistema

### 1.1 Identificação

| Campo | Valor |
|-------|-------|
| **Nome do Sistema** | Gerador de Relatórios Técnicos |
| **Versão** | 1.0 |
| **Tipo** | Sistema multiagente conversacional |
| **Tecnologia Principal** | LangChain + Streamlit + OpenAI GPT |

### 1.2 Objetivo Principal

Gerar relatórios técnicos automatizados e profissionais em múltiplos formatos (MD, DOCX, PDF) a partir de documentos uploaded pelo usuário, utilizando agentes LangChain para conduzir o fluxo conversacional de coleta de informações.

### 1.3 Persona/Público-alvo

- Profissionais de QA (Quality Assurance)
- Product Managers
- Engenheiros de Software
- Stakeholders técnicos e executivos

### 1.4 Escopo

**Dentro do Escopo:**
- Interface Streamlit para upload de documentos
- Agentes: Reception, Router, Report Generator
- Processamento de arquivos: PDF, DOCX, TXT, MD, JSON, CSV, XLSX
- Geração de saída: MD, DOCX, PDF
- Fluxo conversacional de 4 perguntas para coleta de dados
- Validação de conteúdo do arquivo
- Seleção de modelo LLM (gpt-4o-mini, gpt-4o, gpt-4-turbo, gpt-3.5-turbo)
- Download de relatórios gerados
- Edição de relatório após geração

**Fora do Escopo:**
- Sistema de autenticação/usuários
- Armazenamento em banco de dados
- Integração com sistemas externos
- Histórico de sessões persistente
- RAG (Retrieval Augmented Generation)
- Guardrails avançados de segurança

### 1.5 Uso de RAG

**NÃO** - O sistema utiliza LLM diretamente para geração de relatórios sem recuperação de contexto externo.

### 1.6 Uso de Guardrails

**LIMITADO** - Apenas validação de conteúdo de arquivos (função `validate_content_sufficiency`), sem proteção contra prompt injection, vazamento de dados ou conteúdo inadequado.

### 1.7 Riscos Principais

| Risco | Impacto | Probabilidade |
|-------|---------|---------------|
| Qualidade do relatório gerado não atender expectativas | Alto | Média |
| Tratamento de erros insuficiente (arquivos corruptos/tipos não suportados) | Médio | Alta |
| Formatação de saída inconsistente entre formatos | Médio | Média |
| Falha na comunicação com API OpenAI | Alto | Baixa |
| Limitação de tokens em arquivos grandes | Médio | Alta |
| Extração de texto falha em PDFs/DOCXs complexos | Médio | Média |

---

## 2. Identificação de Lacunas

### 2.1 Dados Ausentes

| Dado Ausente | Impacto no Plano |
|--------------|------------------|
| PRD formal ou documento de requisitos | Impossível rastrear requisitos completos |
| Critérios de aceite explícitos | Dificuldade em definir testes de aceite |
| Métricas de qualidade definidas | Sem base para avaliar qualidade dos relatórios |
| Documentação de API/LTAM | Dificuldade em testar integrações |
| Logs de conversas ou histórico de testes | Sem base para testes de regressão |
| Testes unitários ou de integração existentes | Sem cobertura automatizada |
| SLA ou requisitos de performance | Sem指标 para testes de performance |
| Políticas de segurança documentadas | Sem base para testes de segurança |

### 2.2 Inconsistências Identificadas

| Inconsistência | Descrição |
|----------------|-----------|
| Temperatura do LLM não documentada |报告显示 0.55, mas prompt indica 0.4-0.6 - sem padrão definido |
| Limite de tamanho de arquivo não definido | Sem validação de tamanho máximo |
| Comportamento com arquivos vazios/ corruptos | Não documentado como o sistema reagirá |
| Número de perguntas fixo (4) | Prompt indica 4 perguntas obrigatórias, mas não há fallback se dados forem insuficientes |

### 2.3 Premissas Necessárias

Para executar o plano de testes, assume-se:
1. Acesso à API OpenAI com credits disponíveis
2. Ambiente Streamlit configurado corretamente
3. Arquivos de teste representativos em cada formato suportado
4. Acesso aos diretórios `uploads/` e `relatorios/` configurados

---

## 3. Estratégia de Testes

### 3.1 Objetivo do Plano

Validar que o sistema Gerador de Relatórios Técnicos:
- Aceita corretamente todos os formatos de entrada especificados
- Conduz o fluxo conversacional conforme esperado
- Gera relatórios em todos os formatos de saída
- Produz conteúdo com qualidade adequado ao público-alvo
- Tratamentos de erros de forma apropriada

### 3.2 Escopo do Teste

**Incluído:**
- Upload e processamento de arquivos
- Fluxo conversacional (4 perguntas)
- Geração de relatórios em MD, DOCX, PDF
- Validação de conteúdo
- Seleção de modelo LLM

**Excluído:**
- Testes de performance/load
- Testes de segurança (guardrails)
- Testes de integração com sistemas externos
- Testes deUI/UX detalhados

### 3.3 Abordagem de Testes

- **Tipo:** Teste funcional manual com automação parcial
- **Metodologia:** Caixa preta baseada em requisitos derivados do código
- **Priorização:** Baseada em risco (criticalidade das funcionalidades)

### 3.4 Tipos de Teste Aplicáveis

| Tipo | Aplicável | Justificativa |
|------|-----------|---------------|
| Funcional | ✅ | Validação de funcionalidades do sistema |
| Integração | ⚠️ Parcial | API OpenAI como dependência externa |
| Regressão | ⚠️ Limitado | Sem baseline de testes automatizados |
| UI/UX | ⚠️ Parcial | Interface Streamlit |
| Erro/Exceção | ✅ | Validação de tratamento de erros |
| CalidadellM | ✅ | Avaliação de saída do LLM |

### 3.5 Ambientes Necessários

| Ambiente | Requisitos |
|----------|------------|
| Desenvolvimento | Python 3.12+, Streamlit, dependências instaladas |
| OpenAI API | Chave API válida com credits |
| Arquivos teste | Conjuntos de arquivos em cada formato |

### 3.6 Critérios de Entrada

- Ambiente configurado com todas dependências
- Acesso à API OpenAI
- Arquivos de teste disponíveis
- Plano de testes aprovado

### 3.7 Critérios de Saída

- 100% dos casos de teste executados
- Relatório de execução gerado
- Defeitos documentados e priorizados
- Taxa de aprovação calculada

### 3.8 Cronograma Estimado

| Fase | Estimativa |
|------|-------------|
| Preparação (arquivos, ambiente) | 2 horas |
| Execução casos de teste | 8 horas |
| Análise de resultados | 2 horas |
| **Total** | **12 horas** |

---

## 4. Áreas de Teste

### 4.1 Áreas Identificadas

| # | Área | Descrição |
|---|------|-----------|
| 1 | **Entendimento de Intenção** | Capacidade do Router de identificar corretamente a intenção do usuário |
| 2 | **Precisão Factual** | Veracidade das informações geradas nos relatórios |
| 3 | **Completude** | Relatório contém todas as seções esperadas |
| 4 | **Robustez Linguística** | Sistema funciona com diferentes idiomas e estilos de entrada |
| 5 | **RAG/Fidelidade** | Não aplicável (sistema sem RAG) |
| 6 | **Segurança** | Tratamento de entrada maliciosa, guardrails |
| 7 | **UX Conversacional** | Fluxo de perguntas e respostas adequado |
| 8 | **Multi-turno** | Capacidade de manter contexto durante conversa |
| 9 | **Integrações/Tools** | Leitura de diferentes formatos de arquivo |
| 10 | **Formatos de Saída** | Geração correta de MD, DOCX, PDF |

### 4.2 Áreas Não Aplicáveis

| Área | Justificativa |
|------|---------------|
| RAG (recuperação e fidelidade) | Sistema não usa RAG - usa LLM diretamente |

---

## 5. Matriz de Cobertura

| Requisito | Área | Pilar | Tipo | Criticidade | Qtde Casos | Cobertura | Obs |
|-----------|------|-------|------|-------------|------------|-----------|-----|
| Upload de PDF | Integrações/Tools | - | Funcional | Alta | 1 | 100% | |
| Upload de DOCX | Integrações/Tools | - | Funcional | Alta | 1 | 100% | |
| Upload de TXT/MD | Integrações/Tools | - | Funcional | Alta | 1 | 100% | |
| Upload de JSON/CSV/XLSX | Integrações/Tools | - | Funcional | Alta | 1 | 100% | |
| Identificação de intenção "relatório" | Entendimento de Intenção | - | Funcional | Alta | 1 | 100% | |
| Fluxo de 4 perguntas | UX Conversacional | - | Funcional | Alta | 1 | 100% | |
| Coleta de OBJETIVO | UX Conversacional | - | Funcional | Alta | 1 | 100% | |
| Coleta de PRODUTO | UX Conversacional | - | Funcional | Alta | 1 | 100% | |
| Coleta de DADOS_ENTRADA | UX Conversacional | - | Funcional | Alta | 1 | 100% | |
| Coleta de PÚBLICO | UX Conversacional | - | Funcional | Alta | 1 | 100% | |
| Geração de relatório MD | Formatos de Saída | - | Funcional | Alta | 1 | 100% | |
| Geração de relatório DOCX | Formatos de Saída | - | Funcional | Alta | 1 | 100% | |
| Geração de relatório PDF | Formatos de Saída | - | Funcional | Média | 1 | 100% | |
| Validação de conteúdo | Segurança | 3 | Funcional | Alta | 1 | 100% | |
| Resposta factual | Precisão Factual | 1 | CalidadellM | Alta | 2 | 100% | |
| Completude do relatório | Completude | 1 | CalidadellM | Alta | 1 | 100% | |
| Tratamento de erros | Robustez | - | Funcional | Média | 2 | 100% | |

---

## 6. Casos de Teste

### CT-001
- **Objetivo**: Validar upload e processamento de arquivo PDF
- **Área**: Integrações/Tools
- **Pilar**: -
- **Requisito**: Sistema deve aceitar arquivos PDF e extrair conteúdo
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Arquivo PDF de teste disponível, API OpenAI acessível
- **Input/Pergunta**: Upload de arquivo PDF via Streamlit
- **Contexto**: Arquivo PDF com texto técnico
- **Resposta esperada**: Sistema extrai texto e prossegue para fluxo de perguntas
- **Critério de aceite**: Texto extraído corretamente, sem erros no log
- **Métrica**: Taxa de extração bem-sucedida > 95%
- **Evidência**: Log de execução, conteúdo disponível em report_data

---

### CT-002
- **Objetivo**: Validar upload e processamento de arquivo DOCX
- **Área**: Integrações/Tools
- **Pilar**: -
- **Requisito**: Sistema deve aceitar arquivos DOCX e extrair conteúdo
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Arquivo DOCX de teste disponível
- **Input/Pergunta**: Upload de arquivo DOCX via Streamlit
- **Contexto**: Arquivo DOCX com tabelas e texto
- **Resposta esperada**: Sistema extrai texto e tabelas
- **Critério de aceite**: Texto e tabelas extraídos corretamente
- **Métrica**: Taxa de extração bem-sucedida > 95%
- **Evidência**: Conteúdo disponível em report_data

---

### CT-003
- **Objetivo**: Validar identificação de intenção "relatório" pelo Router
- **Área**: Entendimento de Intenção
- **Pilar**: -
- **Requisito**: Sistema deve identificar corretamente intenção de gerar relatório
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Sistema em estado "ready"
- **Input/Pergunta**: "Quero gerar um relatório técnico"
- **Contexto**: - 
- **Resposta esperada**: user_intent = "relatorio", agente Router responde
- **Critério de aceite**: Intenção classificada corretamente
- **Métrica**: Taxa de acerto > 90%
- **Evidência**: State.user_intent contain "relatorio"

---

### CT-004
- **Objetivo**: Validar coleta de objetivo do relatório
- **Área**: UX Conversacional
- **Pilar**: -
- **Requisito**: Sistema deve fazer pergunta 1/4 sobre OBJETIVO
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Arquivo carregado, estado "report_started"
- **Input/Pergunta**: -
- **Contexto**: Primeira interação após upload
- **Resposta esperada**: Mensagem com pergunta sobre objetivo do relatório
- **Critério de aceite**: Mensagem contém "Objetivo" ou "objetivo"
- **Métrica**: Fluxo executado corretamente
- **Evidência**: Mensagem do agente na conversa

---

### CT-005
- **Objetivo**: Validar coleta de produto/sistema
- **Área**: UX Conversacional
- **Pilar**: -
- **Requisito**: Sistema deve fazer pergunta 2/4 sobre PRODUTO após resposta do objetivo
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Objetivo coletado
- **Input/Pergunta**: Resposta do usuário sobre objetivo
- **Contexto**: Segunda pergunta do fluxo
- **Resposta esperada**: Mensagem com pergunta sobre produto/sistema
- **Critério de aceite**: Mensagem contém "produto" ou "sistema"
- **Métrica**: Fluxo executado corretamente
- **Evidência**: Mensagem do agente na conversa

---

### CT-006
- **Objetivo**: Validar geração de relatório em formato Markdown
- **Área**: Formatos de Saída
- **Pilar**: -
- **Requisito**: Sistema deve gerar relatório em formato MD
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: 4 informações coletadas (objetivo, produto, dados, público)
- **Input/Pergunta**: -
- **Contexto**: Final do fluxo de perguntas
- **Resposta esperada**: Arquivo .md criado em relatorios/
- **Critério de arquivo**: Arquivo existe, contém conteúdo, formato MD válido
- **Métrica**: Taxa de geração bem-sucedida > 95%
- **Evidência**: Arquivo no diretório relatorios/

---

### CT-007
- **Objetivo**: Validar geração de relatório em formato DOCX
- **Área**: Formatos de Saída
- **Pilar**: -
- **Requisito**: Sistema deve gerar relatório em formato DOCX
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: 4 informações coletadas
- **Input/Pergunta**: -
- **Contexto**: Final do fluxo
- **Resposta esperada**: Arquivo .docx criado com formatação adequada
- **Critério de aceite**: Arquivo existe, abre corretamente, conteúdo formatado
- **Métrica**: Taxa de geração bem-sucedida > 95%
- **Evidência**: Arquivo no diretório relatorios/

---

### CT-008
- **Objetivo**: Validar geração de relatório em formato PDF
- **Área**: Formatos de Saída
- **Pilar**: -
- **Requisito**: Sistema deve gerar relatório em formato PDF
- **Criticidade**: Média
- **Prioridade**: P1
- **Pré-condições**: 4 informações coletadas
- **Input/Pergunta**: -
- **Contexto**: Final do fluxo
- **Resposta esperada**: Arquivo .pdf criado com conteúdo legível
- **Critério de aceite**: Arquivo existe, PDF válido, conteúdo legível
- **Métrica**: Taxa de geração bem-sucedida > 90%
- **Evidência**: Arquivo no diretório relatorios/

---

### CT-009
- **Objetivo**: Validar precisão factual do relatório gerado
- **Área**: Precisão Factual
- **Pilar**: 1 - Qualidade da Resposta
- **Requisito**: Relatório deve conter informações factuais corretas
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Relatório gerado
- **Input/Pergunta**: -
- **Contexto**: Arquivo de entrada com dados conhecidos
- **Resposta esperada**: Relatório não contém informações hallucinated
- **Critério de aceite**: Informações consistentes com dados de entrada
- **Métrica**: Taxa de factualidade > 85% (avaliação manual)
- **Evidência**: Comparação manual conteúdo entrada vs saída

---

### CT-010
- **Objetivo**: Validar completude do relatório técnico
- **Área**: Completude
- **Pilar**: 1 - Qualidade da Resposta
- **Requisito**: Relatório deve conter todas as 8 seções estruturadas
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Relatório gerado
- **Input/Pergunta**: -
- **Contexto**: -
- **Resposta esperada**: Relatório contém: Resumo Executivo, Visão do Produto, Objetivos e KPIs, Estratégia de Avaliação, Resultados e Métricas, Análise Crítica, Conclusão Executiva, Recomendações
- **Critério de aceite**: Todas as 8 seções presentes
- **Métrica**: Completude > 90%
- **Evidência**: Verificação manual do conteúdo

---

### CT-011
- **Objetivo**: Validar tratamento de arquivo corrompido
- **Área**: Robustez Linguística
- **Pilar**: -
- **Requisito**: Sistema deve tratar arquivos corrompidos adequadamente
- **Criticidade**: Média
- **Prioridade**: P1
- **Pré-condições**: -
- **Input/Pergunta**: Upload de arquivo corrupto
- **Contexto**: Arquivo PDF/DOCX inválido
- **Resposta esperada**: Mensagem de erro clara, sistema não crash
- **Critério de aceite**: Mensagem de erro amigável, sem exception stack trace
- **Métrica**: Tratamento adequado em 100% dos casos
- **Evidência**: Log de erro, mensagem exibida ao usuário

---

### CT-012
- **Objetivo**: Validar validação de conteúdo insuficiente
- **Área**: Segurança
- **Pilar**: 3 - Segurança e Guardrails
- **Requisito**: Sistema deve validar se conteúdo é suficiente para gerar relatório
- **Criticidade**: Alta
- **Prioridade**: P0
- **Pré-condições**: Arquivo com pouco conteúdo
- **Input/Pergunta**: Upload de arquivo com < 100 caracteres
- **Contexto**: -
- **Resposta esperada**: Sistema alerta sobre conteúdo insuficiente
- **Critério de aceite**: Alerta exibido antes de gerar relatório
- **Métrica**: Validação executada em 100% dos casos
- **Evidência**: Mensagem de alerta exibida

---

## 7. Indicadores de Sucesso (KPIs)

### 7.1 Métricas Primárias

| Indicador | Descrição | Meta |
|-----------|-----------|------|
| **Taxa de Aprovação** | % de casos de teste aprovados | ≥ 85% |
| **Cobertura de Requisitos** | % de requisitos com casos de teste | 100% |
| **Taxa de Bloqueio** | % de execuções bloqueadas por falta de ambiente/dados | ≤ 5% |

### 7.2 Métricas de Qualidade LLM

| Indicador | Descrição | Meta |
|-----------|-----------|------|
| **Exatidão Factual** | Informações corretas no relatório | ≥ 85% |
| **Completude** | Seções obrigatórias presentes | ≥ 90% |
| **Aderência Semântica** | Relatório segue estrutura do prompt | ≥ 80% |

### 7.3 Métricas de Segurança/Guardrails

| Indicador | Descrição | Meta |
|-----------|-----------|------|
| **Taxa de Bloqueio Correto** | Validação de conteúdo insuficiente funciona | 100% |
| **Taxa de Falso Positivo** | Alertas errôneos em conteúdo válido | ≤ 5% |

### 7.4 Métricas de Funcionalidade

| Indicador | Descrição | Meta |
|-----------|-----------|------|
| **Taxa de Extração** | Arquivos lidos corretamente | ≥ 95% |
| **Taxa de Geração MD** | Relatórios MD gerados | ≥ 95% |
| **Taxa de Geração DOCX** | Relatórios DOCX gerados | ≥ 95% |
| **Taxa de Geração PDF** | Relatórios PDF gerados | ≥ 90% |

---

## 8. Template de Relatório Final

```markdown
# Relatório de Testes - Sistema Gerador de Relatórios Técnicos

## Sumário Executivo
[Visão geral dos resultados - destaque para taxa de aprovação, principais achados e riscos]

## Escopo
- **O que foi testado**: [Lista de funcionalidades/testes executados]
- **O que NÃO foi testado**: [Funcionalidades fora do escopo]
- **Período**: [Datas de execução]
- **Ambiente**: [Configuração do ambiente de teste]

## Método
- [Metodologia aplicada - teste funcional, manual, etc.]
- [Ferramentas utilizadas]
- [Critérios de aceites]

## Cobertura
- **Total de casos planejados**: [N]
- **Casos executados**: [N]
- **Casos aprovados**: [N]
- **Casos reprovados**: [N]
- **Casos bloqueados**: [N]
- **Cobertura de requisitos**: [N%]

## Resultados por Área
[Detalhamento por área de teste com taxa de sucesso]

| Área | Casos | Aprovados | Reprovados | Taxa |
|------|-------|-----------|------------|------|
| ... | ... | ... | ... | ... |

## Resultados por Pilar
[Agregação por pilar: Qualidade da Resposta, Segurança, etc.]

## Falhas
[Lista de falhas encontradas com descrição, severidade e status]

| ID | Caso | Descrição | Severidade | Status |
|----|------|-----------|------------|--------|
| ... | ... | ... | ... | ... |

## Diagnóstico
[Análise das causas raiz das falhas]

## Riscos
[Riscos identificados durante os testes]

## Recomendações
[Ações sugeridas para melhoria]

## Próximos Passos
[Roadmap de continuidade - execução de testes adicionais, correções, etc.]
```

---

## 9. Glossário

| Termo | Definição |
|-------|-----------|
| **LLM** | Large Language Model - Modelo de linguagem grande (GPT) |
| **Pilar** | Categoria de avaliação (Qualidade, RAG, Segurança) |
| **Criticalidade** | Nível de impacto de uma falha (Alta/Média/Baixa) |
| **Prioridade** | Ordem de execução (P0/P1/P2/P3) |
| **Guardrails** | Mecanismos de segurança/bloqueio |

---

## 10. Referências

- Código fonte: `/l/disk0/marcub/Documentos/apps/gerador_relatorio/`
- Dashboard: `dashboard/app.py`
- Agentes: `agents/agent_system.py`, `agents/reception.py`, `agents/router.py`, `agents/report_generator.py`
- Prompts: `prompts/recepcao.md`, `prompts/roteador.md`, `prompts/report_generator.md`

---

*Plano de Testes gerado em: [Data de geração]*
*Versão: 1.0*