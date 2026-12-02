# ZeroHorizon Core Production Engine

Reusable Python core modules extracted from the 112-script ZeroHorizon Brief & Insider autonomous video pipeline:

- `produce_daily_short.py` — 9:16 60 fps Shorts orchestrator (Gemini 3.8 Flash TTS `Fenrir`, `faster-whisper` word alignment, FFmpeg assembly).
- `produce_documentary.py` — 16:9 60 fps multi-chapter documentary compiler with widescreen browser/evidence frames.
- `stickman_animator.py` & `doodle_builder.py` — Procedural hand-drawn chalkboard stickman rigs and jitter-line sketch renderers.
- `build_sciencedaily_card.py` & `build_quantum_proof_cards.py` — Automated forensic browser mockups & data telemetry cards.
- `generate_ambient_music.py` — Procedural sub-bass ambient drone synthesizer.
- `generate_sleek_subtitles.py` & `normalize_broll_clips.py` — Word-level kinetic `.ass` subtitle builder & FFmpeg 60 fps clip normalizer.

Set `GEMINI_API_KEY` (or configure `.env`) before invoking TTS modules.
