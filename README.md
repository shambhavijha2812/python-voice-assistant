# Simple Python Voice Assistant

This project lets you build a basic voice assistant using **Python**, **SpeechRecognition** (Google Web Speech API), and **pyttsx3** (offline TTS).
It can tell the time/date, open websites (YouTube/Google/Flipkart/Amazon), search Google, fetch Wikipedia summaries, tell jokes, and play a YouTube video.

## 1) Setup
```bash
# 1. Use Python 3.10+
python --version

# 2. (Optional) Create a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# If PyAudio fails on Windows:
pip install pipwin
pipwin install pyaudio

# If PyAudio fails on Linux:
# sudo apt-get install portaudio19-dev python3-pyaudio
# then: pip install pyaudio
```

## 2) Run
```bash
python assistant.py
```

## 3) Sample commands
- "What's the time?"
- "What's the date today?"
- "Open YouTube" / "Open Google" / "Open Flipkart"
- "Play Kesariya on YouTube"
- "Wikipedia Virat Kohli"
- "Search for Node.js event loop"
- "Tell me a joke"
- "Exit"

## Notes
- Speech recognition uses Google's free endpoint; it needs an active Internet connection.
- Text-to-speech is offline via `pyttsx3`, so it works without Internet.
- Microphone permission is required; use a headset mic for best results.

Enjoy!
