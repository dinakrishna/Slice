"""
SLICE // Voice Cloning Server
Flask backend using XTTS v2 for voice cloning with persistent voice profiles.
"""

import os
import json
import shutil
import uuid
from pathlib import Path
from datetime import datetime
from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
import torch

app = Flask(__name__, static_folder=".")
CORS(app)

VOICES_DIR = Path("voices")
VOICES_DIR.mkdir(exist_ok=True)

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

# Global TTS model (loaded once)
tts_model = None

def load_model():
    global tts_model
    if tts_model is not None:
        return tts_model
    print("⟁ Loading XTTS v2 model (first time may download ~2GB)...")
    try:
        from TTS.api import TTS
        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"⟁ Using device: {device}")
        tts_model = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)
        print("✓ XTTS v2 model loaded successfully")
        return tts_model
    except Exception as e:
        print(f"✗ Error loading model: {e}")
        raise

# ─────────────────────────────────────────────
# SERVE FRONTEND
# ─────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory(".", "audio-chunker.html")

# ─────────────────────────────────────────────
# VOICE PROFILE ROUTES
# ─────────────────────────────────────────────

@app.route("/api/profiles", methods=["GET"])
def list_profiles():
    """List all saved voice profiles."""
    profiles = []
    for profile_dir in VOICES_DIR.iterdir():
        if profile_dir.is_dir():
            meta_file = profile_dir / "profile.json"
            if meta_file.exists():
                with open(meta_file) as f:
                    meta = json.load(f)
                profiles.append(meta)
    profiles.sort(key=lambda x: x.get("created_at", ""))
    return jsonify({"profiles": profiles})


@app.route("/api/profiles", methods=["POST"])
def create_profile():
    """Create a new voice profile with uploaded audio samples."""
    name = request.form.get("name", "").strip()
    language = request.form.get("language", "en")

    if not name:
        return jsonify({"error": "Profile name is required"}), 400

    files = request.files.getlist("samples")
    if len(files) < 1:
        return jsonify({"error": "At least 1 audio sample is required"}), 400

    # Create profile directory
    profile_id = str(uuid.uuid4())[:8]
    safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)
    profile_dir = VOICES_DIR / f"{safe_name}_{profile_id}"
    profile_dir.mkdir(exist_ok=True)

    # Save samples
    sample_paths = []
    for i, f in enumerate(files[:3]):  # max 3 samples
        ext = Path(f.filename).suffix or ".wav"
        sample_path = profile_dir / f"sample_{i+1}{ext}"
        f.save(str(sample_path))
        sample_paths.append(str(sample_path))

    # Save metadata
    meta = {
        "id": profile_id,
        "name": name,
        "language": language,
        "dir": str(profile_dir),
        "samples": sample_paths,
        "sample_count": len(sample_paths),
        "created_at": datetime.now().isoformat(),
    }
    with open(profile_dir / "profile.json", "w") as f:
        json.dump(meta, f, indent=2)

    return jsonify({"success": True, "profile": meta})


@app.route("/api/profiles/<profile_id>", methods=["DELETE"])
def delete_profile(profile_id):
    """Delete a voice profile."""
    for profile_dir in VOICES_DIR.iterdir():
        if profile_dir.is_dir():
            meta_file = profile_dir / "profile.json"
            if meta_file.exists():
                with open(meta_file) as f:
                    meta = json.load(f)
                if meta.get("id") == profile_id:
                    shutil.rmtree(profile_dir)
                    return jsonify({"success": True})
    return jsonify({"error": "Profile not found"}), 404


# ─────────────────────────────────────────────
# VOICE SYNTHESIS ROUTE
# ─────────────────────────────────────────────

@app.route("/api/synthesize", methods=["POST"])
def synthesize():
    """Synthesize speech using a saved voice profile."""
    data = request.json
    profile_id = data.get("profile_id")
    text = data.get("text", "").strip()
    language = data.get("language", "en")

    if not text:
        return jsonify({"error": "Text is required"}), 400
    if not profile_id:
        return jsonify({"error": "Profile ID is required"}), 400

    # Find profile
    profile = None
    for profile_dir in VOICES_DIR.iterdir():
        if profile_dir.is_dir():
            meta_file = profile_dir / "profile.json"
            if meta_file.exists():
                with open(meta_file) as f:
                    meta = json.load(f)
                if meta.get("id") == profile_id:
                    profile = meta
                    break

    if not profile:
        return jsonify({"error": "Profile not found"}), 404

    sample_paths = profile.get("samples", [])
    if not sample_paths:
        return jsonify({"error": "No voice samples found for this profile"}), 400

    # Load model
    try:
        tts = load_model()
    except Exception as e:
        return jsonify({"error": f"Failed to load TTS model: {str(e)}"}), 500

    # Synthesize
    output_path = OUTPUT_DIR / f"synth_{uuid.uuid4().hex[:8]}.wav"
    try:
        tts.tts_to_file(
            text=text,
            speaker_wav=sample_paths,
            language=profile.get("language", language),
            file_path=str(output_path),
        )
    except Exception as e:
        return jsonify({"error": f"Synthesis failed: {str(e)}"}), 500

    return send_file(str(output_path), mimetype="audio/wav", as_attachment=False)


# ─────────────────────────────────────────────
# STATUS ROUTE
# ─────────────────────────────────────────────

@app.route("/api/status", methods=["GET"])
def status():
    try:
        import torch
        device = "cuda" if torch.cuda.is_available() else "cpu"
    except:
        device = "cpu"
    return jsonify({
        "status": "ok",
        "model_loaded": tts_model is not None,
        "device": device,
        "profiles": len(list(VOICES_DIR.iterdir())) if VOICES_DIR.exists() else 0,
    })


if __name__ == "__main__":
    print("=" * 50)
    print("  SLICE // Voice Cloning Server")
    print("  http://localhost:5000")
    print("=" * 50)
    app.run(host="0.0.0.0", port=5000, debug=False)
