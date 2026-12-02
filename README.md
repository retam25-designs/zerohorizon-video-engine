# ZeroHorizon Dual-Format Video Engine

Autonomous 16:9 Master Documentary (5–8 min) and 9:16 Viral Shorts (42–46 s) production engine built for science, astrophysics, defense, and deep-tech storytelling (`@ZeroHorizonBrief` & `@ZeroHorizonInsider`).

## Pipeline Capabilities
- **TTS & Mastering:** Gemini Flash TTS (`Fenrir`) 24 kHz synthesis + procedural dark-ambient drone (`engine/generate_ambient_music.py`, `engine/shorts_scripts/synthesize_audio.py`).
- **Word-Level Kinetic Captions:** `faster-whisper` word-timestamp extraction generating 40pt 9:16 kinetic `.ass` captions and 32pt 16:9 documentary subtitles (`engine/generate_sleek_subtitles.py`).
- **Procedural Visual & Evidence Renderers:** Hand-drawn chalkboard stickman rigs (`engine/stickman_animator.py`), sketch/doodle cards (`engine/doodle_builder.py`), Mac browser & arXiv/ScienceDaily forensic cards (`engine/build_sciencedaily_card.py`, `engine/build_quantum_proof_cards.py`).
- **Multi-Format FFmpeg Assembly:** 60 fps normalized 1920x1080 and 1080x1920 assemblers (`engine/produce_documentary.py`, `engine/produce_daily_short.py`).

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env  # add GEMINI_API_KEY
# Ensure ffmpeg is available on PATH
```
