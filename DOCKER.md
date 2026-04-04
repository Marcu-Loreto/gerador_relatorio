# Deploy com Docker/Portainer/EasyPanel

## Arquivos Docker

| Arquivo | Descrição |
|---------|-----------|
| `Dockerfile` | Imagem do container |
| `docker-compose.yml` | Orquestração para Portainer |
| `.env.docker` | Template de variáveis de ambiente |

---

## Deploy no Portainer

### Opção 1: Upload do Compose File

1. Acesse **Stacks** → **Add stack**
2. Selecione **Upload a compose file**
3. Faça upload do `docker-compose.yml`
4. Em "Environment" configure:
   - OPENAI_API_KEY=sua-chave-openai
   - GITHUB_TOKEN=seu-token-github
5. Clique **Deploy the stack**

### Opção 2: Via GitHub

1. **Stacks** → **Add stack** → **Repository**
2. Preencha:
   - Repository URL: `https://github.com/Marcu-Loreto/gerador_relatorio.git`
   - Compose path: `docker-compose.yml`
3. Environment:
   - OPENAI_API_KEY = sua chave
   - GITHUB_TOKEN = (opcional)
4. **Deploy**

---

## Deploy no EasyPanel

### Passo a Passo

1. **New App** → **GitHub**
2. Preencha:
   - Repository: `Marcu-Loreto/gerador_relatorio`
   - Branch: `master`
3. **Build**: selecione Dockerfile
4. **Port**: 8501
5. **Environment Variables**:
   - OPENAI_API_KEY = sua-chave-openai
   - GITHUB_TOKEN = (opcional)
6. **Create**

### Configuração JSON (Alternative)

```json
{
  "name": "gerador-relatorio",
  "git": {
    "repo": "Marcu-Loreto/gerador_relatorio",
    "branch": "master"
  },
  "docker": {
    "file": "Dockerfile"
  },
  "ports": [{"http": 8501, "container": 8501}],
  "environment": {
    "OPENAI_API_KEY": "",
    "MODEL_NAME": "gpt-4o-mini"
  }
}
```

---

## Variáveis de Ambiente

| Variável | Obrigatório | Descrição |
|----------|-------------|-----------|
| OPENAI_API_KEY | ✅ | Chave da OpenAI |
| GITHUB_TOKEN | ❌ | Token GitHub para criar repos |
| MODEL_NAME | ❌ | Modelo (padrão: gpt-4o-mini) |
| TEMPERATURE | ❌ | Temperatura (padrão: 0.7) |

---

## Após Deploy

- **URL**: `http://<servidor>:8501`
- **Porta**: 8501

## Volumes Persistidos

| Volume | Descrição |
|--------|-----------|
| `uploads/` | Arquivos carregados |
| `relatorios/` | Relatórios gerados |
| `resultado_testes/` | Resultados de testes |

---

## Comandos Úteis

```bash
# Ver logs
docker logs gerador-relatorio

# Reiniciar
docker restart gerador-relatorio

# Parar
docker stop gerador-relatorio
```
