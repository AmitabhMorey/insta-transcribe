import yt_dlp
import os

def download_reel(url, output_path="downloads/reel.mp4"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    ydl_opts = {
        "outtmpl": output_path,
        "format": "mp4"
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return output_path
