# Baixar Vídeos do YouTube

Este repositório contém um script Python simples para baixar vídeos do YouTube usando `yt_dlp` e `ffmpeg`.

## Como usar

1. Verifique se você tem Python instalado.



2. Instale a biblioteca `yt_dlp`:

```bash
python -m pip install yt-dlp
```

3. Baixe o FFmpeg (https://github.com/BtbN/FFmpeg-Builds/releases/tag/latest) e atualize o caminho em `baixar-videos.py`:

```python
caminho_ffmpeg = r"C:\Users\meu-computador\Documents\ffmpeg\ffmpeg.exe" # Substitua pelo caminho do seu computador
```

4. Atualize a URL do vídeo do YouTube:

```python
url = "https://www.youtube.com/"  # Substitua pela URL do vídeo desejado
```

5. Atualize a pasta de destino para onde o vídeo deve ser salvo:

```python
pasta_destino = r"C:\Users\meu-computador\Desktop\downloads" # Substitua pelo caminho do seu coomputador
```

6. Execute o script:

```bash
python baixar-videos.py
```

## O que o script faz

- Usa `yt_dlp` para baixar o vídeo do YouTube.
- Busca o melhor vídeo em 1080p e o melhor áudio disponível.
- Mescla o vídeo e o áudio em um arquivo `mp4` usando FFmpeg.
- Não baixa playlists; baixa apenas o vídeo informado.

## Observações

- Certifique-se de que a pasta de destino exista antes de executar o script.
- Se o vídeo não tiver versão em 1080p disponível, o `yt_dlp` tentará baixar a melhor alternativa.
- Ajuste os caminhos e a URL conforme necessário.

## Dependências

- Python 3.x
- `yt_dlp`
- `ffmpeg`
