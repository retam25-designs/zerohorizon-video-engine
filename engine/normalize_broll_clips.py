"""
Normalizes all NASA, ESA, 3D space, and Stickman animation clips to:
1. 1920x1080 60 FPS (16:9 Widescreen)
2. 1080x1920 60 FPS (9:16 Vertical)
"""

import os
import subprocess

from pathlib import Path
ROOT_DIR = os.environ.get("ZEROHORIZON_ROOT", str(Path(__file__).resolve().parent))
os.makedirs(ROOT_DIR, exist_ok=True)

OUT_16 = "assets/broll_16x9"
OUT_9 = "assets/broll_9x16"
os.makedirs(OUT_16, exist_ok=True)
os.makedirs(OUT_9, exist_ok=True)

RAW_SOURCES = [
    ("esa_lensing", "assets/video_broll/esa_lensing_anim.mp4"),
    ("nasa_collision", "assets/video_broll/nasa_galaxy_collision.mp4.webm"),
    ("jwst_orbit", "assets/video_broll/jwst_orbit_anim.mp4.webm"),
    ("nasa_lensing_optics", "assets/video_broll/nasa_lensing_optics.mp4.mkv"),
    ("earth_laser", "assets/video_broll/broll_earth_orbit_laser.mp4"),
    ("spacecraft_warp", "assets/video_broll/broll_spacecraft_warp.mp4"),
    ("galaxy_spin", "assets/video_broll/broll_galaxy_spin.mp4"),
    ("spacetime_web", "assets/video_broll/broll_spacetime_web.mp4"),
    ("exoplanet_drift", "assets/video_broll/broll_exoplanet_drift.mp4"),
    ("stickman_perplexed", "assets/stickmen/stickman_perplexed_anim.mp4"),
]

for tag, src in RAW_SOURCES:
    if not os.path.exists(src):
        print(f"Skipping {src} (does not exist)")
        continue
        
    out16 = f"{OUT_16}/{tag}.mp4"
    out9 = f"{OUT_9}/{tag}.mp4"
    
    # 16:9 widescreen normalization (scale to fit 1920x1080, max 14s)
    if not os.path.exists(out16) or os.path.getsize(out16) < 10000:
        print(f"Normalizing 16:9 for {tag}...")
        subprocess.run([
            "ffmpeg", "-y", "-i", src, "-t", "14",
            "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,fps=60",
            "-c:v", "libx264", "-crf", "18", "-preset", "ultrafast", "-an",
            out16
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    # 9:16 vertical normalization (scale and crop to fill 1080x1920, max 14s)
    if not os.path.exists(out9) or os.path.getsize(out9) < 10000:
        print(f"Normalizing 9:16 for {tag}...")
        subprocess.run([
            "ffmpeg", "-y", "-i", src, "-t", "14",
            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=60",
            "-c:v", "libx264", "-crf", "18", "-preset", "ultrafast", "-an",
            out9
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    print(f" -> {tag}: Done!")

print("\n[SUCCESS] All video B-roll clips normalized for both 16:9 and 9:16!")
