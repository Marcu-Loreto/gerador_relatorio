# Dashboard - Interface de Usuário Streamlit

Interface web para o Sistema de Agentes Inteligentes usando Streamlit.

## Estrutura

```
dashboard/
├── app.py           # Aplicação principal Streamlit
├── requirements.txt # Dependências
└── README.md        # Este arquivo
```

## Como Executar

### Usando o ambiente virtual do projeto

```bash
# Ativar ambiente virtual
source /l/disk0/marcub/Documentos/apps/extrator_video/.venv/bin/activate

# Executar dashboard
cd /l/disk0/marcub/Documentos/apps/extrator_video
streamlit run dashboard/app.py
```

### Ou usando pipx/pip diretamente

```bash
pip install streamlit python-dotenv
streamlit run dashboard/app.py
```

## Funcionalidades

### 📹 Extração de Vídeo
- Upload de vídeos (.mp4, .avi, .mov, .mkv)
- Transcrição automática com faster-whisper
- Saída em .txt, .docx ou .pdf

### 📊 Relatórios Técnicos
- Upload de dados de testes (JSON, CSV, XLSX)
- Upload de documentos (PDF, DOCX, TXT)
- Coleta interativa de informações
- Geração de relatório em .docx

### 💬 Chat
- Interface conversacional com os agentes
- Recebimento cordial
- Roteamento automático
- Coleta de informações necessárias

## Interface

A interface contém:

1. **Barra Lateral** - Upload de arquivos e configurações
   - Videos
   - Documentos
   - Dados de testes
   - Configurações (modelo, reiniciar)

2. **Área Principal** - Chat com os agentes
   - Mensagens do usuário
   - Respostas dos agentes
   - Área de input

3. **Painel de Status** - Informações do processamento atual

4. **Painel de Arquivos** - Lista de arquivos carregados

## Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto:

```bash
OPENAI_API_KEY=sk-sua-chave-aqui
MODEL_NAME=gpt-4o-mini
```

## Notas

- O dashboard salva os arquivos carregados na pasta `uploads/`
- Os arquivos de saída são salvos no diretório atual
- O modelo padrão é `gpt-4o-mini` para降低成本