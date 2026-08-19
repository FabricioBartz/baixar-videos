# Baixar Vídeos do YouTube

Este repositório contém um script Python simples para baixar vídeos do YouTube usando `yt-dlp`, um runtime JavaScript e `FFmpeg`.

## Como usar

1. Verifique se o Python está instalado:

```bash
python --version
```

2. Instale ou atualize a biblioteca `yt-dlp`:

```bash
python -m pip install -U yt-dlp
```

3. Instale o Deno, usado pelo `yt-dlp` para executar o JavaScript necessário pelo YouTube. No Windows, usando o `winget`:

```powershell
winget install DenoLand.Deno
```

Feche e abra o terminal novamente e confirme a instalação:

```bash
deno --version
```

4. Baixe o FFmpeg (https://github.com/BtbN/FFmpeg-Builds/releases/tag/latest) e atualize o caminho em `baixar-videos.py`:

```python
caminho_ffmpeg = r"C:\Users\meu-computador\Documents\ffmpeg\bin\ffmpeg.exe" # Substitua pelo caminho do seu computador
```

5. Atualize a URL do vídeo do YouTube:

```python
url = "https://www.youtube.com/"  # Substitua pela URL do vídeo desejado
```

5. Atualize a pasta de destino para onde o vídeo deve ser salvo:

```python
pasta_destino = r"C:\Users\meu-computador\Desktop\downloads" # Substitua pelo caminho do seu computador
```

6. Execute o script:

```bash
python baixar-videos.py
```

## O que o script faz

- Usa `yt-dlp` para baixar o vídeo do YouTube.
- Busca o melhor vídeo em 1080p e o melhor áudio disponível.
- Mescla o vídeo e o áudio em um arquivo `mp4` usando FFmpeg.
- Não baixa playlists; baixa apenas o vídeo informado.

## Observações

- Certifique-se de que a pasta de destino exista antes de executar o script.
- Se o vídeo não tiver versão em 1080p disponível, o `yt-dlp` tentará baixar a melhor alternativa.
- Ajuste os caminhos e a URL conforme necessário.
- O Deno precisa estar disponível no `PATH` do terminal para que o `yt-dlp` consiga encontrá-lo.

## Solução de problemas

### `No supported JavaScript runtime could be found`

Esse aviso aparece quando o `yt-dlp` não encontra Node.js ou Deno. Instale o Deno, reabra o terminal e confirme com `deno --version`.

### `HTTP Error 403: Forbidden`

O YouTube recusou o arquivo de mídia. Primeiro atualize o `yt-dlp`, confirme que o Deno está instalado e execute o script novamente:

```bash
python -m pip install -U yt-dlp
python baixar-videos.py
```

O FFmpeg não corrige um erro `403`; ele é usado posteriormente para juntar o vídeo e o áudio.

## Dependências

- Python 3.x
- `yt-dlp`
- Deno
- FFmpeg
