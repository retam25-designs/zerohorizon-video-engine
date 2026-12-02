---
name: zerohorizon-standard
description: ZeroHorizon Brief production standard enforcing zero-anchor hyper-realism, real paper mockups, Fenrir voice, and 40pt typography.
---

# ZeroHorizon Brief: Mandatory Production Standard

Whenever producing or rendering videos for ZeroHorizon Brief:
1. Channel: `ZeroHorizon Brief` (@ZeroHorizonBrief).
2. Dual Funnel Architecture:
   - **16:9 Master Documentary (5–8 Mins)**: The Authority Engine for subscriptions, deep watch-time, and community engagement. 1920x1080 60 FPS, 5-chapter arc, widescreen forensic mockups.
   - **9:16 Viral Shorts Teaser (42–46s)**: The Traffic Engine with an Anti-Swipe Hook (>75% viewed) bridging directly to the full documentary via YouTube's "Related video" button.
3. Zero anchor faces/avatars across both formats. 100% immersive scientific and documentary visuals.
4. Hyper-realistic visuals with dynamic zooms/pans and Ken Burns drift.
5. Real Mac browser cards with highlighted quotes + forensic spectro-astrometry / telemetry tables.
6. Subtitles: 40pt Segoe UI, zero overlap, safe margins (MarginV=160, MarginL/R=100 for Shorts; centered lower-third for long-form).
7. Signature Voice & Accessible Speaking Style:
   - Voice: Google Gemini 3.8 Flash TTS (`gemini-3.8-flash-tts`) with `voice_name="Fenrir"` or `"Charon"` (24kHz) + low-pass 85Hz space drone.
   - Pacing: Narrated very slowly, calmly, and warmly with gentle, unhurried pauses. Not for academic professionals—uses intuitive physical metaphors so the viewer feels comforted, fascinated, and never bored.
   - Enforce via `types.SpeechMetadata(style="Narrate very calmly, warmly, and slowly, like a comforting, awe-inspired documentary guide explaining a profound cosmic mystery to a friend. Use gentle, unhurried pauses between big ideas.")`.
8. The Absolute Zero-Repetition Mandate:
   - ZERO reused or repeated images across different timestamps. Every cut must be a 100% unique visual.
   - Incorporate Doodle & Animated Sketch explainers (hand-drawn chalkboard/blueprint diagrams) to make complex concepts intuitive, alongside NASA/ESA archive photos, researcher profiles, and forensic paper sweeps.
   - Use Stickman explainer animations (MinutePhysics / Vox style) for intuitive physical analogies (perplexed physicist, observer at telescope, spacetime trampoline jumper, cosmic tug-of-war). Zero photorealistic host avatars.
