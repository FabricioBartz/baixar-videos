import json
import importlib.util
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tkinter import Tk, filedialog
from urllib.parse import urlparse

BASE_DIR = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 8765

DOWNLOADER_SPEC = importlib.util.spec_from_file_location(
    "baixar_videos", BASE_DIR / "baixar-videos.py"
)
DOWNLOADER_MODULE = importlib.util.module_from_spec(DOWNLOADER_SPEC)
DOWNLOADER_SPEC.loader.exec_module(DOWNLOADER_MODULE)
baixar_video = DOWNLOADER_MODULE.baixar_video

STATE_LOCK = threading.Lock()
STATE = {
    "status": "idle",
    "percent": 0,
    "speed": "",
    "eta": "",
    "filename": "",
    "message": "Pronto para baixar",
    "error": "",
}


def atualizar_estado(**changes):
    with STATE_LOCK:
        STATE.update(changes)


def obter_estado():
    with STATE_LOCK:
        return dict(STATE)


def escolher_pasta():
    root = Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    pasta = filedialog.askdirectory(title="Escolha a pasta dos downloads")
    root.destroy()
    return pasta


def progresso_download(dados):
    status = dados.get("status")
    if status == "downloading":
        total = dados.get("total_bytes") or dados.get("total_bytes_estimate") or 0
        baixado = dados.get("downloaded_bytes", 0)
        percent = round((baixado / total) * 100, 1) if total else 0
        atualizar_estado(
            percent=percent,
            speed=dados.get("_speed_str", ""),
            eta=dados.get("_eta_str", ""),
            filename=Path(dados.get("filename", "")).name,
            message="Baixando vídeo...",
        )
    elif status == "finished":
        atualizar_estado(percent=100, message="Finalizando arquivo...")


def executar_download(url, pasta, qualidade):
    try:
        atualizar_estado(status="downloading", percent=0, message="Preparando download...", error="")
        info = baixar_video(url, pasta, qualidade, progresso_download)
        altura = info.get("height") or "?"
        atualizar_estado(
            status="completed",
            percent=100,
            message=f"Download concluído: {info.get('title', 'vídeo')} ({altura}p)",
            filename=info.get("_filename", ""),
        )
    except Exception as error:
        atualizar_estado(status="error", message="Não foi possível concluir o download", error=str(error))


class RequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format_string, *args):
        return

    def enviar_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def enviar_arquivo(self, path, content_type):
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/status":
            self.enviar_json(obter_estado())
            return

        arquivos = {
            "/": ("index.html", "text/html; charset=utf-8"),
            "/style.css": ("style.css", "text/css; charset=utf-8"),
            "/app.js": ("app.js", "application/javascript; charset=utf-8"),
        }
        arquivo = arquivos.get(parsed.path)
        if not arquivo:
            self.enviar_json({"error": "Não encontrado"}, 404)
            return
        self.enviar_arquivo(BASE_DIR / arquivo[0], arquivo[1])

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/select-folder":
            pasta = escolher_pasta()
            self.enviar_json({"folder": pasta})
            return

        if parsed.path != "/api/download":
            self.enviar_json({"error": "Não encontrado"}, 404)
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length))
            url = str(payload.get("url", "")).strip()
            pasta = str(payload.get("folder", "")).strip()
            qualidade = str(payload.get("quality", "melhor"))
            if not url.startswith(("http://", "https://")):
                raise ValueError("Cole uma URL válida do vídeo.")
            if not pasta:
                raise ValueError("Escolha uma pasta para salvar o vídeo.")
            if qualidade not in {"melhor", "1080", "720", "480", "360"}:
                raise ValueError("Qualidade inválida.")
            if obter_estado()["status"] == "downloading":
                self.enviar_json({"error": "Já existe um download em andamento."}, 409)
                return
        except (ValueError, json.JSONDecodeError) as error:
            self.enviar_json({"error": str(error)}, 400)
            return

        thread = threading.Thread(target=executar_download, args=(url, pasta, qualidade), daemon=True)
        thread.start()
        self.enviar_json({"ok": True}, 202)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), RequestHandler)
    address = f"http://{HOST}:{PORT}"
    print(f"Interface disponível em {address}")
    webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
    finally:
        server.server_close()
