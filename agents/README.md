# Sistema de Agentes Inteligentes - LangGraph

Sistema multi-agente com 4 agentes especializados:

## Agentes

1. **Reception Agent** - Acolhe o usuário de forma cordial, identifica nome e intenção
2. **Router Agent** - Roteia para o agente correto (vídeo ou relatório)
3. **Video Extractor Agent** - Extrai texto de vídeos usando faster-whisper
4. **Report Generator Agent** - Gera relatórios técnicos com coleta de informações

## Instalação

```bash
# Dependências principais
pip install langgraph langchain-openai langchain-community python-docx reportlab faster-whisper ffmpeg

# Configure a API key do OpenAI
export OPENAI_API_KEY="sua-api-key-aqui"
```

## Uso

```python
from agents.main import AgentSystem

agent = AgentSystem()

# Primeira interação
result = agent.run("Quero extrair texto do meu vídeo")

# Continuar coletando informações
result = agent.continue_run("caminho/do/video.mp4", result["state"])
```

## Linha de Comando

```bash
cd agents
python main.py
```

## Fluxo de Uso

### Extração de Vídeo
1. Usuário diz: "Quero extrair texto do meu vídeo"
2. Router identifica → Video Extractor
3. Agente pergunta: caminho do vídeo + formato de saída
4. Processa e salva o resultado

### Geração de Relatório
1. Usuário diz: "Preciso gerar um relatório técnico"
2. Router identifica → Report Generator
3. Agente faz 4 perguntas:
   - Qual o objetivo?
   - Qual produto/sistema?
   - Quais dados de entrada?
   - Qual público-alvo?
4. Gera relatório em .docx

## Saídas

- **Vídeo**: .txt, .docx, .pdf
- **Relatório**: .docx editável

## Estrutura de Arquivos

```
agents/
├── main.py           # Interface CLI
├── agent_system.py    # Sistema completo (versão alternativa)
├── reception/         # Agente de recepção
├── router/           # Agente roteador
├── video_extractor/  # Agente de vídeo
├── report_generator/ # Agente de relatórios
└── README.md         # Este arquivo
```

## Requisitos

- Python 3.8+
- FFmpeg (para extração de áudio)
- OpenAI API Key (para geração de relatórios)
- slower-whisper (para transcrição)