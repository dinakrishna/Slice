# SLICE // Audio Chunker

> A neon-themed, fully client-side audio chunking tool built with vanilla HTML5 + Web Audio API. No server. No dependencies. Just open and use.

![SLICE Preview](https://img.shields.io/badge/version-1.0.0-cyan?style=flat-square&color=00f5ff)
![License](https://img.shields.io/badge/license-MIT-magenta?style=flat-square&color=ff00aa)
![Platform](https://img.shields.io/badge/platform-Web%20%7C%20Electron-purple?style=flat-square&color=9b00ff)

---

## Features

- **Drag & Drop Import** — supports MP3, WAV, OGG, FLAC, M4A, AAC
- **Configurable Chunk Duration** — set duration in seconds, get real-time chunk count
- **Waveform Visualization** — rendered from decoded audio data per file
- **Per-Chunk Playback** — individual player for each segment with seek, volume, and time display
- **Mini Waveforms** — each chunk card shows its own waveform preview
- **Download Individual Chunks** — exports as sequential WAV files (e.g. `mysong_chunk_001.wav`)
- **Batch Export as ZIP** — export all chunks in one click as a `.zip` archive
- **Neon UI** — dark background, glowing borders, Orbitron + Share Tech Mono fonts, cyan/magenta/purple/lime accents

---

## Getting Started

### Web (zero setup)

Just open `index.html` in any modern browser:

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/slice-audio-chunker.git
cd slice-audio-chunker

# Open directly
open index.html       # macOS
start index.html      # Windows
xdg-open index.html   # Linux
```

### Desktop (Electron)

```bash
npm init -y
npm install electron --save-dev

# Add to package.json scripts:
# "start": "electron ."
# Create main.js pointing to index.html (see below)

npm start
```

**main.js** for Electron:
```js
const { app, BrowserWindow } = require('electron');
const path = require('path');

app.whenReady().then(() => {
  const win = new BrowserWindow({ width: 1200, height: 800 });
  win.loadFile('index.html');
});
```

---

## How It Works

1. **Import** — drop or browse for an audio file
2. **Configure** — set your desired chunk duration (seconds)
3. **Slice** — click `SLICE AUDIO` to process
4. **Preview** — play any chunk inline before exporting
5. **Export** — download individual chunks or all as a ZIP

All processing happens **100% in the browser** using the Web Audio API. Audio is decoded into an `AudioBuffer`, sliced into sub-buffers by duration, then re-encoded to PCM WAV blobs in memory. No data leaves your device.

---

## File Output

Chunks are exported as **16-bit PCM WAV** files named sequentially:

```
mysong_chunk_001.wav
mysong_chunk_002.wav
mysong_chunk_003.wav
...
```

---

## Browser Support

| Browser | Supported |
|---------|-----------|
| Chrome 80+ | ✅ |
| Firefox 75+ | ✅ |
| Edge 80+ | ✅ |
| Safari 14+ | ✅ |
| Opera 67+ | ✅ |

---

## Tech Stack

- **HTML5 + CSS3 + Vanilla JS** — zero build step, zero dependencies
- **Web Audio API** — decode, slice, and encode audio buffers
- **JSZip (CDN)** — client-side ZIP generation for batch export
- **Google Fonts** — Orbitron, Share Tech Mono, Rajdhani

---

## License

MIT — free to use, modify, and distribute.

---

<p align="center">
  Built with ⟁ by SLICE
</p>
