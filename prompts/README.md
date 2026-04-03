# Prompts

Esta pasta contém os prompts de cada agente em arquivos `.md` separados, facilitando a manutenção e atualização sem precisar editar o código Python.

## Arquivos

| Arquivo | Agente | Descrição |
|---------|--------|-----------|
| `recepcao.md` | Reception | Prompt do agente de recepção |
| `roteador.md` | Router | Prompt do agente roteador |
| `video_extractor.md` | Video Extractor | Prompt do agente de extração de vídeos |
| `report_generator.md` | Report Generator | Prompt do agente de geração de relatórios |
| `loader.py` | - | Script para carregar os prompts |

## Como Usar

Os prompts são carregados automaticamente pelo sistema através do `loader.py`:

```python
from prompts.loader import get_prompt_loader

loader = get_prompt_loader()
reception_prompt = loader.get_reception()
router_prompt = loader.get_router()
video_prompt = loader.get_video_extractor()
report_prompt = loader.get_report_generator()
```

## Como Atualizar um Prompt

1. Edite o arquivo `.md` correspondente
2. O sistema carregará automaticamente na próxima execução
3. Não é necessário modificar código Python

## Boas Práticas

- Mantenha os prompts em português brasileiro
- Use formatação Markdown clara
- Inclua exemplos quando possível
- Atualize o VERSION se for uma mudança significativa
