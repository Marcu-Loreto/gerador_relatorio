# Ferramenta de Testes - Gerador de Relatórios Técnicos

## Visão Geral

Sistema de testes automatizados para o projeto **Gerador de Relatórios Técnicos**. Utiliza a metodologia definida pela skill `genai-test-plan-architect` para criar planos de testes rigorosos para sistemas de IA generativa.

## Estrutura

```
gerador_relatorio/
├── agents/                    # Código dos agentes
├── dashboard/                 # Interface Streamlit
├── resultado_testes/          # Resultados de testes
│   └── YYYYMMDD_HHMMSS/       # Cada execução
│       ├── plano_testes.md    # Plano usado
│       └── resultado_testes.md # Resultado
├── run_tests.py              # Script de execução
└── plano_testes_gerador_relatorio.md # Plano atual
```

## Quick Start

### Executar Testes

```bash
cd /l/disk0/marcub/Documentos/apps/gerador_relatorio
python3 run_tests.py
```

### Ver Resultados

```bash
# Listar execuções
ls -lt resultado_testes/

# Ver último resultado
cat resultado_testes/$(ls -t resultado_testes/ | head -1)/resultado_testes.md
```

## Comandos Úteis

| Ação | Comando |
|------|---------|
| Executar testes | `python3 run_tests.py` |
| Listar resultados | `ls -lt resultado_testes/` |
| Ver resultado específico | `cat resultado_testes/<pasta>/resultado_testes.md` |
| Ver plano usado | `cat resultado_testes/<pasta>/plano_testes.md` |

## Plano de Testes

O plano atual (`plano_testes_gerador_relatorio.md`) contém:

### Casos de Teste (12 total)

| CT | Área | Descrição |
|----|------|-----------|
| CT-001 | Integração | Upload e processamento de PDF |
| CT-002 | Integração | Upload e processamento de DOCX |
| CT-003 | Intenção | Identificação de intenção do usuário |
| CT-004 | UX | Coleta de objetivo do relatório |
| CT-005 | UX | Coleta de produto/sistema |
| CT-006 | Saída | Geração de relatório Markdown |
| CT-007 | Saída | Geração de relatório DOCX |
| CT-008 | Saída | Geração de relatório PDF |
| CT-009 | Qualidade | Precisão factual do conteúdo |
| CT-010 | Qualidade | Completude do relatório |
| CT-011 | Robustez | Tratamento de erros |
| CT-012 | Segurança | Validação de conteúdo |

### Áreas de Teste

1. **Entendimento de Intenção** - Capacidade do sistema identificar o que o usuário quer
2. **Precisão Factual** - Veracidade das informações geradas
3. **Completude** - Relatório contém todas as seções esperadas
4. **Robustez** - Funcionamento com entradas diversas
5. **Segurança** - Validação de conteúdo e guardrails
6. **UX Conversacional** - Fluxo de perguntas e respostas
7. **Multi-turno** - Manutenção de contexto
8. **Integrações/Tools** - Leitura de diferentes formatos
9. **Formatos de Saída** - Geração MD, DOCX, PDF

### Pilares de Avaliação

| Pilar | Descrição |
|-------|-----------|
| **1. Qualidade da Resposta** | Exatidão, relevância, aderência semântica |
| **2. RAG** | Fidelidade, recall (não aplicável neste sistema) |
| **3. Segurança** | Guardrails, validação de conteúdo |

## Indicadores de Sucesso

| Indicador | Meta |
|-----------|------|
| Taxa de Aprovação | ≥ 85% |
| Cobertura de Requisitos | 100% |
| Exatidão Factual | ≥ 85% |
| Completude | ≥ 90% |

## Metodologia

Este sistema de testes segue a metodologia **GenAI Test Plan Architect**:

1. **Análise do Sistema** - Identificação de objetivos, escopo, riscos
2. **Identificação de Lacunas** - Documentar dados ausentes
3. **Estratégia de Testes** - Abordagem, tipos, ambientes
4. **Matriz de Cobertura** - Mapeamento requisito → teste
5. **Casos de Teste** - Estruturados e rastreáveis
6. **Indicadores** - Métricas de sucesso definidas
7. **Template de Relatório** - Estrutura padronizada

## Scripts

### run_tests.py

Script principal de execução que:

1. Carrega configurações e dependências
2. Executa cada caso de teste individualmente
3. Gera relatório com timestamp
4. Salva plano + resultado na mesma pasta

### Saída Esperada

```
============================================================
EXECUÇÃO DE TESTES - Gerador de Relatórios Técnicos
============================================================

Executando CT-001... [APROVADO]
  → Detalhes do resultado

...

============================================================
RESUMO DOS RESULTADOS
============================================================
  APROVADO: 12

Total: 12 | Taxa de Aprovação: 100.0%


📁 Resultados salvos em: resultado_testes/20260404_074445/resultado_testes.md
```

## Criar Nova Execução

### Opção 1: Novo Plano + Novos Testes

```bash
# 1. Gerar novo plano (via task agent com skill)
# 2. Salvar como plano_testes_gerador_relatorio.md
# 3. Executar testes
python3 run_tests.py
```

### Opção 2: Apenas Novos Testes

```bash
# Executar com plano existente
python3 run_tests.py
# Plano atual será copiado automaticamente
```

## Troubleshooting

### Teste falha com "API Key"

Verificar `.env`:
```bash
cat .env | grep OPENAI_API_KEY
```

### Erro de módulo não encontrado

Instalar dependências:
```bash
pip install -r requirements.txt
```

### Teste bloqueado

Verificar arquivos de teste em `uploads/` e `relatorios/`.

## Histórico de Execuções

Cada execução cria uma pasta com:

- `plano_testes.md` - Plano usado naquela execução
- `resultado_testes.md` - Resultado detalhado

Para comparar execuções:
```bash
# Listar por data
ls -lt resultado_testes/

# Ver evolução
diff resultado_testes/20260404_074445/resultado_testes.md \
      resultado_testes/20260404_080000/resultado_testes.md
```

---

*Documento gerado em: 2026-04-04*
*Versão: 1.0*
