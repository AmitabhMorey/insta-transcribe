import ffmpeg
import os

def extract_audio(video_path, output_path="downloads/audio.mp3"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    (
        ffmpeg
        .input(video_path)
        .output(output_path, format="mp3", acodec="mp3", ac=2, ar="44100")
        .overwrite_output()
        .run(quiet=True)
    )
    return output_path
