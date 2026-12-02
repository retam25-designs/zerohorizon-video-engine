"""
ZeroHorizon Brief: Master Daily YouTube Shorts Production Pipeline
Automates:
1. Gemini 3.8 Flash TTS (Fenrir voice, 24kHz)
2. faster-whisper word-level alignment -> 40pt sleek kinetic captions
3. Scene builder: Zero anchor, hyper-realistic cosmic visuals, real browser card, forensic data tables
4. FFmpeg 1080x1920 60 FPS assembly with ambient space drone
"""

import os
import sys
import json
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import faster_whisper
import dotenv
from google import genai
from google.genai import types

from pathlib import Path
ROOT_DIR = os.environ.get("ZEROHORIZON_ROOT", str(Path(__file__).resolve().parent))
os.makedirs(ROOT_DIR, exist_ok=True)
dotenv.load_dotenv(".env")

CHANNEL_HEADER = "ZERO HORIZON BRIEF"

def synthesize_fenrir_voice(script_text, output_audio_path="master_fenrir.mp3"):
    print(f"[1/4] Synthesizing Fenrir voiceover with Gemini 3.8 Flash TTS...")
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-3.8-flash-tts",
        contents=script_text,
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Fenrir")
                )
            ),
        ),
    )
    for part in response.candidates[0].content.parts:
        if part.inline_data:
            audio_bytes = part.inline_data.data
            with open("temp_speech.bin", "wb") as f:
                f.write(audio_bytes)
            subprocess.run([
                "ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1",
                "-i", "temp_speech.bin", "-c:a", "libmp3lame", "-b:a", "192k",
                output_audio_path
            ], capture_output=True, check=True)
            if os.path.exists("temp_speech.bin"):
                os.remove("temp_speech.bin")
            print(f" -> Master speech saved to: {output_audio_path}")
            return output_audio_path
    raise RuntimeError("No audio data returned from Gemini TTS.")

def generate_sleek_subtitles(audio_path, output_ass_path="master_fenrir_subtitles_sleek.ass"):
    print("[2/4] Transcribing word-level alignment with faster-whisper...")
    model = faster_whisper.WhisperModel("tiny", device="cpu")
    segments, _ = model.transcribe(audio_path, word_timestamps=True)
    
    all_words = []
    for s in segments:
        for w in s.words:
            clean = w.word.strip()
            if clean:
                all_words.append({
                    "word": clean,
                    "start": float(w.start),
                    "end": float(w.end)
                })

    def format_ts(seconds):
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = seconds % 60
        return f"{h:01d}:{m:02d}:{s:05.2f}"

    chunks = []
    chunk_size = 4
    for i in range(0, len(all_words), chunk_size):
        chunk = all_words[i:i + chunk_size]
        if chunk:
            chunks.append(chunk)

    ass_header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: SleekSub,Segoe UI,40,&H00FFFFFF,&H0000FFFF,&H000B0F19,&H80000000,-1,0,0,0,100,100,0.5,0,1,3,0,2,100,100,160,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for chunk in chunks:
        for active_idx, target_word in enumerate(chunk):
            w_start = format_ts(target_word["start"])
            w_end = format_ts(target_word["end"])
            text_parts = []
            for idx, item in enumerate(chunk):
                w_text = item["word"]
                if idx == active_idx:
                    text_parts.append(f"{{\\c&H0038BDF8&\\b1}}{w_text}{{\\r}}")
                else:
                    text_parts.append(f"{{\\c&H00F1F5F9&\\b1}}{w_text}{{\\r}}")
            display_text = " ".join(text_parts)
            events.append(f"Dialogue: 0,{w_start},{w_end},SleekSub,,0,0,0,,{display_text}")

    with open(output_ass_path, "w", encoding="utf-8") as f:
        f.write(ass_header)
        f.write("\n".join(events))
    print(f" -> Subtitles saved to: {output_ass_path}")
    return output_ass_path

def render_final_short(output_filename="Episode_01_ZERO_HORIZON_BRIEF_UPLOAD.mp4"):
    print("[3/4] Assembling 6 clean hyper-realistic scenes with FFmpeg...")
    audio_path = "master_fenrir.mp3"
    subtitles_ass = "master_fenrir_subtitles_sleek.ass"
    out_path = os.path.join("output", output_filename)
    os.makedirs("output", exist_ok=True)
    
    # Get audio duration
    res = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", audio_path
    ], capture_output=True, text=True, check=True)
    total_dur = float(res.stdout.strip())
    print(f" -> Master duration: {total_dur:.2f}s")

    filter_complex = (
        f"[0:v]scale=1080:1920,fps=60,zoompan=z='min(zoom+0.0006,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=228:s=1080x1920:fps=60,trim=start=0:end=3.8,setpts=PTS-STARTPTS[c1];"
        f"[1:v]scale=1080:1920,fps=60,zoompan=z='min(1.0+0.0003*(on-1),1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=822:s=1080x1920:fps=60,trim=start=0:end=13.7,setpts=PTS-STARTPTS[c2];"
        f"[2:v]scale=1080:1920,fps=60,zoompan=z='min(1.0+0.0005*(on-1),1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=510:s=1080x1920:fps=60,trim=start=0:end=8.5,setpts=PTS-STARTPTS[c3];"
        f"[3:v]scale=1080:1920,fps=60,zoompan=z='min(1.0+0.0004*(on-1),1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=480:s=1080x1920:fps=60,trim=start=0:end=8.0,setpts=PTS-STARTPTS[c4];"
        f"[4:v]scale=1080:1920,fps=60,zoompan=z='min(1.0+0.0006*(on-1),1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=60,trim=start=0:end=7.5,setpts=PTS-STARTPTS[c5];"
        f"[5:v]scale=1080:1920,fps=60,zoompan=z='max(1.06-0.0006*(on-1),1.0)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=343:s=1080x1920:fps=60,trim=start=0:end=5.71,setpts=PTS-STARTPTS[c6];"
        f"[c1][c2][c3][c4][c5][c6]concat=n=6:v=1:a=0[v_base];"
        f"[v_base]ass={subtitles_ass}[final_v];"
        f"anoisesrc=d={total_dur}:c=pink:r=48000:a=0.012,lowpass=f=90,volume=0.25[drone];"
        f"[6:a]volume=1.0[voice];"
        f"[voice][drone]amix=inputs=2:duration=first:dropout_transition=2[final_a]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-t", "4", "-i", "clean_scenes/scene_1_hero.png",
        "-loop", "1", "-t", "14", "-i", "clean_scenes/scene_2_browser.png",
        "-loop", "1", "-t", "9", "-i", "clean_scenes/scene_3_binary_core.png",
        "-loop", "1", "-t", "9", "-i", "clean_scenes/scene_4_forensic_card.png",
        "-loop", "1", "-t", "8", "-i", "clean_scenes/scene_5_jet.png",
        "-loop", "1", "-t", "6", "-i", "clean_scenes/scene_6_outro.png",
        "-i", audio_path,
        "-filter_complex", filter_complex,
        "-map", "[final_v]",
        "-map", "[final_a]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-t", str(total_dur),
        out_path
    ]
    subprocess.run(cmd, check=True)
    print(f"[4/4] [SUCCESS] ZeroHorizon Brief Short rendered -> {out_path}")
    return out_path

if __name__ == "__main__":
    render_final_short()
