"""
ZeroHorizon Brief: Stickman Animation & Explainer Suite
Renders expressive, hand-drawn chalkboard stickman animations and diagrams (MinutePhysics / Vox style)
to visually translate complex physics and astronomical paradoxes into effortless, comforting analogies.
"""

import os
import math
import random
import textwrap
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from pathlib import Path
ROOT_DIR = os.environ.get("ZEROHORIZON_ROOT", str(Path(__file__).resolve().parent))
os.makedirs(ROOT_DIR, exist_ok=True)

STICKMAN_DIR = "assets/stickmen"
os.makedirs(STICKMAN_DIR, exist_ok=True)

W_16X9, H_16X9 = 1920, 1080
W_9X16, H_9X16 = 1080, 1920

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
        "title": ImageFont.truetype(bold_p, 44),
        "sketch_h1": ImageFont.truetype(sketch_p, 34),
        "sketch_body": ImageFont.truetype(sketch_p, 24),
        "chalk_sub": ImageFont.truetype(mono_p, 22),
        "huge_q": ImageFont.truetype(sketch_p, 54),
    }

fonts = get_fonts()

def draw_jitter_line(draw, p1, p2, color=(255, 255, 255), width=4, jitter=1.5, seed=None):
    """Draws an organic chalk/pencil jittered line."""
    rng = random.Random(seed) if seed is not None else random
    x1, y1 = p1
    x2, y2 = p2
    dist = math.hypot(x2 - x1, y2 - y1)
    steps = max(int(dist / 15), 3)
    
    pts = [p1]
    for i in range(1, steps):
        t = i / steps
        px = x1 + (x2 - x1) * t + rng.uniform(-jitter, jitter)
        py = y1 + (y2 - y1) * t + rng.uniform(-jitter, jitter)
        pts.append((px, py))
    pts.append(p2)
    
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i+1]], fill=color, width=width)

def draw_jitter_circle(draw, center, radius, color=(255, 255, 255), width=4, fill=None, jitter=1.5, seed=None):
    """Draws an organic hand-sketched circle/head."""
    rng = random.Random(seed) if seed is not None else random
    cx, cy = center
    num_pts = 32
    pts = []
    for i in range(num_pts):
        angle = (i / num_pts) * 2 * math.pi
        r = radius + rng.uniform(-jitter, jitter)
        px = cx + r * math.cos(angle)
        py = cy + r * math.sin(angle)
        pts.append((px, py))
    pts.append(pts[0])
    
    if fill:
        draw.polygon(pts, fill=fill)
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i+1]], fill=color, width=width)

def draw_stickman(draw, x, y, scale=1.0, pose="perplexed", color=(255, 255, 255), seed=42):
    """
    Renders an expressive chalkboard stickman character.
    x, y: Base standing ground position (between feet).
    scale: Size multiplier (1.0 = ~300px height).
    pose: 'perplexed', 'telescope', 'trampoline', 'pointer', 'walking'.
    """
    head_r = int(32 * scale)
    torso_len = int(100 * scale)
    leg_len = int(110 * scale)
    arm_len = int(90 * scale)
    
    hip_y = y - leg_len
    neck_y = hip_y - torso_len
    head_cy = neck_y - head_r
    
    # 1. Head
    draw_jitter_circle(draw, (x, head_cy), head_r, color=color, width=max(3, int(4 * scale)), fill=(15, 23, 42), seed=seed)
    
    # 2. Facial Expression based on pose
    eye_offset = int(10 * scale)
    eye_r = max(2, int(4 * scale))
    if pose == "perplexed":
        # Uneven questioning eyes (one small, one large)
        draw.ellipse([(x - eye_offset - eye_r, head_cy - eye_r), (x - eye_offset + eye_r, head_cy + eye_r)], fill=(250, 204, 21))
        draw.ellipse([(x + eye_offset - eye_r - 2, head_cy - eye_r - 4), (x + eye_offset + eye_r + 2, head_cy + eye_r)], fill=(250, 204, 21))
        # Wavy / flat confused mouth
        draw_jitter_line(draw, (x - eye_offset, head_cy + 14 * scale), (x + eye_offset, head_cy + 10 * scale), color=(250, 204, 21), width=2, seed=seed)
    elif pose == "telescope":
        # Eye focused forward towards the right
        draw.ellipse([(x + eye_offset, head_cy - 2), (x + eye_offset + 8 * scale, head_cy + 6 * scale)], fill=(56, 189, 248))
        # Small curious smile
        draw.arc([(x, head_cy + 8 * scale), (x + 16 * scale, head_cy + 18 * scale)], start=20, end=160, fill=(255, 255, 255), width=2)
    else:
        # Default curious dots
        draw.ellipse([(x - eye_offset, head_cy - 2), (x - eye_offset + 4, head_cy + 2)], fill=color)
        draw.ellipse([(x + eye_offset - 4, head_cy - 2), (x + eye_offset, head_cy + 2)], fill=color)
        draw_jitter_line(draw, (x - 6 * scale, head_cy + 12 * scale), (x + 6 * scale, head_cy + 12 * scale), color=color, width=2)

    # 3. Torso
    draw_jitter_line(draw, (x, neck_y), (x, hip_y), color=color, width=max(3, int(4 * scale)), seed=seed + 1)
    
    # 4. Limbs & Poses
    if pose == "perplexed":
        # Left arm scratching head
        elbow_l = (x - int(45 * scale), neck_y + int(30 * scale))
        hand_l = (x - int(10 * scale), head_cy - int(head_r * 0.7))
        draw_jitter_line(draw, (x, neck_y + 10), elbow_l, color=color, width=3, seed=seed+2)
        draw_jitter_line(draw, elbow_l, hand_l, color=color, width=3, seed=seed+3)
        
        # Right arm on hip / gesturing open
        elbow_r = (x + int(45 * scale), neck_y + int(50 * scale))
        hand_r = (x + int(20 * scale), hip_y - int(10 * scale))
        draw_jitter_line(draw, (x, neck_y + 10), elbow_r, color=color, width=3, seed=seed+4)
        draw_jitter_line(draw, elbow_r, hand_r, color=color, width=3, seed=seed+5)
        
        # Legs: standing slightly shifted
        knee_l = (x - int(30 * scale), hip_y + int(55 * scale))
        foot_l = (x - int(35 * scale), y)
        draw_jitter_line(draw, (x, hip_y), knee_l, color=color, width=3, seed=seed+6)
        draw_jitter_line(draw, knee_l, foot_l, color=color, width=3, seed=seed+7)
        
        knee_r = (x + int(25 * scale), hip_y + int(55 * scale))
        foot_r = (x + int(30 * scale), y)
        draw_jitter_line(draw, (x, hip_y), knee_r, color=color, width=3, seed=seed+8)
        draw_jitter_line(draw, knee_r, foot_r, color=color, width=3, seed=seed+9)
        
        # Animated floating question marks around head
        draw.text((x + int(45 * scale), head_cy - int(45 * scale)), "?", font=fonts["huge_q"], fill=(250, 204, 21))
        draw.text((x + int(85 * scale), head_cy - int(75 * scale)), "?", font=fonts["sketch_h1"], fill=(239, 68, 68))
        
    elif pose == "telescope":
        # Hands grasping telescope barrel
        scope_len = int(140 * scale)
        scope_start = (x + int(10 * scale), head_cy)
        scope_end = (x + int(10 * scale) + int(scope_len * 0.9), head_cy - int(scope_len * 0.5))
        
        # Telescope tube (cyan)
        draw_jitter_line(draw, scope_start, scope_end, color=(56, 189, 248), width=max(4, int(6 * scale)), seed=seed+10)
        # Eyepiece
        draw_jitter_line(draw, (scope_start[0] - 8, scope_start[1] + 4), scope_start, color=(250, 204, 21), width=4)
        # Objective lens ring
        draw.line([(scope_end[0] - 6, scope_end[1] - 12), (scope_end[0] + 6, scope_end[1] + 12)], fill=(56, 189, 248), width=5)
        
        # Tripod stand
        pivot = (scope_start[0] + int(scope_len * 0.4), scope_start[1] - int(scope_len * 0.2))
        ground_y = y
        draw_jitter_line(draw, pivot, (pivot[0] - int(40 * scale), ground_y), color=(148, 163, 184), width=3)
        draw_jitter_line(draw, pivot, (pivot[0] + int(10 * scale), ground_y), color=(148, 163, 184), width=3)
        draw_jitter_line(draw, pivot, (pivot[0] + int(60 * scale), ground_y), color=(148, 163, 184), width=3)
        
        # Arms reaching to scope
        hand_pos = (pivot[0] - int(15 * scale), pivot[1] + int(5 * scale))
        draw_jitter_line(draw, (x, neck_y + 10), hand_pos, color=color, width=3, seed=seed+11)
        
        # Legs leaning slightly forward
        draw_jitter_line(draw, (x, hip_y), (x - int(20 * scale), y), color=color, width=3, seed=seed+12)
        draw_jitter_line(draw, (x, hip_y), (x + int(15 * scale), y), color=color, width=3, seed=seed+13)
        
        # Sketched dashed sightline to stars
        sight_end = (scope_end[0] + int(180 * scale), scope_end[1] - int(100 * scale))
        draw_jitter_line(draw, scope_end, sight_end, color=(250, 204, 21), width=2, seed=seed+14)
        # Sparkle star at focal point
        draw.text((sight_end[0] + 5, sight_end[1] - 25), "★", font=fonts["sketch_h1"], fill=(250, 204, 21))

    elif pose == "trampoline":
        # Mid-air jumping posture on a sagging trampoline
        # Arms spread wide in exhilaration
        hand_l = (x - int(75 * scale), neck_y - int(30 * scale))
        hand_r = (x + int(75 * scale), neck_y - int(30 * scale))
        draw_jitter_line(draw, (x, neck_y + 10), hand_l, color=color, width=3, seed=seed+15)
        draw_jitter_line(draw, (x, neck_y + 10), hand_r, color=color, width=3, seed=seed+16)
        
        # Legs bent upward (tucked knees)
        knee_l = (x - int(45 * scale), hip_y + int(35 * scale))
        foot_l = (x - int(35 * scale), hip_y + int(70 * scale))
        draw_jitter_line(draw, (x, hip_y), knee_l, color=color, width=3, seed=seed+17)
        draw_jitter_line(draw, knee_l, foot_l, color=color, width=3, seed=seed+18)
        
        knee_r = (x + int(45 * scale), hip_y + int(35 * scale))
        foot_r = (x + int(35 * scale), hip_y + int(70 * scale))
        draw_jitter_line(draw, (x, hip_y), knee_r, color=color, width=3, seed=seed+19)
        draw_jitter_line(draw, knee_r, foot_r, color=color, width=3, seed=seed+20)
        
        # Downward motion impact lines
        for dx in [-20, 0, 20]:
            draw_jitter_line(draw, (x + int(dx * scale), hip_y + int(85 * scale)), 
                             (x + int(dx * scale), hip_y + int(115 * scale)), 
                             color=(56, 189, 248), width=2, seed=seed+21)

    return (x, head_cy, y)

# =========================================================================
# COMPOSITE STORYBOARD DOODLE CARDS WITH STICKMEN
# =========================================================================

def build_card_perplexed_physicists():
    """
    Renders 1920x1080 chalkboard card:
    Two stickmen physicists scratching heads next to a broken cosmological timeline board.
    """
    canvas = Image.new("RGB", (W_16X9, H_16X9), (10, 15, 29))
    draw = ImageDraw.Draw(canvas)
    
    # Subtle chalkboard grid
    for px in range(60, W_16X9 - 60, 60):
        for py in range(80, H_16X9 - 140, 60):
            draw.point((px, py), fill=(24, 34, 52))
            
    # Chalk border
    draw.rounded_rectangle([(50, 40), (W_16X9 - 50, H_16X9 - 140)], radius=18, outline=(40, 56, 84), width=2)
    
    # Header
    draw.text((80, 55), "ZEROHORIZON BRIEF // STICKMAN ANALOGY", font=fonts["chalk_sub"], fill=(56, 189, 248))
    draw.text((W_16X9 - 480, 55), "STANDARD COSMOLOGY VS REALITY", font=fonts["chalk_sub"], fill=(250, 204, 21))
    draw.line([(80, 95), (W_16X9 - 80, 95)], fill=(30, 45, 70), width=2)
    draw.text((80, 115), "WHY PHYSICISTS ARE LOSING SLEEP OVER THIS DATA", font=fonts["title"], fill=(255, 255, 255))
    
    # Left Side: The Perplexed Stickman
    draw_stickman(draw, x=340, y=800, scale=1.35, pose="perplexed", color=(255, 255, 255), seed=101)
    draw.text((230, 825), "DR. THEORIST", font=fonts["chalk_sub"], fill=(148, 163, 184))
    draw.text((180, 855), "(Standard Model Advocate)", font=fonts["chalk_sub"], fill=(100, 116, 139))
    
    # Speech bubble from Stickman
    bubble_box = [(120, 210), (560, 370)]
    draw.rounded_rectangle(bubble_box, radius=16, fill=(15, 23, 42), outline=(250, 204, 21), width=3)
    draw_jitter_line(draw, (340, 370), (340, 420), color=(250, 204, 21), width=3)
    bubble_text = [
        "\"Wait... according to our equations,",
        "a cluster this heavy shouldn't exist",
        "for another THREE BILLION years!",
        "Where did all this dark matter come from?!\""
    ]
    by = 225
    for b_line in bubble_text:
        draw.text((140, by), b_line, font=fonts["sketch_body"], fill=(250, 204, 21) if "THREE" in b_line else (255, 255, 255))
        by += 32

    # Right Side: Sketched Comparison Blackboard
    rx = 640
    rw = 1200
    ry = 200
    rh = 680
    draw.rounded_rectangle([(rx, ry), (rx + rw, ry + rh)], radius=14, fill=(15, 23, 42, 220), outline=(56, 189, 248), width=2)
    
    # Blackboard title
    draw.text((rx + 40, ry + 30), "THE CONFLICT EXPLAINED SIMPLY", font=fonts["sketch_h1"], fill=(56, 189, 248))
    
    # Column A: What Textbook Says
    c1_x = rx + 50
    c1_w = 520
    draw.rounded_rectangle([(c1_x, ry + 90), (c1_x + c1_w, ry + 620)], radius=10, fill=(20, 30, 50), outline=(100, 116, 139), width=1)
    draw.text((c1_x + 30, ry + 115), "WHAT TEXTBOOKS PREDICT", font=fonts["chalk_sub"], fill=(148, 163, 184))
    
    # Sketched slow growth ladder
    for step_i in range(3):
        sy = ry + 170 + step_i * 90
        draw.rectangle([(c1_x + 40, sy), (c1_x + 100 + step_i * 60, sy + 40)], outline=(100, 116, 139), width=2)
        draw.text((c1_x + 180, sy + 8), f"Stage {step_i+1}: Slow Gas Pull", font=fonts["sketch_body"], fill=(148, 163, 184))
    
    points_a = [
        "• Clusters assemble gradually.",
        "• Dark matter takes 8-10 billion years to settle into a dense core.",
        "• Early universe should only have small, scruffy proto-clusters."
    ]
    pay = ry + 450
    for p in points_a:
        for pl in textwrap.wrap(p, width=32):
            draw.text((c1_x + 25, pay), pl, font=fonts["sketch_body"], fill=(148, 163, 184))
            pay += 26
        pay += 6

    # Column B: What James Webb Actually Found (XLSSC 122)
    c2_x = rx + 610
    c2_w = 540
    draw.rounded_rectangle([(c2_x, ry + 90), (c2_x + c2_w, ry + 620)], radius=10, fill=(24, 20, 38), outline=(239, 68, 68), width=2)
    draw.text((c2_x + 30, ry + 115), "WHAT WEBB ACTUALLY FOUND", font=fonts["chalk_sub"], fill=(239, 68, 68))
    
    # Sketched instant colossal monster
    draw.ellipse([(c2_x + 40, ry + 160), (c2_x + 160, ry + 280)], fill=(239, 68, 68), outline=(250, 204, 21), width=3)
    draw.text((c2_x + 180, ry + 190), "XLSSC 122 CORE", font=fonts["sketch_h1"], fill=(250, 204, 21))
    draw.text((c2_x + 180, ry + 235), "10.4 Billion Years Ago!", font=fonts["chalk_sub"], fill=(239, 68, 68))
    
    points_b = [
        "• Razor-sharp gravitational arcs prove a hyper-dense core ALREADY existed.",
        "• Mature cluster at Cosmic Noon (z ~ 2).",
        "• Standard Lambda-CDM cosmology CANNOT produce this density this fast!"
    ]
    pby = ry + 320
    for p in points_b:
        for pl in textwrap.wrap(p, width=33):
            draw.text((c2_x + 25, pby), pl, font=fonts["sketch_body"], fill=(255, 255, 255) if "Standard" not in pl else (250, 204, 21))
            pby += 28
        pby += 8

    # Bottom safe line
    draw.line([(80, 930), (W_16X9 - 80, 930)], fill=(20, 28, 45), width=1)
    
    out_path = f"{STICKMAN_DIR}/stickman_01_perplexed_physicist.png"
    canvas.save(out_path)
    print(f" -> Generated Stickman Card 01: {out_path}")
    return out_path

def build_card_observer_telescope():
    """
    Renders 1920x1080 chalkboard card:
    Stickman observing through telescope with curved relativistic light rays bypassing a dark matter core.
    """
    canvas = Image.new("RGB", (W_16X9, H_16X9), (10, 15, 29))
    draw = ImageDraw.Draw(canvas)
    
    # Grid
    for px in range(60, W_16X9 - 60, 60):
        for py in range(80, H_16X9 - 140, 60):
            draw.point((px, py), fill=(24, 34, 52))
            
    # Border
    draw.rounded_rectangle([(50, 40), (W_16X9 - 50, H_16X9 - 140)], radius=18, outline=(40, 56, 84), width=2)
    
    # Header
    draw.text((80, 55), "ZEROHORIZON BRIEF // STICKMAN ANALOGY", font=fonts["chalk_sub"], fill=(56, 189, 248))
    draw.text((W_16X9 - 420, 55), "COSMIC LENSING IN ACTION", font=fonts["chalk_sub"], fill=(52, 211, 153))
    draw.line([(80, 95), (W_16X9 - 80, 95)], fill=(30, 45, 70), width=2)
    draw.text((80, 115), "HOW GRAVITATIONAL LENSING TURNS MASS INTO A MAGNIFYING GLASS", font=fonts["title"], fill=(255, 255, 255))
    
    # Left Side: Stickman at Telescope
    draw_stickman(draw, x=280, y=780, scale=1.3, pose="telescope", color=(255, 255, 255), seed=202)
    draw.text((180, 810), "OBSERVER ON EARTH / JWST", font=fonts["chalk_sub"], fill=(52, 211, 153))
    
    # Mid-to-Right: Full Optics Diagram
    dx = 550
    dy = 220
    dw = 1290
    dh = 660
    draw.rounded_rectangle([(dx, dy), (dx + dw, dy + dh)], radius=14, fill=(15, 23, 42, 220), outline=(52, 211, 153), width=2)
    draw.text((dx + 40, dy + 35), "THE RELATIVISTIC LIGHT PATH", font=fonts["sketch_h1"], fill=(52, 211, 153))
    
    # Distant Background Galaxy (Source)
    gx, gy = dx + 1100, dy + 330
    draw.ellipse([(gx - 30, gy - 30), (gx + 30, gy + 30)], fill=(250, 204, 21), outline=(255, 255, 255), width=2)
    draw.text((gx - 90, gy + 45), "DISTANT GALAXY", font=fonts["chalk_sub"], fill=(250, 204, 21))
    draw.text((gx - 110, gy + 75), "(13 Billion Light-Years)", font=fonts["chalk_sub"], fill=(148, 163, 184))
    
    # The Foreground Cluster / Lens
    lx, ly = dx + 560, dy + 330
    draw.ellipse([(lx - 70, ly - 70), (lx + 70, ly + 70)], fill=(30, 45, 80), outline=(56, 189, 248), width=3)
    draw.ellipse([(lx - 25, ly - 25), (lx + 25, ly + 25)], fill=(239, 68, 68))
    draw.text((lx - 120, ly - 110), "MASSIVE CLUSTER (XLSSC 122)", font=fonts["chalk_sub"], fill=(56, 189, 248))
    draw.text((lx - 100, ly + 90), "Invisible Dark Matter Core", font=fonts["chalk_sub"], fill=(239, 68, 68))
    
    # Observer focal point (where telescope eye meets rays)
    ox, oy = dx + 40, dy + 330
    
    # Upper Curved Ray
    draw_jitter_line(draw, (gx, gy), (lx, ly - 160), color=(250, 204, 21), width=4, seed=301)
    draw_jitter_line(draw, (lx, ly - 160), (ox, oy), color=(56, 189, 248), width=4, seed=302)
    
    # Lower Curved Ray
    draw_jitter_line(draw, (gx, gy), (lx, ly + 160), color=(250, 204, 21), width=4, seed=303)
    draw_jitter_line(draw, (lx, ly + 160), (ox, oy), color=(56, 189, 248), width=4, seed=304)
    
    # Bent Arcs seen by observer
    draw.arc([(lx - 110, ly - 190), (lx + 110, ly - 130)], start=30, end=150, fill=(56, 189, 248), width=6)
    draw.arc([(lx - 110, ly + 130), (lx + 110, ly + 190)], start=210, end=330, fill=(56, 189, 248), width=6)
    draw.text((lx - 90, ly - 225), "RAZOR-SHARP ARCS", font=fonts["sketch_h1"], fill=(56, 189, 248))
    
    # Intuitive Explanatory Text at bottom
    expls = [
        "1. Light travels along the curvature of space bent by mass.",
        "2. The more mass concentrated in the center, the sharper the bend.",
        "3. Webb saw arcs curved so tightly that only an impossible dark matter core explains it!"
    ]
    ey = dy + 510
    for e in expls:
        draw.text((dx + 50, ey), e, font=fonts["sketch_body"], fill=(255, 255, 255) if "Webb" not in e else (250, 204, 21))
        ey += 38
        
    out_path = f"{STICKMAN_DIR}/stickman_02_telescope_lensing.png"
    canvas.save(out_path)
    print(f" -> Generated Stickman Card 02: {out_path}")
    return out_path

def build_card_spacetime_trampoline():
    """
    Renders 1920x1080 chalkboard card:
    Stickman jumping on curved spacetime trampoline sheet demonstrating general relativity.
    """
    canvas = Image.new("RGB", (W_16X9, H_16X9), (10, 15, 29))
    draw = ImageDraw.Draw(canvas)
    
    # Grid
    for px in range(60, W_16X9 - 60, 60):
        for py in range(80, H_16X9 - 140, 60):
            draw.point((px, py), fill=(24, 34, 52))
            
    # Border
    draw.rounded_rectangle([(50, 40), (W_16X9 - 50, H_16X9 - 140)], radius=18, outline=(40, 56, 84), width=2)
    
    # Header
    draw.text((80, 55), "ZEROHORIZON BRIEF // STICKMAN ANALOGY", font=fonts["chalk_sub"], fill=(56, 189, 248))
    draw.text((W_16X9 - 420, 55), "EINSTEIN'S TRAMPOLINE", font=fonts["chalk_sub"], fill=(250, 204, 21))
    draw.line([(80, 95), (W_16X9 - 80, 95)], fill=(30, 45, 70), width=2)
    draw.text((80, 115), "HOW MASS DEFORMS THE FABRIC OF SPACE-TIME", font=fonts["title"], fill=(255, 255, 255))
    
    # Center: Giant Sagging Spacetime Trampoline
    cx = W_16X9 // 2
    cy = 660
    
    # Curved grid lines representing the sagging sheet
    for r in range(120, 720, 90):
        draw.arc([(cx - r, cy - r // 3), (cx + r, cy + r // 3)], start=0, end=180, fill=(30, 58, 95), width=2)
    
    # Center weight (Bowling Ball / Heavy Mass)
    draw.ellipse([(cx - 70, cy - 20), (cx + 70, cy + 120)], fill=(239, 68, 68), outline=(250, 204, 21), width=4)
    draw.text((cx - 160, cy + 140), "XLSSC 122 DARK MATTER CORE", font=fonts["chalk_sub"], fill=(250, 204, 21))
    draw.text((cx - 110, cy + 170), "(Immense Gravitational Well)", font=fonts["chalk_sub"], fill=(148, 163, 184))
    
    # Stickman jumping above the sagging depression
    draw_stickman(draw, x=cx, y=cy - 80, scale=1.3, pose="trampoline", color=(255, 255, 255), seed=404)
    
    # Callout speech bubble
    draw.rounded_rectangle([(cx + 120, cy - 360), (cx + 560, cy - 220)], radius=14, fill=(15, 23, 42), outline=(56, 189, 248), width=3)
    draw_jitter_line(draw, (cx + 120, cy - 240), (cx + 40, cy - 180), color=(56, 189, 248), width=3)
    c_lines = [
        "\"The heavier the mass,",
        "the deeper the sinkhole!",
        "Photons can't take a straight path—",
        "they must skate along the dip!\""
    ]
    ty = cy - 340
    for cl in c_lines:
        draw.text((cx + 145, ty), cl, font=fonts["sketch_body"], fill=(250, 204, 21) if "deeper" in cl else (255, 255, 255))
        ty += 30

    # Left Callout Box: What is Dark Matter?
    lx = 100
    ly = 240
    lw = 460
    lh = 500
    draw.rounded_rectangle([(lx, ly), (lx + lw, ly + lh)], radius=12, fill=(15, 23, 42, 220), outline=(100, 116, 139), width=1)
    draw.text((lx + 30, ly + 25), "KEY TAKEAWAY", font=fonts["sketch_h1"], fill=(56, 189, 248))
    takeaways = [
        "• Normal matter (stars, planets, gas) makes up only ~15% of all matter.",
        "• Invisible dark matter makes up the other ~85%.",
        "• You can't see it directly, but you CAN measure the depression it stamps into spacetime."
    ]
    tky = ly + 90
    for tk in takeaways:
        for tkl in textwrap.wrap(tk, width=30):
            draw.text((lx + 25, tky), tkl, font=fonts["sketch_body"], fill=(255, 255, 255))
            tky += 28
        tky += 10

    out_path = f"{STICKMAN_DIR}/stickman_03_spacetime_trampoline.png"
    canvas.save(out_path)
    print(f" -> Generated Stickman Card 03: {out_path}")
    return out_path

def compile_animated_stickman_clip(duration_sec=3.0, fps=24, output_path=f"{STICKMAN_DIR}/stickman_perplexed_anim.mp4"):
    """
    Renders a 24fps looping animation of the perplexed stickman scratching head with bobbing question marks.
    Exports to 1920x1080 MP4 video clip.
    """
    total_frames = int(duration_sec * fps)
    temp_dir = f"{STICKMAN_DIR}/temp_frames"
    os.makedirs(temp_dir, exist_ok=True)
    
    print(f"Rendering {total_frames} animation frames for stickman loop...")
    for frame_idx in range(total_frames):
        t = frame_idx / total_frames  # 0.0 to 1.0
        
        # Head scratch oscillation
        scratch_offset = math.sin(t * 4 * math.pi) * 8
        q_bob = math.sin(t * 2 * math.pi) * 12
        
        img = Image.new("RGB", (W_16X9, H_16X9), (10, 15, 29))
        d = ImageDraw.Draw(img)
        
        # Chalkboard base
        for px in range(60, W_16X9 - 60, 60):
            for py in range(80, H_16X9 - 140, 60):
                d.point((px, py), fill=(24, 34, 52))
        d.rounded_rectangle([(50, 40), (W_16X9 - 50, H_16X9 - 140)], radius=18, outline=(40, 56, 84), width=2)
        d.text((80, 55), "ZEROHORIZON BRIEF // ANIMATED SKETCH", font=fonts["chalk_sub"], fill=(56, 189, 248))
        d.text((80, 115), "THE PUZZLE OF THE EARLY UNIVERSE", font=fonts["title"], fill=(255, 255, 255))
        
        # Center Stickman
        sx = W_16X9 // 2
        sy = 780
        scale = 1.4
        
        head_r = int(32 * scale)
        torso_len = int(100 * scale)
        leg_len = int(110 * scale)
        hip_y = sy - leg_len
        neck_y = hip_y - torso_len
        head_cy = neck_y - head_r
        
        # Head
        draw_jitter_circle(d, (sx, head_cy), head_r, color=(255, 255, 255), width=4, fill=(15, 23, 42), seed=frame_idx)
        
        # Eyes
        eye_offset = int(10 * scale)
        d.ellipse([(sx - eye_offset - 3, head_cy - 3), (sx - eye_offset + 3, head_cy + 3)], fill=(250, 204, 21))
        d.ellipse([(sx + eye_offset - 4, head_cy - 6), (sx + eye_offset + 4, head_cy + 2)], fill=(250, 204, 21))
        # Mouth
        draw_jitter_line(d, (sx - 8, head_cy + 14), (sx + 8, head_cy + 10), color=(250, 204, 21), width=2, seed=frame_idx)
        
        # Torso
        draw_jitter_line(d, (sx, neck_y), (sx, hip_y), color=(255, 255, 255), width=4, seed=frame_idx + 1)
        
        # Scratching arm (animated offset)
        elbow_l = (sx - int(45 * scale) + int(scratch_offset * 0.4), neck_y + int(30 * scale))
        hand_l = (sx - int(10 * scale) + int(scratch_offset), head_cy - int(head_r * 0.7) + int(scratch_offset * 0.3))
        draw_jitter_line(d, (sx, neck_y + 10), elbow_l, color=(255, 255, 255), width=3, seed=frame_idx + 2)
        draw_jitter_line(d, elbow_l, hand_l, color=(255, 255, 255), width=3, seed=frame_idx + 3)
        
        # Right arm on hip
        elbow_r = (sx + int(45 * scale), neck_y + int(50 * scale))
        hand_r = (sx + int(20 * scale), hip_y - int(10 * scale))
        draw_jitter_line(d, (sx, neck_y + 10), elbow_r, color=(255, 255, 255), width=3, seed=frame_idx + 4)
        draw_jitter_line(d, elbow_r, hand_r, color=(255, 255, 255), width=3, seed=frame_idx + 5)
        
        # Legs
        draw_jitter_line(d, (sx, hip_y), (sx - int(30 * scale), sy), color=(255, 255, 255), width=3, seed=frame_idx + 6)
        draw_jitter_line(d, (sx, hip_y), (sx + int(25 * scale), sy), color=(255, 255, 255), width=3, seed=frame_idx + 7)
        
        # Bobbing Question marks
        d.text((sx + int(50 * scale), head_cy - int(45 * scale) + int(q_bob)), "?", font=fonts["huge_q"], fill=(250, 204, 21))
        d.text((sx + int(95 * scale), head_cy - int(80 * scale) - int(q_bob * 0.8)), "?", font=fonts["sketch_h1"], fill=(239, 68, 68))
        d.text((sx - int(80 * scale), head_cy - int(60 * scale) + int(q_bob * 0.5)), "?", font=fonts["sketch_h1"], fill=(56, 189, 248))
        
        # Subtitle safe zone
        d.line([(80, 930), (W_16X9 - 80, 930)], fill=(20, 28, 45), width=1)
        
        frame_file = f"{temp_dir}/frame_{frame_idx:04d}.png"
        img.save(frame_file)
        
    # Compile with ffmpeg
    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(fps),
        "-i", f"{temp_dir}/frame_%04d.png",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "18",
        output_path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    # Cleanup temp frames
    for f in os.listdir(temp_dir):
        os.remove(os.path.join(temp_dir, f))
    os.rmdir(temp_dir)
    
    print(f" -> Compiled Animated Stickman Video: {output_path}")
    return output_path

if __name__ == "__main__":
    card1 = build_card_perplexed_physicists()
    card2 = build_card_observer_telescope()
    card3 = build_card_spacetime_trampoline()
    anim_clip = compile_animated_stickman_clip()
    print("\n[SUCCESS] All Stickman Explainer Assets & Animations Created Successfully!")
