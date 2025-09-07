# Instagram Reel Transcriber

A Python tool that automatically downloads Instagram reels and transcribes their audio content using OpenAI's Whisper model. The transcripts are saved as structured JSON files for easy access and organization.

## Features

- 🎥 Download Instagram reels directly from URLs
- 🎵 Extract audio from video files using FFmpeg
- 🗣️ Transcribe speech to text using OpenAI Whisper
- 📄 Save transcripts as organized JSON files with metadata
- 🕒 Automatic timestamping for file organization
- 🔧 Clean terminal output with progress tracking

## Prerequisites

- Python 3.7+
- FFmpeg (for audio extraction)
- macOS/Linux/Windows

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/insta-transcribe.git
   cd insta-transcribe
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install FFmpeg:**
   
   **macOS (using Homebrew):**
   ```bash
   brew install ffmpeg
   ```
   
   **Ubuntu/Debian:**
   ```bash
   sudo apt update
   sudo apt install ffmpeg
   ```
   
   **Windows:**
   Download from [FFmpeg official website](https://ffmpeg.org/download.html) and add to PATH.

## Usage

1. **Activate your virtual environment:**
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Run the transcriber:**
   ```bash
   python main.py
   ```

3. **Enter an Instagram reel URL when prompted:**
   ```
   Enter Instagram reel URL: https://www.instagram.com/p/YOUR_REEL_ID/
   ```

4. **Wait for processing:**
   The tool will automatically:
   - Download the reel
   - Extract audio
   - Transcribe speech
   - Save results to JSON

5. **Find your transcript:**
   Check the `transcripts/` directory for your JSON file with timestamp.

## Output Format

Transcripts are saved as JSON files with the following structure:

```json
{
  "url": "https://www.instagram.com/p/example/",
  "timestamp": "2025-09-07T01:58:46.479556",
  "video_path": "downloads/reel.mp4",
  "audio_path": "downloads/audio.mp3",
  "transcript": "The complete transcribed text..."
}
```

## Project Structure

```
insta-transcribe/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── utils/
│   ├── downloader.py      # Instagram reel downloader
│   ├── audio_extractor.py # Audio extraction from video
│   └── transcriber.py     # Speech-to-text transcription
├── downloads/             # Downloaded videos and audio (auto-created)
├── transcripts/           # JSON transcript files (auto-created)
└── venv/                  # Virtual environment (auto-created)
```

## Dependencies

- **yt-dlp**: Instagram reel downloading
- **ffmpeg-python**: Audio extraction
- **openai-whisper**: Speech-to-text transcription

### Common Issues

**1. FFmpeg not found:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'ffmpeg'
```
**Solution:** Install FFmpeg using the installation instructions above.

**2. SSL Certificate errors:**
```
ssl.SSLCertVerificationError: certificate verify failed
```
**Solution:** The script automatically handles SSL issues for Whisper model downloads.

**3. Instagram URL not working:**
- Ensure the URL is a valid Instagram reel/post
- Check if the content is public (private posts won't work)
- Try a different URL to test

**4. Virtual environment issues:**
- Make sure to activate your virtual environment before running
- Reinstall dependencies if needed: `pip install -r requirements.txt`

## Limitations

- Only works with public Instagram content
- Requires internet connection for initial Whisper model download
- Transcription accuracy depends on audio quality and language
- Some Instagram content may be geo-restricted

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Disclaimer

This tool is for educational and personal use only. Please respect Instagram's Terms of Service and copyright laws. Only transcribe content you have permission to use.

## Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for speech recognition
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) for video downloading
- [FFmpeg](https://ffmpeg.org/) for audio processing