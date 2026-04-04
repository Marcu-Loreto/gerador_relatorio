FROM python:3.12-slim

WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    ffmpeg \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Clonar o repositório
RUN git clone https://github.com/Marcu-Loreto/gerador_relatorio.git /app \
    && cd /app \
    && rm -rf .git

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Variáveis de ambiente (sem valores padrão para segurança)
ENV OPENAI_API_KEY=""
ENV GITHUB_TOKEN=""
ENV MODEL_NAME=gpt-4o-mini

EXPOSE 8501

CMD ["streamlit", "run", "dashboard/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
