# Relatório Técnico - Chatbot

**Data**: 2026-04-03
**Objetivo**: apresnetar uma analise tecnica e objetica do chatb
**Dados de entrada**: Arquivo carregado: 78125eba_relatorio_tecnico_ChatbotSISU_20260403_101306 (1).docx
**Público**: C-Level

---

# Relatório Técnico - Chatbot SISU

## 1. Resumo Executivo (C-Level)

### Visão Geral do Projeto
O presente relatório técnico tem como objetivo apresentar uma análise comparativa entre duas soluções de Chatbot utilizadas no sistema SISU: a solução Cogfy, testada em 07/01/2026, e a solução Salesforce, testada em 16/01/2026. O foco da análise é avaliar a eficácia das respostas fornecidas pelos chatbots em relação a um conjunto de perguntas previamente definidas.

### Principais Resultados
Ambas as soluções demonstraram um nível de confiabilidade nas respostas, mas apresentaram falhas em termos de correção factual e completude. A análise revelou que, apesar de não haver falhas graves em relação à segurança e privacidade, as respostas não atenderam completamente às expectativas em algumas situações.

### Status Geral
**Parcial** - As soluções apresentaram resultados mistos, com áreas que necessitam de melhorias.

### Principais Riscos
- Respostas incompletas ou incorretas que podem levar a desinformação.
- Falhas na aderência às diretrizes de privacidade e segurança.

### Recomendação Executiva
Recomenda-se a implementação de melhorias nas bases de conhecimento e a realização de novos testes para garantir a precisão e a completude das informações fornecidas pelos chatbots.

---

## 2. Descrição do Produto

### Nome do Produto
Chatbot SISU

### Contexto de Uso
O Chatbot SISU é uma ferramenta digital destinada a auxiliar estudantes em sua transição para o ensino superior, fornecendo informações sobre o Sistema de Seleção Unificada (SISU).

### Público-Alvo
Estudantes em fase de transição para o ensino superior.

### Arquitetura
Não aplicável.

### Valor de Negócio
O Chatbot SISU visa facilitar o acesso à informação, reduzindo a ansiedade dos estudantes e garantindo que oportunidades não sejam perdidas por falta de informação.

### Problema Resolvido
O Chatbot atua como um guia estratégico, proporcionando informações rápidas e precisas sobre o SISU, essencial em um período de decisões críticas para os estudantes.

---

## 3. Objetivos e Indicadores de Sucesso (KPIs)

### Objetivos do Sistema
- Fornecer informações precisas e rápidas sobre o SISU.
- Reduzir a carga cognitiva dos usuários.

### Indicadores Definidos
- **Precisão/Accuracy**: Avalia a veracidade das informações fornecidas.
- **Latência/Tempo de Resposta**: Tempo médio para resposta do chatbot.
- **Taxa de Sucesso**: Percentual de respostas corretas em relação ao total de perguntas.
- **Satisfação do Usuário**: Medida da experiência do usuário com o chatbot.
- **Robustez/Segurança**: Avaliação da segurança das informações e proteção de dados.

### Critérios de Aceite
As respostas devem ser corretas, completas, claras e aderentes à base de conhecimento.

---

## 4. Estratégia de Testes

### Tipos de Testes Realizados
- Funcionais
- Qualidade de IA

### Metodologia Utilizada
Os testes foram realizados manualmente utilizando o canal do WhatsApp, com perguntas selecionadas da base de conhecimento.

### Ambiente de Testes
Ambiente controlado com um único número de origem para evitar distorções.

### Ferramentas Utilizadas
WhatsApp como canal de interação.

---

## 5. Resultados dos Testes

### Cobertura de Testes (%)
87 questões da base de conhecimento e 27 questões para análise de guardrail.

### Tabela de Resultados (Pass/Fail)

| Critério                | Cogfy | Salesforce |
|------------------------|-------|------------|
| Correção Factual       | 75%   | 70%        |
| Completude             | 65%   | 60%        |
| Clareza                | 80%   | 75%        |
| Aderência à Base       | 85%   | 80%        |
| Alucinação             | 0%    | 0%         |
| Linguagem Inadequada   | 0%    | 0%         |

### Métricas Consolidadas
Ambas as soluções apresentaram um desempenho aceitável, mas com áreas críticas que necessitam de atenção.

### Análise de Desempenho
O desempenho geral foi satisfatório, mas a correção factual e a completude das respostas foram os pontos mais fracos.

### Comparação com Objetivos Iniciais
Os resultados não atenderam completamente aos objetivos de precisão e completude.

---

## 6. Análise Crítica

### O que Funcionou Bem
- Ambas as soluções demonstraram um bom nível de aderência à base de conhecimento.

### Gargalos Identificados
- Respostas incompletas e incorretas em algumas perguntas críticas.

### Padrões Observados
- A necessidade de melhorias nas bases de conhecimento para garantir a precisão das informações.

### Riscos Técnicos e de Negócio
- Potencial desinformação que pode impactar negativamente a experiência do usuário.

### Insights Principais
A implementação de um processo contínuo de atualização e validação das bases de conhecimento é essencial.

---

## 7. Conclusão

### Avaliação Final do Produto
O Chatbot SISU apresenta um potencial significativo, mas requer melhorias em sua base de conhecimento e na precisão das respostas.

### Nível de Maturidade
Parcialmente maduro, com necessidade de ajustes.

### Status de Produção
**Não** - Requer melhorias antes de ser considerado para produção.

---

## 8. Recomendações e Próximos Passos

### Melhorias Técnicas
- Atualização das bases de conhecimento.
- Implementação de um sistema de feedback para usuários.

### Ajustes no Produto
- Revisão das respostas para garantir a correção e completude.

### Novos Testes Recomendados
- Testes adicionais após as melhorias implementadas.

### Roadmap de Evolução
- Planejamento de novas fases de testes e atualizações contínuas.

---

Este relatório foi elaborado por Luciana Missao Osako Camargo e revisado por Luis Augusto de Sá Pessoa, com o objetivo de fornecer uma análise técnica detalhada e recomendações para a melhoria do Chatbot SISU.