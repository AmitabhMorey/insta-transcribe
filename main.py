import json
import os
from datetime import datetime
from utils.downloader import download_reel
from utils.audio_extractor import extract_audio
from utils.transcriber import transcribe_audio

def main():
    url = input("Enter Instagram reel URL: ")

    print("\n[1] Downloading reel...")
    video_path = download_reel(url)

    print("[2] Extracting audio...")
    audio_path = extract_audio(video_path)

    print("[3] Transcribing speech...")
    transcript = transcribe_audio(audio_path)

    print("[4] Saving transcript...")
    # Create transcripts directory if it doesn't exist
    os.makedirs("transcripts", exist_ok=True)
    
    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_filename = f"transcripts/transcript_{timestamp}.json"
    
    # Create transcript data
    transcript_data = {
        "url": url,
        "timestamp": datetime.now().isoformat(),
        "video_path": video_path,
        "audio_path": audio_path,
        "transcript": transcript.strip()
    }
    
    # Save to JSON file
    with open(json_filename, 'w', encoding='utf-8') as f:
        json.dump(transcript_data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Transcript saved to: {json_filename}")

if __name__ == "__main__":
    main()