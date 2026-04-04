# EasyPanel Deployment

## Deploy Automático

### No EasyPanel

1. **New App** → **GitHub**
2. Preencha:
   - Repository: `Marcu-Loreto/gerador_relatorio`
   - Branch: `master`
   - Build Command: (vazio - usa Dockerfile)
   - Run Command: (vazio - usa CMD do Dockerfile)
3. **Variables**:
   - OPENAI_API_KEY = (sua chave)
   - GITHUB_TOKEN = (opcional)
4. **Port**: 8501
5. **Create**

---

## Configuração Manual

### App JSON (EasyPanel Import)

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
  "ports": [
    {
      "http": 8501,
      "container": 8501
    }
  ],
  "environment": {
    "OPENAI_API_KEY": "",
    "GITHUB_TOKEN": "",
    "MODEL_NAME": "gpt-4o-mini"
  },
  "volumes": [
    "/app/uploads",
    "/app/relatorios",
    "/app/resultado_testes"
  ]
}
```

---

## Requisitos

| Item | Valor |
|------|-------|
| RAM | Mínimo 2GB |
| Docker | Ativado |
| Porta | 8501 |

## Após Deploy

- URL: `https://seu-app.easypanel.host`
- ou: `http://<ip>:8501`
