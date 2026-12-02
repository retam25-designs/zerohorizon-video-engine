import os
import json
import math
import subprocess
from PIL import Image, ImageDraw, ImageFont

def render_short_video(
    audio_path: str = "voiceover.mp3",
    timestamps_path: str = "timestamps.json",
    card_path: str = "test_card.png",
    highlight_text: str = "defies existing astrophysics models",
    output_mp4: str = "output/demo_short.mp4",
    title: str = "Deep Space Signal Anomaly"
):
    """
    Renders a high-retention 1080x1920 60fps YouTube Short with:
    - Ambient dark-mode mesh canvas
    - Elevated source card with slide-in animation
    - Vox-style kinetic highlighter sweep synchronized to voice timestamps
    - Dynamic kinetic active-word subtitles
    """
    os.makedirs(os.path.dirname(output_mp4), exist_ok=True)
    
    # 1. Load timestamps
    with open(timestamps_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    words = data.get("words", [])
    total_duration = data.get("total_duration", 5.0)
    
    # 2. Find highlight start and end time from words
    hl_words = [w.strip().lower() for w in highlight_text.split()]
    hl_start = total_duration * 0.4
    hl_end = total_duration * 0.8
    
    # Match sequence of words
    if words and hl_words:
        for i in range(len(words) - len(hl_words) + 1):
            sub = [re_clean(w["word"]) for w in words[i:i+len(hl_words)]]
            if sub == hl_words:
                hl_start = words[i]["start"]
                hl_end = words[i+len(hl_words)-1]["end"]
                break
                
    print(f"[Engine] Audio duration: {total_duration}s | Highlight window: {hl_start:.2f}s -> {hl_end:.2f}s")
    
    # 3. Build ASS subtitle file for kinetic active-word captions
    ass_path = "temp_subtitles.ass"
    build_kinetic_ass(words, ass_path)
    
    # 4. Generate frame sequence or dynamic FFmpeg filtergraph for the card + highlighter
    # Using FFmpeg drawbox and overlay filters for pristine 60fps rendering
    card_img = Image.open(card_path)
    cw, ch = card_img.size
    
    # Card centered horizontally: X = (1080 - cw) / 2
    card_x = (1080 - cw) // 2
    # Card placed in upper-middle: Y = 460
    card_y = 460
    
    # Highlight box coordinates inside card relative to video canvas
    # Default fallback if coordinates not passed
    hl_box_x = card_x + 70
    hl_box_y = card_y + 195
    hl_box_w = 420
    hl_box_h = 44
    
    # FFmpeg command:
    # Filter 0: 1080x1920 dark ambient canvas with subtle vignette
    # Filter 1: Overlay card with spring pop / fade in
    # Filter 2: Drawbox with animated width from hl_start to hl_end
    # Filter 3: Subtitles filter with custom ASS styles
    
    # Calculate sweep expression: min(hl_box_w, max(0, (t - hl_start) / (hl_end - hl_start) * hl_box_w))
    sweep_expr = f"min({hl_box_w},max(0,({hl_box_w}/({hl_end - hl_start}))*(t-{hl_start})))"
    
    filter_complex = (
        f"color=c=0x0b0f19:s=1080x1920:d={total_duration+0.5}:r=60[bg];"
        f"[0:v]scale=1080:1920[v0];"
        f"[bg]drawbox=x=0:y=0:w=1080:h=1920:color=0x111827@0.8:t=fill[dark_bg];"
        f"[dark_bg][1:v]overlay=x='{card_x}':y='if(lt(t,0.5),{card_y}+50*(1-t/0.5),{card_y})':enable='between(t,0,{total_duration})'[with_card];"
        f"[with_card]drawbox=x={hl_box_x}:y={hl_box_y}:w='{sweep_expr}':h={hl_box_h}:color=0xFEE024@0.65:t=fill:enable='between(t,{hl_start},{total_duration})'[highlighted];"
        f"[highlighted]ass={ass_path}[final_v]"
    )
    
    cmd = [
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c=0x090d16:s=1080x1920:d={total_duration+0.5}:r=60",
        "-i", card_path,
        "-i", audio_path,
        "-filter_complex", filter_complex,
        "-map", "[final_v]",
        "-map", "2:a",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-t", str(total_duration),
        output_mp4
    ]
    
    print("[Engine] Executing FFmpeg render pipeline...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"[OK] Master Short rendered successfully: {output_mp4}")
    else:
        print("[Error] FFmpeg render failed:")
        print(res.stderr[-600:])
    return output_mp4

def re_clean(text: str) -> str:
    import re
    return re.sub(r"[^a-zA-Z0-9]", "", text).lower()

def build_kinetic_ass(words: list, ass_path: str):
    """
    Builds styled ASS subtitle file with yellow active-word emphasis and bold font.
    """
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,64,&H00FFFFFF,&H0000FFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5,0,2,80,80,320,1
Style: ActiveWord,Arial,72,&H0024E0FE,&H0000FFFF,&H00000000,&H80000000,-1,0,0,0,105,105,0,0,1,6,0,2,80,80,320,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    # Group words into clusters of 3-4 words for dynamic reading pacing
    events = []
    chunk_size = 4
    for i in range(0, len(words), chunk_size):
        chunk = words[i:i+chunk_size]
        if not chunk:
            continue
        c_start = format_ass_time(chunk[0]["start"])
        c_end = format_ass_time(chunk[-1]["end"] + 0.1)
        
        # Highlight each word dynamically during its specific start/end window
        for w_idx, w in enumerate(chunk):
            w_start = format_ass_time(w["start"])
            w_end = format_ass_time(w["end"])
            
            # Format phrase with current word highlighted in yellow
            text_parts = []
            for other in chunk:
                if other == w:
                    text_parts.append(r"{\c&H0024E0FE\b1}" + other["word"] + r"{\r}")
                else:
                    text_parts.append(r"{\c&H00FFFFFF\b1}" + other["word"] + r"{\r}")
            phrase = " ".join(text_parts)
            events.append(f"Dialogue: 0,{w_start},{w_end},Default,,0,0,0,,{phrase}")
            
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(header + "\n".join(events))

def format_ass_time(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    cs = int(round((seconds - int(seconds)) * 100))
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

if __name__ == "__main__":
    render_short_video()
