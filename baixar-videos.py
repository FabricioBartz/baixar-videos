import os
import shutil
from pathlib import Path

from yt_dlp import YoutubeDL

DEFAULT_FFMPEG = r"C:\Users\fabri\Documents\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe"


def localizar_deno():
    candidatos = [shutil.which("deno"), os.getenv("DENO_PATH")]
    if os.name == "nt":
        local_app_data = os.getenv("LOCALAPPDATA")
        if local_app_data:
            candidatos.extend(
                Path(local_app_data, "Microsoft", "WinGet", "Packages").glob(
                    "DenoLand.Deno_*/deno.exe"
                )
            )
        candidatos.append(Path.home() / ".deno" / "bin" / "deno.exe")

    return next(
        (
            str(candidato)
            for candidato in candidatos
            if candidato and Path(candidato).is_file()
        ),
        None,
    )


def localizar_ffmpeg():
    caminho_configurado = Path(os.getenv("FFMPEG_PATH", DEFAULT_FFMPEG))
    if caminho_configurado.is_file():
        return str(caminho_configurado)

    caminho_no_path = shutil.which("ffmpeg")
    if caminho_no_path:
        return caminho_no_path

    raise FileNotFoundError(
        "FFmpeg não foi encontrado. Atualize FFMPEG_PATH ou adicione o FFmpeg ao PATH."
    )


def criar_opcoes(pasta_destino, qualidade, progresso=None, cliente="android_vr"):
    deno = localizar_deno()
    if not deno:
        raise FileNotFoundError(
            "Deno não foi encontrado. Instale-o com 'winget install DenoLand.Deno'."
        )

    if qualidade == "melhor":
        formato = "bestvideo[height<=1080]+bestaudio/best[height<=1080]/best"
    else:
        limite = int(qualidade)
        formato = (
            f"bestvideo[height<={limite}]+bestaudio/"
            f"best[height<={limite}]/"
            "bestvideo+bestaudio/best"
        )
    opcoes = {
        "format": formato,
        "outtmpl": os.path.join(pasta_destino, "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
        "noplaylist": True,
        "ffmpeg_location": localizar_ffmpeg(),
        "js_runtimes": {"deno": {"path": deno}},
        "progress_hooks": [progresso] if progresso else [],
    }

    if cliente:
        opcoes["extractor_args"] = {"youtube": {"player_client": [cliente]}}

    cookies_file = os.getenv("YTDLP_COOKIES_FILE")
    browser = os.getenv("YTDLP_BROWSER")
    if cookies_file:
        opcoes["cookiefile"] = cookies_file
    elif browser:
        opcoes["cookiesfrombrowser"] = tuple(browser.split(":", 1))

    return opcoes


def baixar_video(url, pasta_destino, qualidade="melhor", progresso=None):
    destino = Path(pasta_destino).expanduser()
    destino.mkdir(parents=True, exist_ok=True)
    try:
        with YoutubeDL(criar_opcoes(str(destino), qualidade, progresso)) as ydl:
            return ydl.extract_info(url, download=True)
    except Exception as erro:
        if "HTTP Error 403" not in str(erro):
            raise

        with YoutubeDL(
            criar_opcoes(str(destino), qualidade, progresso, cliente="tv")
        ) as ydl:
            return ydl.extract_info(url, download=True)


if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=XcCW2Xjxy38"
    pasta_destino = r"C:\Users\fabri\Desktop\downloads-videos"
    try:
        info = baixar_video(url, pasta_destino)
        print(f"\nTítulo: {info.get('title')}")
        print(f"Visualizações: {info.get('view_count')}")
        print("Download concluído com sucesso!")
    except Exception as erro:
        print(f"Erro ao baixar: {erro}")