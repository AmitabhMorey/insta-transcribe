import whisper
import ssl
import urllib.request

def transcribe_audio(audio_path):
    # Fix SSL certificate issue on macOS
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Set the SSL context for urllib
    urllib.request.install_opener(
        urllib.request.build_opener(
            urllib.request.HTTPSHandler(context=ssl_context)
        )
    )
    
    model = whisper.load_model("base")  # you can use "small", "medium", "large"
    result = model.transcribe(audio_path)
    return result["text"]
