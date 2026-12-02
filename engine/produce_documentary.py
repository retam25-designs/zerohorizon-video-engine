"""
ZeroHorizon Brief: Master 16:9 Long-Form Documentary Engine
Generates 1920x1080 60 FPS high-end video essays with:
1. Multi-chapter narrative structure (Fenrir 24kHz voiceover)
2. 16:9 Widescreen Mac browser investigation mockups & yellow highlighter sweeps
3. High-contrast forensic data dashboards (spectro-astrometry / Eddington ratios)
4. NASA simulation B-roll integration
5. Elegant 32pt documentary subtitles and ambient sub-bass space drone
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

DOC_WIDTH = 1920
DOC_HEIGHT = 1080
SCENE_DIR = "clean_scenes_16x9"
os.makedirs(SCENE_DIR, exist_ok=True)
os.makedirs("output", exist_ok=True)

def get_fonts():
    try:
        font_header = ImageFont.truetype("arialbd.ttf", 26)
        font_chapter_tag = ImageFont.truetype("arialbd.ttf", 22)
        font_chapter_title = ImageFont.truetype("arialbd.ttf", 36)
        font_body = ImageFont.truetype("arial.ttf", 24)
        font_quote = ImageFont.truetype("georgiai.ttf", 28)
    except:
        font_header = font_chapter_tag = font_chapter_title = font_body = font_quote = ImageFont.load_default()
    return font_header, font_chapter_tag, font_chapter_title, font_body, font_quote

def draw_top_broadcast_bar(draw, category="ASTROPHYSICS // INVESTIGATION"):
    f_header, _, _, _, _ = get_fonts()
    draw.rectangle([(0, 48), (DOC_WIDTH, 52)], fill=(56, 189, 248))
    draw.text((70, 68), "ZERO HORIZON BRIEF", font=f_header, fill=(255, 255, 255))
    draw.text((DOC_WIDTH - 550, 68), category, font=f_header, fill=(56, 189, 248))

def build_widescreen_scenes():
    print("[1/4] Generating 16:9 Widescreen Documentary Scenes...")
    f_header, f_tag, f_title, f_body, f_quote = get_fonts()

    # Base 16:9 Cosmic Canvas
    cosmic_pure = Image.open("assets/jwst_cosmic_pure.png")
    # Resize to fill 1920x1080
    base_bg = cosmic_pure.resize((DOC_WIDTH, 1400), Image.Resampling.LANCZOS)
    base_16x9 = Image.new("RGB", (DOC_WIDTH, DOC_HEIGHT), (3, 7, 18))
    base_16x9.paste(base_bg, (0, -100))
    # Dark vignette overlay
    dark_overlay = Image.new("RGBA", (DOC_WIDTH, DOC_HEIGHT), (3, 7, 18, 110))
    base_16x9.paste(dark_overlay, (0, 0), dark_overlay)
    base_16x9.save(f"{SCENE_DIR}/doc_base_cosmic.png")

    # Scene 1: Chapter 01 - The Anomaly Hook
    s1 = base_16x9.copy()
    d1 = ImageDraw.Draw(s1)
    draw_top_broadcast_bar(d1, "DEEP SPACE // JWST NIRSPEC-IFS")
    # Chapter Title Card (Lower-Left)
    d1.rounded_rectangle([(80, 840), (880, 980)], radius=12, fill=(3, 7, 18, 230), outline=(250, 204, 21), width=2)
    d1.text((110, 865), "CHAPTER 01 // THE ANOMALOUS DETECTION", font=f_tag, fill=(250, 204, 21))
    d1.text((110, 905), "GALAXY J0148-4214 • 12.5B LIGHT-YEARS", font=f_title, fill=(255, 255, 255))
    s1.save(f"{SCENE_DIR}/doc_scene_1_anomaly.png")

    # Scene 2: Chapter 02 - Peer-Reviewed Evidence (Mac Browser Widescreen)
    s2 = ImageEnhance.Brightness(base_16x9).enhance(0.3).filter(ImageFilter.GaussianBlur(12))
    browser_raw = Image.open("assets/sciencedaily_browser.png") # 1040x1140
    # Center the browser card
    bw, bh = browser_raw.size
    scale_factor = 860.0 / bh
    new_w, new_h = int(bw * scale_factor), int(bh * scale_factor)
    browser_scaled = browser_raw.resize((new_w, new_h), Image.Resampling.LANCZOS)
    bx = (DOC_WIDTH - new_w) // 2
    by = 130
    s2.paste(browser_scaled, (bx, by), browser_scaled if browser_scaled.mode == "RGBA" else None)
    d2 = ImageDraw.Draw(s2)
    draw_top_broadcast_bar(d2, "PEER-REVIEWED EVIDENCE // SCIENCEDAILY")
    d2.rounded_rectangle([(80, 880), (740, 1000)], radius=12, fill=(3, 7, 18, 230), outline=(56, 189, 248), width=2)
    d2.text((110, 900), "CHAPTER 02 // FORENSIC EVIDENCE", font=f_tag, fill=(56, 189, 248))
    d2.text((110, 935), "LEAD AUTHOR: DR. HANNAH ÜBLER (MPE)", font=f_title, fill=(255, 255, 255))
    s2.save(f"{SCENE_DIR}/doc_scene_2_evidence.png")

    # Scene 3: Chapter 03 - Telemetry & Eddington Limit Breach
    s3 = ImageEnhance.Brightness(base_16x9).enhance(0.25).filter(ImageFilter.GaussianBlur(10))
    table_chart = Image.open("assets/forensic_table_chart.png")
    # Table scale
    tw, th = table_chart.size
    t_scale = 820.0 / th
    ntw, nth = int(tw * t_scale), int(th * t_scale)
    table_scaled = table_chart.resize((ntw, nth), Image.Resampling.LANCZOS)
    tx = (DOC_WIDTH - ntw) // 2
    s3.paste(table_scaled, (tx, 140))
    d3 = ImageDraw.Draw(s3)
    draw_top_broadcast_bar(d3, "FORENSIC SPECTRO-ASTROMETRY DATA")
    d3.rounded_rectangle([(80, 880), (840, 1000)], radius=12, fill=(3, 7, 18, 230), outline=(239, 68, 68), width=2)
    d3.text((110, 900), "CHAPTER 03 // SUPER-EDDINGTON BREACH", font=f_tag, fill=(239, 68, 68))
    d3.text((110, 935), "ACCRETION FEEDING: 400% PHYSICS LIMIT", font=f_title, fill=(255, 255, 255))
    s3.save(f"{SCENE_DIR}/doc_scene_3_telemetry.png")

    # Scene 4: Chapter 04 - Gravitational Wave Recoil
    s4 = base_16x9.copy()
    d4 = ImageDraw.Draw(s4)
    draw_top_broadcast_bar(d4, "TACTICAL DYNAMICS // GRAVITATIONAL RECOIL")
    d4.rounded_rectangle([(80, 880), (820, 1000)], radius=12, fill=(3, 7, 18, 230), outline=(56, 189, 248), width=2)
    d4.text((110, 900), "CHAPTER 04 // THE ROGUE MONSTER", font=f_tag, fill=(56, 189, 248))
    d4.text((110, 935), "AGN-C EJECTED 5,500 LIGHT-YEARS", font=f_title, fill=(255, 255, 255))
    s4.save(f"{SCENE_DIR}/doc_scene_4_recoil.png")

    # Scene 5: Chapter 05 - Outro & Subscription Call
    s5 = base_16x9.copy()
    d5 = ImageDraw.Draw(s5)
    draw_top_broadcast_bar(d5, "COSMOLOGICAL SYNTHESIS // CONCLUSION")
    d5.rounded_rectangle([(80, 840), (960, 980)], radius=12, fill=(3, 7, 18, 230), outline=(250, 204, 21), width=2)
    d5.text((110, 865), "CHAPTER 05 // REWRITING THE COSMIC TIMELINE", font=f_tag, fill=(250, 204, 21))
    d5.text((110, 905), "SUBSCRIBE TO ZEROHORIZON BRIEF", font=f_title, fill=(255, 255, 255))
    s5.save(f"{SCENE_DIR}/doc_scene_5_conclusion.png")

    print(" -> All 16:9 documentary scenes generated successfully!")

def generate_documentary_subtitles(audio_path, output_ass_path="output/doc_subtitles.ass"):
    print("[2/4] Generating 16:9 Documentary Subtitles with faster-whisper...")
    model = faster_whisper.WhisperModel("tiny", device="cpu")
    segments, _ = model.transcribe(audio_path, word_timestamps=True)

    def format_ts(seconds):
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = seconds % 60
        return f"{h:01d}:{m:02d}:{s:05.2f}"

    ass_header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: DocSub,Segoe UI,32,&H00FFFFFF,&H0038BDF8,&H000B0F19,&H80000000,-1,0,0,0,100,100,0.5,0,1,2.5,0,2,200,200,80,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for s in segments:
        words = [w for w in s.words if w.word.strip()]
        chunk_size = 6
        for i in range(0, len(words), chunk_size):
            chunk = words[i:i + chunk_size]
            if not chunk:
                continue
            c_start = format_ts(chunk[0].start)
            c_end = format_ts(chunk[-1].end)
            text = " ".join([w.word.strip() for w in chunk])
            events.append(f"Dialogue: 0,{c_start},{c_end},DocSub,,0,0,0,,{text}")

    with open(output_ass_path, "w", encoding="utf-8") as f:
        f.write(ass_header)
        f.write("\n".join(events))
    print(f" -> Subtitles saved to: {output_ass_path}")
    return output_ass_path

if __name__ == "__main__":
    build_widescreen_scenes()
