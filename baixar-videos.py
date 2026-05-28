import os
from yt_dlp import YoutubeDL

url = "https://www.youtube.com/"  # Exemplo de URL do YouTube
pasta_destino = r"C:\Users\Fabricio\Desktop\downloads" # Certifique-se de que esta pasta exista ou crie-a antes de executar o script

# Configurações corrigidas
ydl_opts = {
    "format": "bestvideo[height=1080]+bestaudio/best[height=1080]", # Tenta baixar o melhor vídeo em 1080p e o melhor áudio, ou o melhor vídeo em 1080p se não houver uma combinação disponível
    "outtmpl": os.path.join(pasta_destino, "%(title)s.%(ext)s"),
    "merge_output_format": "mp4",
    "noplaylist": True,  # Evita que tente baixar a playlist inteira, foca só no vídeo
}

try:
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        print(f"\nTítulo: {info.get('title')}")
        print(f"Visualizações: {info.get('view_count')}")
        print("Download em 1080p concluído com sucesso!")
except Exception as e:
    print(f" Erro ao baixar: {e}")