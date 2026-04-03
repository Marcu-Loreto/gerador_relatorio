# 📚 Base de Conhecimento RAG

Esta pasta contém a documentação de referência usada pelos agentes do sistema.

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| `agente_relatorios.md` | Documentação completa do agente de geração de relatórios técnicos |
| `agente_video_extractor.md` | Documentação completa do agente extrator de texto de vídeos |

## Como os Agentes Usam

### RAG_REPORT_AGENT
Usado pelo **Agente de Geração de Relatórios** para:
- Entender o fluxo de 4 perguntas obrigatórias
- Conhecer a estrutura do relatório gerado
- Aplicar boas práticas de documentação

### RAG_VIDEO_AGENT  
Usado pelo **Agente Extrator de Vídeos** para:
- Entender os formatos de entrada aceitos
- Conhecer o processo de extração e transcrição
- Aplicar boas práticas de transcrição

## Propósito

Os documentos RAG fornecem aos agentes contexto adicional sobre suas responsabilidades, permitindo que respondam de forma mais precisa e consistente às solicitações dos usuários.

## Atualização

Para atualizar a documentação:
1. Edite o arquivo `.md` correspondente
2. O agente carregará automaticamente na próxima execução

---

**Última atualização:** 2026-04-03
