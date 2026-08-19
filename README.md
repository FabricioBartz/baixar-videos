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

6. Atualize a pasta de destino para onde o vídeo deve ser salvo:

```python
pasta_destino = r"C:\Users\meu-computador\Desktop\downloads" # Substitua pelo caminho do seu computador
```

7. Execute o script:

```bash
python baixar-videos.py
```

## Interface local

Para usar a interface no navegador, execute:

```bash
python servidor.py
```

Abra `http://127.0.0.1:8765`. Nela você pode colar a URL, escolher a pasta de destino e selecionar a qualidade. O botão de pasta abre o seletor nativo do Windows.

## O que o script faz

- Usa `yt-dlp` para baixar o vídeo do YouTube.
- Usa o cliente Android VR do YouTube para disponibilizar streams separados de vídeo e áudio.
- Ao escolher uma resolução específica, exige exatamente essa resolução; a opção `Melhor disponível` permite fallback.
- Se o YouTube retornar `403` para os streams separados, tenta automaticamente um cliente alternativo para concluir o download.
- A resolução final depende dos formatos que o YouTube disponibiliza para o vídeo e para o cliente utilizado; a interface informa a resolução efetivamente baixada.
- Mescla o vídeo e o áudio em um arquivo `mp4` usando FFmpeg.
- Não baixa playlists; baixa apenas o vídeo informado.

## Observações

- Certifique-se de que a pasta de destino exista antes de executar o script.
- Se o vídeo não tiver versão em 1080p disponível, o `yt-dlp` tentará baixar a melhor alternativa.
- Ajuste os caminhos e a URL conforme necessário.
- O script procura o Deno no `PATH`, em `DENO_PATH` e na instalação padrão do WinGet.
- Depois de instalar o Deno, feche e abra o terminal ou o VS Code para atualizar o `PATH`.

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

Se o erro `403` continuar, feche o navegador e informe qual navegador tem sua sessão do YouTube. Por exemplo, no Git Bash:

```bash
YTDLP_BROWSER="chrome:Profile 1" python baixar-videos.py
```

Valores aceitos incluem `chrome`, `firefox`, `edge` e `brave`. Para um perfil específico, acrescente `:Nome do perfil`, como `chrome:Profile 1`. O navegador precisa estar fechado para que o `yt-dlp` consiga copiar os cookies.

Se o Chrome apresentar `Failed to decrypt with DPAPI`, use o Firefox:

```bash
YTDLP_BROWSER=firefox python baixar-videos.py
```

Outra opção é exportar os cookies do YouTube para um arquivo Netscape e informar o caminho:

```bash
YTDLP_COOKIES_FILE="C:/Users/meu-computador/Downloads/youtube-cookies.txt" python baixar-videos.py
```

## Dependências

- Python 3.x
- `yt-dlp`
- Deno
- FFmpeg
