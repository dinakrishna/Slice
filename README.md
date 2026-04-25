# SLICE // Audio Chunker + Voice Cloner

> A neon-themed audio chunking tool with built-in AI voice cloning. Slice any audio file into segments, save voice profiles, and synthesize speech in any voice.

![Version](https://img.shields.io/badge/version-2.0.0-cyan?style=flat-square&color=00f5ff)
![License](https://img.shields.io/badge/license-MIT-magenta?style=flat-square&color=ff00aa)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Web-purple?style=flat-square&color=9b00ff)

---

## Features

### Audio Chunker
- Drag & drop import — MP3, WAV, OGG, FLAC, M4A, AAC
- Configurable chunk duration with real-time chunk count
- Waveform visualization per file and per chunk
- Individual chunk playback with seek and volume
- Download single chunks or **export all as ZIP**

### Voice Cloning
- Save **named voice profiles** (User 1, User 2, etc.) — reuse anytime
- Select up to 3 audio chunks as voice samples per profile
- Type any text → synthesized in that voice using **XTTS v2**
- Supports 16+ languages
- 100% local — your voice data never leaves your PC

---

## Quick Start

### Step 1 — Install Python dependencies

```bash
# Run once (creates virtual environment + downloads ~2GB XTTS model)
start.bat
```

Or manually:
type venv\Scripts\activate
```bash
pip install -r requirements.txt
python server.py
```

### Step 2 — Open the app

`start.bat` automatically opens `http://localhost:5000` in your browser.

---

## How to Clone a Voice

1. **Upload** an audio file and click **SLICE AUDIO**
2. Scroll down to the **VOICE CLONING** section
3. Click **+ NEW** to create a voice profile
4. Enter a name (e.g. "John") and select a language
5. Click **SELECT FROM CHUNKS** → click 1–3 chunks as voice samples
6. Click **SAVE VOICE PROFILE**
7. Select your profile → type any text → click **SPEAK IN THIS VOICE**

Profiles are saved permanently in the `voices/` folder. No need to re-upload samples.

---

## Project Structure

```
VoiceSplitter-Slice/
├── audio-chunker.html    ← Full frontend (chunker + voice UI)
├── server.py             ← Flask backend (XTTS v2 engine)
├── requirements.txt      ← Python dependencies
├── start.bat             ← One-click Windows launcher
├── README.md
├── voices/               ← Created automatically, stores profiles
│   ├── john_abc123/
│   │   ├── sample_1.wav
│   │   ├── sample_2.wav
│   │   ├── sample_3.wav
│   │   └── profile.json
│   └── mary_def456/
│       └── ...
└── outputs/              ← Temporary synthesized audio files
```

---

## System Requirements

| | Minimum | Recommended |
|---|---|---|
| **Python** | 3.10 | 3.11 |
| **RAM** | 8 GB | 16 GB |
| **Storage** | 3 GB free | 5 GB free |
| **GPU** | Not required | NVIDIA CUDA (faster) |
| **OS** | Windows 10+ | Windows 11 |

> ⚠️ **Python 3.13 note:** Coqui TTS targets Python 3.10–3.11. If errors occur, install Python 3.11 and create a virtual environment with it.

---

## Voice Quality Tips

- Use **clear, noise-free audio** as voice samples
- Samples of **10–30 seconds** work best
- Pick chunks with **natural speech** (not music, not silence)
- Using **3 samples** gives better results than 1

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/status` | Server + model status |
| GET | `/api/profiles` | List all voice profiles |
| POST | `/api/profiles` | Create new profile |
| DELETE | `/api/profiles/:id` | Delete a profile |
| POST | `/api/synthesize` | Synthesize speech |

---

## Browser Support

| Browser | Supported |
|---------|-----------|
| Chrome 80+ | ✅ |
| Edge 80+ | ✅ |
| Firefox 75+ | ✅ |
| Safari 14+ | ✅ |

---

## Tech Stack

- **Frontend:** HTML5, CSS3, Vanilla JS, Web Audio API, JSZip
- **Backend:** Python, Flask, XTTS v2 (Coqui TTS), PyTorch
- **Fonts:** Orbitron, Share Tech Mono, Rajdhani (Google Fonts)

---

## License

MIT — free to use, modify, and distribute.

---

<p align="center">Built with ⟁ SLICE</p>
