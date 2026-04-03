# Documentação do Agente de Geração de Relatórios Técnicos

## Visão Geral

O Agente de Geração de Relatórios é especializado em criar relatórios técnicos profissionais a partir de dados de entrada fornecidos pelo usuário. Ele segue um fluxo estruturado de coleta de informações e geração automática.

## Quando Usar

Use este agente quando precisar de:
- Relatórios técnicos de validação de sistemas
- Documentação de resultados de testes
- Relatórios de análise de produtos
- Documentação de projetos (PRD, especificações)
- Relatórios executivos para C-Level

## Fluxo de Funcionamento

### Fase 1: Coleta de Informações (4 Perguntas Obrigatórias)

O agente faz **4 perguntas em ordem** para coletar as informações necessárias:

#### 1️⃣ OBJETIVO DO RELATÓRIO
**Pergunta:** "Qual é o objetivo deste relatório técnico?"

**Exemplos de resposta:**
- Validar qualidade do sistema chatbot
- Apresentar resultados de testes de performance
- Documentar requisitos do projeto
- Analisar performance do sistema
- Avaliar maturidade do produto

#### 2️⃣ PRODUTO/SISTEMA
**Pergunta:** "Qual produto/sistema será analisado?"

**Exemplos de resposta:**
- Chatbot SISU
- API de pagamentos
- Sistema de gestão acadêmica
- Aplicativo mobile
- Gateway de integração

#### 3️⃣ DADOS DE ENTRADA
**Pergunta:** "Quais são os dados de entrada?"

**Opções:**
- Resultados de testes (JSON, CSV, XLSX)
- Documentos de requisitos (PRD, especificação)
- Evidências (logs, métricas, prints)
- Dados brutos
- "Não tenho" (se não houver dados)

#### 4️⃣ PÚBLICO-ALVO
**Pergunta:** "Qual é o público-alvo?"

**Exemplos:**
- C-Level (diretores, executivos)
- Equipe técnica
- Stakeholders
- Clientes
- Comitê de aprovação

### Fase 2: Geração do Relatório

Após coletar as 4 respostas, o agente:
1. Envia os dados para o LLM (GPT-4o-mini)
2. Gera relatório em formato Markdown
3. Converte para arquivo .docx editável
4. Retorna o arquivo gerado

## Estrutura do Relatório Gerado

O relatório técnico segue o seguinte padrão:

### 1. Resumo Executivo
- Visão geral do produto/projeto
- Principais achados
- Status geral (Aprovado/Parcial/Reprovado)
- Recomendação executiva

### 2. Descrição do Produto
- Nome do produto
- Contexto de uso
- Público-alvo
- Problema que resolve
- Valor de negócio

### 3. Objetivos e KPIs
- Objetivos do sistema
- Indicadores de sucesso definidos
- Critérios de aceitação

### 4. Estratégia de Testes
- Tipos de testes realizados
- Metodologia aplicada
- Ambiente de testes
- Ferramentas utilizadas

### 5. Resultados dos Testes
- Tabela de resultados (pass/fail)
- Métricas consolidadas
- Cobertura de testes (%)
- Análise de desempenho

### 6. Análise Crítica (Storytelling)
- O que funcionou bem
- Gargalos identificados
- Padrões observados
- Riscos técnicos e de negócio
- Insights relevantes

### 7. Conclusão
- Avaliação final
- Classificação de maturidade (Protótipo/MVP/Produção)
- Status de pronto para produção

### 8. Recomendações e Próximos Passos
- Melhorias técnicas recomendadas
- Ajustes de produto
- Roadmap de evolução

## Formato de Saída

O relatório é gerado em formato **.docx editável** com:
- Formatação profissional
- Tabelas e listas
- Estrutura hierárquica
- Pronto para revisão e edição

## Como o Agente Usa RAG

O agente pode consultar este documento para:
- Entender a estrutura esperada de cada seção
- Aplicar boas práticas de documentação
- Manter consistência no formato
- Adaptar o conteúdo conforme o público-alvo

## Exemplos de Uso

### Exemplo 1: Relatório de Testes de Chatbot
```
OBJETIVO: Validar qualidade do Chatbot SISU
PRODUTO: Chatbot SISU
DADOS: Resultados de testes com 22 usuários
PÚBLICO: C-Level (diretores)
```

### Exemplo 2: Documentação de API
```
OBJETIVO: Documentar requisitos da API
PRODUTO: API de Pagamentos v2.0
DADOS: Especificação OpenAPI + logs de uso
PÚBLICO: Equipe técnica
```

## Configurações do Agente

- **Modelo LLM:** gpt-4o-mini (padrão)
- **Temperatura:** 0.5 (criativo mas controlado)
- **Timeout:** 120 segundos
- **Formato de saída:** .docx

## Tratamento de Erros

- **Dados incompletos:** Retorna para coletar informações faltantes
- **Erro na geração:** Retorna mensagem de erro com opção de retry
- **Timeout:** Sugere retry ou redução do escopo

## Boas Práticas

1. **Forneça dados estruturados** - JSON/CSV produzem relatórios melhores
2. **Defina o público-alvo** - O tom varia conforme o leitor
3. **Seja específico no objetivo** - Relatórios genéricos são menos úteis
4. **Inclua métricas** - Números concrete validam o conteúdo

## Integrações

O agente pode trabalhar com:
- Arquivos JSON de resultados de testes
- Planilhas CSV/XLSX
- Documentos PDF/DOCX
- Logs de sistema
- Métricas de monitoramento

---

**Documento criado em:** 2026-04-03  
**Versão:** 1.0  
**Tipo:** Documentação de Referência para RAG