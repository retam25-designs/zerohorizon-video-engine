"""
ZeroHorizon Brief: Master Doodle & Sketch Explainer Suite
Renders high-retention 1920x1080 chalkboard/blueprint style doodle illustrations.
Uses subtle procedural jitter and sketch lines to create an organic, engaging,
intuitive visual explanation for curious non-professional viewers.
"""

import os
import math
import random
import textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from pathlib import Path
ROOT_DIR = os.environ.get("ZEROHORIZON_ROOT", str(Path(__file__).resolve().parent))
os.makedirs(ROOT_DIR, exist_ok=True)

DOODLE_DIR = "assets/doodles"
os.makedirs(DOODLE_DIR, exist_ok=True)

W, H = 1920, 1080

def get_fonts():
    font_paths = [
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/comicbd.ttf",
        "C:/Windows/Fonts/consola.ttf"
    ]
    bold_p = font_paths[0] if os.path.exists(font_paths[0]) else font_paths[1]
    sketch_p = "C:/Windows/Fonts/comicbd.ttf" if os.path.exists("C:/Windows/Fonts/comicbd.ttf") else bold_p
    mono_p = font_paths[3] if os.path.exists(font_paths[3]) else bold_p
    
    return {
        "header": ImageFont.truetype(bold_p, 36),
        "title": ImageFont.truetype(bold_p, 46),
        "sketch_h1": ImageFont.truetype(sketch_p, 34),
        "sketch_body": ImageFont.truetype(sketch_p, 24),
        "chalk_sub": ImageFont.truetype(mono_p, 22),
    }

fonts = get_fonts()

def create_chalkboard_base(title="SKETCH EXPLAINER", topic="THE INTUITIVE MECHANISM"):
    # Dark slate chalkboard background (#0a0f1d)
    canvas = Image.new("RGB", (W, H), (10, 15, 29))
    draw = ImageDraw.Draw(canvas)
    
    # Subtle chalkboard grid texture
    for x in range(60, W - 60, 60):
        for y in range(80, H - 140, 60):
            draw.point((x, y), fill=(24, 34, 52))
            
    # Chalk border
    draw.rounded_rectangle([(50, 40), (W - 50, H - 140)], radius=18, outline=(40, 56, 84), width=2)
    
    # Top header bar
    draw.text((80, 55), "ZEROHORIZON BRIEF // DOODLE EXPLAINER", font=fonts["chalk_sub"], fill=(56, 189, 248))
    
    bbox = draw.textbbox((0, 0), title, font=fonts["chalk_sub"])
    t_w = bbox[2] - bbox[0]
    draw.text((W - 80 - t_w, 55), title, font=fonts["chalk_sub"], fill=(250, 204, 21))
    
    draw.line([(80, 95), (W - 80, 95)], fill=(30, 45, 70), width=2)
    draw.text((80, 115), topic, font=fonts["title"], fill=(255, 255, 255))
    
    # Bottom reserved subtitle safe zone marker at y=940
    draw.line([(80, 930), (W - 80, 930)], fill=(20, 28, 45), width=1)
    
    return canvas, draw

def draw_sketch_line(draw, p1, p2, color=(255, 255, 255), width=3, jitter=2, seed=42):
    """Draws a line with subtle hand-drawn sketch jitter."""
    rng = random.Random(seed)
    x1, y1 = p1
    x2, y2 = p2
    dist = math.hypot(x2 - x1, y2 - y1)
    steps = max(int(dist / 20), 4)
    
    points = [p1]
    for i in range(1, steps):
        t = i / steps
        px = x1 + (x2 - x1) * t + rng.uniform(-jitter, jitter)
        py = y1 + (y2 - y1) * t + rng.uniform(-jitter, jitter)
        points.append((px, py))
    points.append(p2)
    
    for i in range(len(points) - 1):
        draw.line([points[i], points[i+1]], fill=color, width=width)

def draw_sketch_arrow(draw, p1, p2, color=(56, 189, 248), width=3, head_len=18):
    draw_sketch_line(draw, p1, p2, color=color, width=width)
    x1, y1 = p1
    x2, y2 = p2
    angle = math.atan2(y2 - y1, x2 - x1)
    
    a1 = (x2 - head_len * math.cos(angle - math.pi / 6), y2 - head_len * math.sin(angle - math.pi / 6))
    a2 = (x2 - head_len * math.cos(angle + math.pi / 6), y2 - head_len * math.sin(angle + math.pi / 6))
    
    draw.line([p2, a1], fill=color, width=width)
    draw.line([p2, a2], fill=color, width=width)

# =========================================================================
# DOODLE 1: RUBBER SHEET SPACETIME & GRAVITATIONAL LENS
# =========================================================================
def build_doodle_lensing_analogy():
    canvas, draw = create_chalkboard_base(
        title="PHYSICAL ANALOGY // GENERAL RELATIVITY",
        topic="THINK OF GRAVITY AS A BOWLING BALL ON A TRAMPOLINE"
    )
    
    # Left sketch box: The Trampoline
    box_w = 840
    box_h = 680
    y_b = 200
    x1 = 80
    draw.rounded_rectangle([(x1, y_b), (x1 + box_w, y_b + box_h)], radius=14, fill=(15, 23, 42, 200), outline=(56, 189, 248), width=2)
    draw.text((x1 + 30, y_b + 30), "1. THE STRETCHED RUBBER SHEET", font=fonts["sketch_h1"], fill=(56, 189, 248))
    
    # Curved grid lines representing depressed sheet
    cy_ball = y_b + 340
    cx_ball = x1 + 420
    for r in range(60, 320, 50):
        draw.ellipse([(cx_ball - r, cy_ball - r//2), (cx_ball + r, cy_ball + r//2)], outline=(30, 58, 95), width=2)
        
    # The heavy mass (dark matter core)
    draw.ellipse([(cx_ball - 55, cy_ball - 55), (cx_ball + 55, cy_ball + 55)], fill=(239, 68, 68), outline=(250, 204, 21), width=4)
    draw.text((cx_ball - 130, cy_ball - 100), "HEAVY CLUSTER CORE", font=fonts["chalk_sub"], fill=(250, 204, 21))
    draw.text((cx_ball - 110, cy_ball + 70), "(Sinks Deep into Spacetime)", font=fonts["chalk_sub"], fill=(148, 163, 184))
    
    # Text explanation
    y_exp = y_b + 470
    expl_lines = [
        ("• Space is not empty void; it behaves like a flexible fabric.", (255, 255, 255)),
        ("• A massive object creates a gravitational depression.", (255, 255, 255)),
        ("• Light travelling nearby has NO choice but to follow the curve!", (250, 204, 21))
    ]
    for bullet, col in expl_lines:
        for line in textwrap.wrap(bullet, width=42):
            draw.text((x1 + 30, y_exp), line, font=fonts["sketch_body"], fill=col)
            y_exp += 28
        y_exp += 6

    # Right sketch box: The Cosmic Magnifying Glass
    x2 = W - 80 - box_w
    draw.rounded_rectangle([(x2, y_b), (x2 + box_w, y_b + box_h)], radius=14, fill=(15, 23, 42, 200), outline=(52, 211, 153), width=2)
    draw.text((x2 + 30, y_b + 30), "2. THE COSMIC MAGNIFYING GLASS", font=fonts["sketch_h1"], fill=(52, 211, 153))
    
    # Sketched lens optics
    # Source star -> Bent rays -> Observer eye
    xs_src, ys_src = x2 + 100, y_b + 300
    xs_lens = x2 + 420
    xs_obs, ys_obs = x2 + 740, y_b + 300
    
    # Draw distant light source
    draw.ellipse([(xs_src - 20, ys_src - 20), (xs_src + 20, ys_src + 20)], fill=(250, 204, 21))
    draw.text((xs_src - 70, ys_src + 35), "DISTANT GALAXY", font=fonts["chalk_sub"], fill=(250, 204, 21))
    
    # Draw Lens
    draw.ellipse([(xs_lens - 40, ys_src - 140), (xs_lens + 40, ys_src + 140)], outline=(56, 189, 248), width=3)
    draw.text((xs_lens - 90, ys_src - 180), "XLSSC 122 GRAVITY", font=fonts["chalk_sub"], fill=(56, 189, 248))
    
    # Draw Light rays bent around
    draw_sketch_arrow(draw, (xs_src, ys_src), (xs_lens, ys_src - 110), color=(250, 204, 21), width=3)
    draw_sketch_arrow(draw, (xs_lens, ys_src - 110), (xs_obs, ys_obs), color=(56, 189, 248), width=3)
    
    draw_sketch_arrow(draw, (xs_src, ys_src), (xs_lens, ys_src + 110), color=(250, 204, 21), width=3)
    draw_sketch_arrow(draw, (xs_lens, ys_src + 110), (xs_obs, ys_obs), color=(56, 189, 248), width=3)
    
    # Observer (JWST Telescope)
    draw.ellipse([(xs_obs - 25, ys_obs - 25), (xs_obs + 25, ys_obs + 25)], fill=(52, 211, 153))
    draw.text((xs_obs - 50, ys_obs + 35), "JAMES WEBB", font=fonts["chalk_sub"], fill=(52, 211, 153))
    
    # Arcs callout
    draw.arc([(xs_lens - 70, ys_src - 130), (xs_lens + 70, ys_src + 130)], start=220, end=320, fill=(56, 189, 248), width=6)
    draw.arc([(xs_lens - 70, ys_src - 130), (xs_lens + 70, ys_src + 130)], start=40, end=140, fill=(56, 189, 248), width=6)
    draw.text((xs_lens - 110, ys_src + 155), "GIANT RELATIVISTIC ARCS", font=fonts["chalk_sub"], fill=(56, 189, 248))
    
    # Text explanation
    y_exp2 = y_b + 470
    expl_lines2 = [
        ("• Just like curved glass focuses sunlight, gravity bends light rays.", (255, 255, 255)),
        ("• The sharper the curve, the heavier the invisible mass inside.", (255, 255, 255)),
        ("• Webb measured arcs curved so sharply, normal matter CANNOT explain it!", (239, 68, 68))
    ]
    for bullet, col in expl_lines2:
        for line in textwrap.wrap(bullet, width=42):
            draw.text((x2 + 30, y_exp2), line, font=fonts["sketch_body"], fill=col)
            y_exp2 += 28
        y_exp2 += 6
    
    out_path = f"{DOODLE_DIR}/doodle_01_lensing_analogy.png"
    canvas.save(out_path)
    print(f" -> Generated Doodle 01: {out_path}")
    return out_path

# =========================================================================
# DOODLE 2: THE TIDAL TEAR & GHOST ORPHAN STARS
# =========================================================================
def build_doodle_orphan_stars():
    canvas, draw = create_chalkboard_base(
        title="COSMIC PHENOMENON // TIDAL STRIPPING",
        topic="HOW BILLIONS OF HOMELESS STARS ARE CAST INTO THE VOID"
    )
    
    box_w = W - 160
    box_h = 680
    y_b = 200
    x_b = 80
    draw.rounded_rectangle([(x_b, y_b), (x_b + box_w, y_b + box_h)], radius=14, fill=(15, 23, 42, 200), outline=(250, 204, 21), width=2)
    
    # 3 Stage Storyboard
    col_w = (box_w - 60) // 3
    
    # Stage 1: Spiral Galaxies Approaching
    x_c1 = x_b + 20
    draw.text((x_c1 + 20, y_b + 30), "STAGE 1: THE APPROACH", font=fonts["sketch_h1"], fill=(56, 189, 248))
    draw.ellipse([(x_c1 + 100, y_b + 180), (x_c1 + 220, y_b + 280)], outline=(56, 189, 248), width=3)
    draw.ellipse([(x_c1 + 320, y_b + 180), (x_c1 + 440, y_b + 280)], outline=(250, 204, 21), width=3)
    draw_sketch_arrow(draw, (x_c1 + 230, y_b + 230), (x_c1 + 280, y_b + 230), color=(255, 255, 255), width=3)
    draw_sketch_arrow(draw, (x_c1 + 310, y_b + 230), (x_c1 + 260, y_b + 230), color=(255, 255, 255), width=3)
    
    y_t1 = y_b + 380
    for line in textwrap.wrap("Two massive galaxies plunge toward each other at over 2,000 miles per second.", width=30):
        draw.text((x_c1 + 20, y_t1), line, font=fonts["sketch_body"], fill=(255, 255, 255))
        y_t1 += 32
    
    # Stage 2: Tidal Tearing
    x_c2 = x_c1 + col_w + 10
    draw.text((x_c2 + 20, y_b + 30), "STAGE 2: TIDAL TEAR", font=fonts["sketch_h1"], fill=(239, 68, 68))
    # Merging blob
    draw.ellipse([(x_c2 + 180, y_b + 170), (x_c2 + 360, y_b + 290)], fill=(120, 30, 30), outline=(239, 68, 68), width=3)
    # Ejected stars stream
    rng = random.Random(99)
    for _ in range(35):
        sx = rng.randint(x_c2 + 50, x_c2 + 500)
        sy = rng.randint(y_b + 120, y_b + 340)
        if math.hypot(sx - (x_c2 + 270), sy - (y_b + 230)) > 80:
            draw.point((sx, sy), fill=(250, 204, 21))
            draw.point((sx+1, sy), fill=(255, 255, 255))
            draw.point((sx, sy+1), fill=(250, 204, 21))
            
    y_t2 = y_b + 380
    for line in textwrap.wrap("Violent gravitational forces rip entire outer stellar envelopes apart, launching billions of stars into exile.", width=30):
        draw.text((x_c2 + 20, y_t2), line, font=fonts["sketch_body"], fill=(239, 68, 68))
        y_t2 += 32
    
    # Stage 3: Ghost Intracluster Light
    x_c3 = x_c2 + col_w + 10
    draw.text((x_c3 + 20, y_b + 30), "STAGE 3: THE GHOST GLOW", font=fonts["sketch_h1"], fill=(52, 211, 153))
    # Ghost cloud
    draw.ellipse([(x_c3 + 80, y_b + 130), (x_c3 + 460, y_b + 330)], fill=(20, 50, 60, 140), outline=(52, 211, 153), width=2)
    draw.text((x_c3 + 150, y_b + 215), "DIFFUSE GHOST GLOW", font=fonts["chalk_sub"], fill=(52, 211, 153))
    
    y_t3 = y_b + 380
    for line in textwrap.wrap("Homeless orphan stars now wander freely in the void, their starlight tracing the invisible dark matter core!", width=30):
        draw.text((x_c3 + 20, y_t3), line, font=fonts["sketch_body"], fill=(250, 204, 21))
        y_t3 += 32
    
    # Bottom callout
    draw.rounded_rectangle([(x_b + 40, y_b + 520), (x_b + box_w - 40, y_b + 640)], radius=10, fill=(3, 7, 18, 220), outline=(52, 211, 153), width=2)
    draw.text((x_b + 70, y_b + 540), "THE BREAKTHROUGH WEAPON:", font=fonts["chalk_sub"], fill=(52, 211, 153))
    
    y_call = y_b + 575
    for line in textwrap.wrap("Astronomers no longer have to guess where dark matter is hiding. The exiled orphan stars light it up like a lantern!", width=80):
        draw.text((x_b + 70, y_call), line, font=fonts["sketch_body"], fill=(255, 255, 255))
        y_call += 30

    out_path = f"{DOODLE_DIR}/doodle_02_orphan_stars.png"
    canvas.save(out_path)
    print(f" -> Generated Doodle 02: {out_path}")
    return out_path

if __name__ == "__main__":
    print("Building master doodle explainers...")
    build_doodle_lensing_analogy()
    build_doodle_orphan_stars()
    print("All master doodle explainers compiled successfully!")
