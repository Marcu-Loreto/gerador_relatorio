# Documentação do Agente Extrator de Texto de Vídeos

## Visão Geral

O Agente Extrator de Texto de Vídeos é especializado em converter o conteúdo de áudio de vídeos em texto escrito (transcrição). Ele usa tecnologia de reconhecimento de fala (Speech-to-Text) para gerar transcrições precisas e formatadas.

## Quando Usar

Use este agente quando precisar de:
- Transcrever vídeos de reuniões
- Extrair conteúdo de aulas/palestras
- Converter gravações em texto
- Criar legendas automaticamente
- Arquivar conteúdo de vídeos em formato texto

## Fluxo de Funcionamento

### Fase 1: Recebimento do Vídeo

O agente aceita vídeos nos formatos:
- **.mp4** (mais comum)
- **.avi**
- **.mov**
- **.mkv**

O vídeo pode ser fornecido de duas formas:
1. **Upload via interface** - Arquivo carregado no dashboard
2. **Caminho do arquivo** - Caminho completo especificado pelo usuário

### Fase 2: Extração de Áudio

O agente executa os seguintes passos:

1. **Validação do arquivo** - Verifica se o arquivo existe e é válido
2. **Extração de áudio** - Usa FFmpeg para converter o fluxo de áudio do vídeo em arquivo WAV
   - Taxa de amostragem: 16000 Hz
   - Canais: Mono (1 canal)
   - Formato: PCM 16-bit

3. **Transcrição** - Usa Faster-Whisper (modelo tiny) para transcrever
   - Idioma: Português brasileiro (pt)
   - Compute: INT8 (otimizado para CPU)

### Fase 3: Salvamento

O texto transcrito pode ser salvo em três formatos:

| Formato | Extensão | Uso |
|---------|----------|-----|
| Texto simples | .txt | Arquivo leve, editável em qualquer editor |
| Word | .docx | Editável, com formatação profissional |
| PDF | .pdf | Para distribuição, não editável |

## Estrutura da Saída

### Arquivo .txt
```
Transcrição: nome_do_video
Data: 2026-04-03

[Texto transcrito aqui...]
```

### Arquivo .docx
```
Título: Transcrição: nome_do_video
Data: 2026-04-03
Vídeo: /caminho/video.mp4

Transcrição
==========

[Texto transcrito aqui...]
```

### Arquivo .pdf
```
Transcrição: nome_do_video
Data: 2026-04-03

[Primeiras linhas do texto...]
```

## Modelo de Transcrição

### Faster-Whisper (tiny)

O agente usa o modelo **tiny** do Faster-Whisper por ser:
- **Rápido** - Ideal para execução em CPU
- **Leve** - Baixo consumo de memória
- **Suficiente** - Boa precisão para português brasileiro

### Próximos Passos (Upgrade)

Para transcrições mais precisas, pode-se usar:
- `small` - Melhor precisão, mais lento
- `medium` - Alta precisão
- `large` - Melhor precisão disponível

## Tratamento de Áudio

### Vídeos com Áudio Silencioso
Se o vídeo não tiver áudio, retorna erro informando.

### Vídeos com Múltiplos Áudios
O agente usa o primeiro fluxo de áudio disponível.

### Vídeos com Ruído
O modelo tiny tem boa tolerância a ruídos de fundo, mas vídeos com áudio muito Ruim podem ter transcrição imprecisa.

### Vídeos Longos
O agente processa vídeos de qualquer duração. Para vídeos muito longos (acima de 1 hora), o tempo de processamento aumenta proporcionalmente.

## Como o Agente Usa RAG

Este documento é consultado pelo agente para:
- Entender os formatos de entrada aceitos
- Verificar os passos do processamento
- Identificar erros comuns e soluções
- Aplicar boas práticas de transcrição

## Exemplos de Uso

### Exemplo 1: Upload de Vídeo
```
Usuário: Carrega arquivo "palestra.mp4"
Agente: Detecta vídeo carregado
Usuário: "Quero transcrever para .docx"
Agente: Processa e salva "palestra_transcricao.docx"
```

### Exemplo 2: Caminho do Arquivo
```
Usuário: "Extraia o texto do vídeo /home/videos/aula.mp4"
Agente: Processa de /home/videos/aula.mp4
Saída: aula_transcricao.txt
```

### Exemplo 3: Formato Específico
```
Usuário: "Transcreva o vídeo mas salve em PDF"
Agente: Gera arquivo .pdf com a transcrição
```

## Configurações do Agent

- **Modelo:** Faster-Whisper tiny
- **Idioma:** pt (português brasileiro)
- **Compute:** int8 (CPU)
- **FFmpeg:** Requerido no sistema
- **Timeout:** Variável conforme duração do vídeo

## Erros Comuns e Soluções

| Erro | Causa | Solução |
|------|-------|---------|
| "Vídeo não encontrado" | Caminho incorreto | Verificar caminho do arquivo |
| "FFmpeg não disponível" | FFmpeg não instalado | Instalar FFmpeg no sistema |
| "Sem fluxo de áudio" | Vídeo sem áudio | Usar vídeo com faixa de áudio |
| "Timeout" | Vídeo muito longo | Aguardar ou usar modelo menor |

## Boas Práticas

1. **Use vídeos com áudio claro** - Transcrição mais precisa
2. **Prefira formato .mp4** - Maior compatibilidade
3. **Defina o formato de saída** - Evita conversão posterior
4. **Para longos vídeos** - Aguarde o processamento completo

## Integrações

O agente pode processar vídeos de:
- Upload direto no dashboard
- Arquivos locais
- Pastas compartilhadas

---

**Documento criado em:** 2026-04-03  
**Versão:** 1.0  
**Tipo:** Documentação de Referência para RAG
