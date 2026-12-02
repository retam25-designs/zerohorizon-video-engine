import json
import faster_whisper
import numpy as np

AUDIO_PATH = "./master_fenrir.mp3"
ASS_PATH = "./master_fenrir_subtitles_sleek.ass"

model = faster_whisper.WhisperModel("tiny", device="cpu")
segments, _ = model.transcribe(AUDIO_PATH, word_timestamps=True)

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

# Group into phrases of 3-4 words for elegant, easy-to-read presentation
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
        
        # Build text string with target_word highlighted in bright gold
        text_parts = []
        for idx, item in enumerate(chunk):
            w_text = item["word"]
            if idx == active_idx:
                text_parts.append(f"{{\\c&H0038BDF8&\\b1}}{w_text}{{\\r}}")
            else:
                text_parts.append(f"{{\\c&H00F1F5F9&\\b1}}{w_text}{{\\r}}")
        
        display_text = " ".join(text_parts)
        events.append(f"Dialogue: 0,{w_start},{w_end},SleekSub,,0,0,0,,{display_text}")

with open(ASS_PATH, "w", encoding="utf-8") as f:
    f.write(ass_header)
    f.write("\n".join(events))

print(f"Generated {len(events)} sleek subtitle events -> {ASS_PATH}")
