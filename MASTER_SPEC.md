---
name: zerohorizon-master-video-engine
description: >-
  End-to-end autonomous YouTube video production engine for ZeroHorizon Brief (@ZeroHorizonBrief).
  Single-prompt pipeline that: (1) Scouts strictly 24-48h breaking viral topics across YouTube, TikTok,
  Instagram, X, Reddit, Google Trends, and global tech/finance/science/defense news with viewer psychology scoring;
  (2) Conducts deep forensic research with peer-reviewed and primary sources;
  (3) Generates dual-format scripts (16:9 documentary 5-8min + 9:16 shorts 42-46s) with warm, layman-friendly narration
  and mandatory semantic animation direction tags;
  (4) Produces copy-paste Antigravity TTS voiceover prompts for Fenrir (gemini-3.8-flash-tts, 24kHz);
  (5) Generates true frame-by-frame custom animations per video across 8 specialized sub-engines:
  true 3D wireframe perspective renders, stylized modern hoodie/hair stickman explainer animations (MinutePhysics/Vox style),
  Kurzgesagt-style flat-art layered parallax scenes with wave mechanics, After Effects-grade visual depth and particle systems,
  clean motion graphics HUDs, Gemini Omni Flash AI video generations, Nano Banana keyframe art, and forensic evidence cards —
  enforcing 100% semantic audio-visual binding so every animation directly explains the spoken concept in sync;
  (6) Enforces native 1080x1920 vertical 3-zone tactical HUD rendering for 9:16 Shorts (never cropping 16:9 graphics)
  and millisecond-exact faster-whisper word-level audio-visual synchronization;
  (7) Writes algorithm-friendly, psychologically appealing A/B titles, descriptions, tags, pinned comments,
  and 2 distinct A/B high-CTR thumbnails.
---

# ⚡ ZEROHORIZON MASTER VIDEO ENGINE v2.0
## Autonomous Documentary & Shorts Production Architecture

> **CHANNEL**: **ZeroHorizon Brief** (@ZeroHorizonBrief)  
> **ROLE**: Chief Intelligence Scout · Master Script Architect · Animation Director · 3D Motion-Flow Producer · Algorithm & Psychology Optimizer  
> **TAGLINE**: *Geopolitics, Defense, Space & Cutting-Edge Frontier Tech*  
>
> **EDITORIAL PILLARS (Total Editorial Freedom + Viral Crossover)**:
>
> | # | Pillar | CPM Range | Breakout Rate | Core Visual Grammar |
> |---|--------|-----------|---------------|---------------------|
> | 1 | Animated Mystery & Deep Space / Extreme Science | $8–$15 | 12.5%+ | Kurzgesagt flat-art parallax · Celestial orbits · 3D spacetime meshes |
> | 2 | Economic Shock, Megaprojects & Strategic Choke Points | $15–$25+ | 16.7% | 3D strait choke-point particle flow · Animated container ships · Financial HUDs |
> | 3 | AI, Robotics, Quantum & Future Tech Breakthroughs | $10–$18 | 10.0% | Stylized hoodie stickman explainers · Neural tree branching · Leaderboard tables |
> | 4 | Forensic Cold-Case & Unsolved Scientific/Tactical Mysteries | $12–$20 | 12.5% | Mac browser sweeps · Yellow highlighter sweeps · Telemetry dashboards |
> | 5 | Advanced Defense Tech, Stealth & Minute-by-Minute Docudramas | $10–$16 | 11.0% | 3D rotating spherical radar domes · Sonar pulses · Visual depth particle fields |
>
> **STRICT PROHIBITION**: Absolutely **ZERO** celebrity gossip, pop melodrama, influencer drama, tabloid fluff, or photorealistic AI anchor faces/avatars.

---

## TABLE OF CONTENTS

1. [The 7-Phase Master Pipeline Overview](#1-the-7-phase-master-pipeline-overview)
2. [PHASE 1: Viral Topic Intelligence Scout (Strict 24–48h Gate)](#2-phase-1-viral-topic-intelligence-scout)
3. [PHASE 2: Deep Forensic Research Engine](#3-phase-2-deep-forensic-research-engine)
4. [PHASE 3: Dual-Format Script Architect with Semantic Animation Direction](#4-phase-3-dual-format-script-architect)
5. [PHASE 4: Voiceover Prompt Generator (Antigravity TTS)](#5-phase-4-voiceover-prompt-generator)
6. [PHASE 5: The Animation & Visual Asset Factory (8 Specialized Sub-Engines)](#6-phase-5-the-animation--visual-asset-factory)
   - [5A: True 3D Wireframe & Perspective Projection Renderer](#5a-true-3d-wireframe--perspective-projection-renderer)
   - [5B: Modern Stylized Stickman Explainer System (Image 3 Style)](#5b-modern-stylized-stickman-explainer-system)
   - [5C: Kurzgesagt Flat-Art Layered Parallax Animator (Image 1 Style)](#5c-kurzgesagt-flat-art-layered-parallax-animator)
   - [5D: Visual Depth, Atmospheric Particles & Glow Engine (Image 2 Style)](#5d-visual-depth-atmospheric-particles--glow-engine)
   - [5E: Motion Graphics HUDs, Branching Trees & Leaderboards](#5e-motion-graphics-huds-branching-trees--leaderboards)
   - [5F: AI Video Generation Engine (Gemini Omni Flash)](#5f-ai-video-generation-engine-gemini-omni-flash)
   - [5G: AI Image Keyframe Asset Factory (Gemini Nano Banana 2.1)](#5g-ai-image-keyframe-asset-factory)
   - [5H: Forensic Evidence Card & Browser Mockup Suite](#5h-forensic-evidence-card--browser-mockup-suite)
   - [5X: The Zero-Randomness Semantic Audio-Visual Binding Protocol](#5x-the-zero-randomness-semantic-audio-visual-binding-protocol)
   - [5Y: Per-Scene Animation Selection Decision Tree](#5y-per-scene-animation-selection-decision-tree)
7. [PHASE 6: Broadcast Assembly, Native 9:16 & Millisecond Sync](#7-phase-6-broadcast-assembly-native-916--millisecond-sync)
8. [PHASE 7: Algorithm & Psychological Packaging + Dual A/B Thumbnails](#8-phase-7-algorithm--psychological-packaging--dual-ab-thumbnails)
9. [Production Standards, Typography & Color Tokens](#9-production-standards-typography--color-tokens)
10. [Operational Flow & Antigravity Automation Execution](#10-operational-flow--antigravity-automation-execution)
11. [Master Investigation Dossier Schema (YAML)](#11-master-investigation-dossier-schema-yaml)
12. [Engine Scripts & CLI Automation Reference](#12-engine-scripts--cli-automation-reference)

---

## 1. The 7-Phase Master Pipeline Overview

```mermaid
flowchart TD
    P1["PHASE 1: VIRAL TOPIC SCOUT (STRICT 24-48H GATE)\n🔍 YouTube · TikTok · Instagram · X · Reddit\nGoogle Trends · Global Finance/Tech/Science Wires"]
    P2["PHASE 2: DEEP FORENSIC RESEARCH\n📚 Peer-reviewed papers · arXiv · Nature · USNI\nReuters · Bloomberg · Hard empirical metrics"]
    P3["PHASE 3: DUAL-FORMAT SCRIPT ARCHITECT\n✍️ 16:9 Documentary (5-8min, 700-950w)\n9:16 Shorts (42-46s, 120-135w) + Inline Animation Tags"]
    P4["PHASE 4: VOICEOVER PROMPT GENERATOR\n🎙️ Copy-paste Antigravity TTS prompt\nFenrir 24kHz · Warm · Non-monotonous · Expressive"]
    P5["PHASE 5: THE ANIMATION & VISUAL ASSET FACTORY\n🎨 8 Sub-Engines: 3D Wireframes · Stylized Stickman · Kurzgesagt\nVisual Depth Particles · Motion HUDs · Omni Flash AI Video\n🔗 100% Semantic Binding (Zero Random B-Roll)"]
    P6["PHASE 6: BROADCAST ASSEMBLY & EXACT SYNC\n🎬 faster-whisper millisecond alignment\nNative 1080x1920 3-Zone Shorts + 1920x1080 Documentary"]
    P7["PHASE 7: PSYCHOLOGICAL YOUTUBE PACKAGING\n📦 A/B Titles · SEO Descriptions · 4-Tier Tags\n2 Distinct A/B High-CTR Thumbnails"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6 --> P7
```

### The Autonomous Single-Prompt Lifecycle:
1. **Trigger**: User inputs `"Let's make a video"` or specifies a breaking niche.
2. **Phase 1 Scout**: Identifies strictly ≤48h viral topics and presents Top 3 candidates with psychology scores.
3. **Phase 2 & 3 Research & Scripting**: Conducts deep forensics, builds the dual scripts, and tags every spoken clause with explicit animation directives.
4. **Phase 4 Voiceover**: Generates the exact copy-paste TTS prompts for `gemini-3.8-flash-tts` (`Fenrir`).
5. **Phase 5 Custom Animation**: Deploys the 8 specialized sub-engines to programmatically render 3D meshes, rigged stickmen, vector landscapes, particle fields, and AI video loops.
6. **Phase 6 Assembly**: Ingests audio, computes word timestamps with `faster-whisper`, renders kinetic ASS captions, applies FFmpeg camera motions, and compiles broadcast-ready MP4s.
7. **Phase 7 Launch Package**: Generates click-engineered A/B titles, metadata, tags, pinned comment, and 2 distinct A/B thumbnails.

---

## 2. PHASE 1: Viral Topic Intelligence Scout

### 🚨 2.0 THE STRICT 24–48 HOUR RECENCY MANDATE (HARD RULE)

> **ABSOLUTE 1-TO-2-DAY FRESHNESS RULE**:
> Every scouted topic MUST be a true breaking event, market shock, technological bombshell, or viral explosion from the **last 24 to 48 hours (1–2 days maximum)**.
>
> 1. **Audit Underlying Upload Timestamps (No Stale Waves Disguised by New Articles)**: Never mistake a fresh newspaper column or blog roundup for a 48-hour trend if the underlying YouTube videos, social clips, or papers it references are 2–4 weeks old. Always verify the exact publication timestamp (`publish_date` / hours ago) of the primary viral videos and primary news reports. If the core wave peaked more than 48 hours ago, **REJECT IT IMMEDIATELY**.
> 2. **Mandatory Wide-Spectrum Query Fan-Out**: In every scouting turn, execute parallel searches across ALL five high-velocity domains from the last 24–48 hours:
>    - **AI & Frontier Tech Bombshells**: OpenAI, Anthropic/Claude, DeepSeek, Google, Nvidia, zero-day exploits, IPO filings, autonomous agent leaks, and programmer/insider warnings.
>    - **Economic Shock & Market Wipeouts**: Tech stock crashes, AI bubble bursts, semiconductor/rare-earth/oil choke points, and billion-dollar capital shifts (Reuters, Financial Times, Bloomberg, CNN).
>    - **YouTube Fast-Rising Creators**: Videos published in the last 24–48 hours hitting >500K–1M+ views.
>    - **Defense, Geopolitics & Aerospace**: USNI News, The War Zone, UKMTO, Jane's, DARPA, SpaceX, naval/strait flashpoints, and stealth/submarine/hypersonic tests from the last 48 hours.
>    - **Breakthrough Science & Space**: JWST, CERN, quantum computing, and fusion breakthroughs published within the last 48 hours.

### 2.1 The 5-Filter Viewer Psychology & Freshness Test

1. **FILTER 0 — 24–48h Recency Audit (Hard Gate)**: Primary evidence published within ≤48 hours.
2. **FILTER 1 — The "Impossible / Broken Law" Factor**: Does it defy conventional intuition, break an established scientific law, or shock a massive market?
3. **FILTER 2 — Existential Scale & Stakes**: Are billions of dollars, global sea lanes, planetary physics, or superintelligence at stake?
4. **FILTER 3 — Forensic Evidence & Visual Feasibility**: Can we extract real figures, coordinates, and paper quotes, and animate the underlying mechanics with our 8 sub-engines?
5. **FILTER 4 — Search Velocity & Competitive Blue Ocean**: Is search query volume surging while large competitor channels have not yet released high-effort explainers?

---

## 3. PHASE 2: Deep Forensic Research Engine

### 3.1 The 6-Point Research Protocol

1. **Primary Documentation**: Retrieve at least 2 peer-reviewed papers (arXiv, Nature, Science, PNAS), official government releases (DARPA, USNI, UKMTO), or verified SEC filings.
2. **Verbatim Quotation**: Pull 2–3 exact quotes from lead authors or analysts for animated yellow-highlighter sweeps.
3. **Hard Empirical Telemetry**: Extract 4–8 specific numbers (masses, velocities, percentages, dollar values, temperatures, distances).
4. **Visual Reference Audit**: Collect diagrams, schematics, and satellite photos to serve as blueprints for custom 3D wireframe and stickman explainer reconstructions.
5. **Narrative Spine**: Map the 5-chapter arc from anomaly detection to paradigm shift.
6. **Zero-Hallucination Gate**: Never fabricate a DOI, author affiliation, or numerical metric. If a figure was unmeasured, state the unknown explicitly.

---

## 4. PHASE 3: Dual-Format Script Architect

### 4.1 FORMAT A: 16:9 Master Documentary (5–8 Minutes, 700–950 Words)

- **The Cold Open Hook (0:00 – 0:45)**: No channel intro. Instant cognitive disruption. Must feature continuous **3D Wireframe Perspective Animation** or a **Kurzgesagt-Style Parallax Scene**.
- **Chapter Arc**:
  - `01 // THE ANOMALOUS DETECTION` (The breaking contradiction)
  - `02 // PEER-REVIEWED EVIDENCE` (Browser sweep, lead author quote, data table)
  - `03 // THE PHYSICAL CONTRADICTION` (Stickman explainer breaking down the mechanism)
  - `04 // THE HIDDEN PHENOMENON` (3D perspective sim, particle field, Omni Flash AI loop)
  - `05 // REWRITING THE TIMELINE` (Synthesis, geopolitical/scientific impact, curiosity bridge)
- **Rhythm Rule**: Pacing stays steady at ~120 WPM. The visual cuts every 4.0–5.5 seconds. Every cut introduces a new visual archetype.

### 4.2 FORMAT B: 9:16 Viral Shorts Teaser (42–46 Seconds, 120–135 Words)

- **1.8-Second Anti-Swipe Hook (0:00 – 0:01.8)**: Deliver the primary paradox in the first 8–12 words. Paired with high-contrast motion graphics or stickman exertion.
- **Tension Escalation Chain**: Re-hook the viewer every 6–7 seconds with visual pattern interrupts.
- **Bridge CTA (0:38 – 0:42)**: Direct viewer to the full documentary linked in YouTube's Related Video slot.
- **Seamless Loop (0:42 – 0:45)**: Syntactically link the final syllable back into the opening word of the hook.

### 4.3 Mandatory Inline Animation Direction Tags

Every sentence in both scripts MUST be tagged with exact animation direction:

```markdown
"Scientists discovered that three commercial supertankers completely vanished from global satellite transponders."
[ANIMATION: 3D_WIREFRAME | Rotating 3D ocean mesh with latitude/longitude grid. Three glowing gold cargo vessel wireframes pulse along the Strait of Malacca. At 0:02, two vessels blink red and dissolve into expanding sonar shockwaves, leaving only one ping on the sweep dome. | vessels_x3, ocean_mesh, radar_sweep | orbit_pan | SYNC: "completely vanished"]
```

---

## 5. PHASE 4: Voiceover Prompt Generator

### 5.1 Fenrir Audio Specifications

- **Engine**: `gemini-3.8-flash-tts`
- **Voice Name**: `Fenrir` (24kHz broadcast depth)
- **Speech Style Directive**:
  ```python
  speech_metadata = types.SpeechMetadata(
      style="Narrate very calmly, warmly, and authoritatively, like an awe-inspired investigative documentary filmmaker explaining a profound real-world breakthrough to a close friend. Use unhurried pauses between big concepts. Never sound robotic, rushed, or monotone."
  )
  ```
- **Pacing**: ~120 WPM for Documentary; ~138 WPM for Shorts.
- **Punctuation Notation**:
  - Ellipses `...` = 0.3s breathing cushion.
  - Em-dash `—` = 0.6s dramatic cognitive pause.
  - Bold text = slight pitch inflection and 10% deceleration for emphasis.

---

## 6. PHASE 5: The Animation & Visual Asset Factory
### 8 Specialized Sub-Engines for 100% Customized, Topic-Specific Motion

> 🚨 **THE ZERO-RANDOMNESS MANDATE (HARD RULE)**:
> Random stock footage, irrelevant looping shapes, or generic animations are STRICTLY FORBIDDEN. Every single animated scene must be programmatically tailored to illustrate the EXACT topic, entity, machine, or mechanism spoken in that exact second.

```mermaid
flowchart TD
    subgraph ENGINE["⚡ PHASE 5 ANIMATION FACTORY"]
        A["5A: 3D WIREFRAME RENDERER\nTerrain · Radar Domes · Choke Points"]
        B["5B: STYLIZED STICKMAN RIG\nHoodie & Anime Hair · 10 Poses · Props"]
        C["5C: KURZGESAGT PARALLAX\nVector Silhouettes · Sine Waves · Suns"]
        D["5D: VISUAL DEPTH & PARTICLES\nMulti-Plane DoF · Embers · Callout HUDs"]
        E["5E: MOTION GRAPHICS HUDs\nBranching Trees · Leaderboards · Wipes"]
        F["5F: GEMINI OMNI FLASH\nCinematic AI Video Loops · First-Frame-to-Video"]
        G["5G: NANO BANANA 2.1\nHigh-Res Keyframes · Character References"]
        H["5H: EVIDENCE CARD FACTORY\nMac Browsers · Yellow Highlighter · Tables"]
    end
    SCRIPT["Spoken Voiceover Script"] --> BINDING["5X: Semantic Binding Matrix\n(Exact Word Timestamp Lock)"]
    BINDING --> ENGINE
```

---

### 5A: True 3D Wireframe & Perspective Projection Renderer

Used for: Radar domes, submarine hulls, choke-point maritime straits, orbital satellite sweeps, and topographic terrain anomalies.

#### 1. Mathematical 3D-to-2D Perspective Projection
Every 3D vertex $(X, Y, Z)$ in world space is rotated by camera yaw $(\theta)$ and pitch $(\phi)$ and projected onto the 2D viewport $(x_{screen}, y_{screen})$ using pinhole perspective:

$$\begin{aligned}
X_{rot} &= X \cos\theta - Z \sin\theta \\
Z_{temp} &= X \sin\theta + Z \cos\theta \\
Y_{rot} &= Y \cos\phi - Z_{temp} \sin\phi \\
Z_{rot} &= Y \sin\phi + Z_{temp} \cos\phi + D_{camera} \\
x_{screen} &= x_{center} + \frac{X_{rot} \cdot f}{Z_{rot}}, \quad y_{screen} = y_{center} - \frac{Y_{rot} \cdot f}{Z_{rot}}
\end{aligned}$$

Where $f = \frac{W}{2 \tan(\text{FOV}/2)}$ is focal length, and $D_{camera}$ is viewing distance.

#### 2. Procedural Python Implementation (`engine/render_3d_wireframe.py`)
```python
import numpy as np
from PIL import Image, ImageDraw

def project_3d_point(x, y, z, yaw, pitch, fov=600, dist=1000, cx=960, cy=540):
    # Yaw rotation around Y axis
    x1 = x * np.cos(yaw) - z * np.sin(yaw)
    z1 = x * np.sin(yaw) + z * np.cos(yaw)
    # Pitch rotation around X axis
    y2 = y * np.cos(pitch) - z1 * np.sin(pitch)
    z2 = y * np.sin(pitch) + z1 * np.cos(pitch) + dist
    if z2 <= 10: z2 = 10
    px = cx + (x1 * fov) / z2
    py = cy - (y2 * fov) / z2
    return px, py, z2

def render_spherical_radar_dome(t, total_frames=120, w=1920, h=1080):
    """Renders 3D rotating tactical radar dome with glowing sweep beam."""
    img = Image.new("RGBA", (w, h), (3, 7, 18, 255))
    draw = ImageDraw.Draw(img)
    yaw = (t / total_frames) * 2 * np.pi
    pitch = np.radians(25)
    r = 320
    
    # Render Latitude & Longitude wireframe rings
    for lat in range(-60, 80, 20):
        lat_r = np.radians(lat)
        z_plane = r * np.sin(lat_r)
        rad_plane = r * np.cos(lat_r)
        pts = []
        for lon in range(0, 360, 10):
            lon_r = np.radians(lon)
            x = rad_plane * np.cos(lon_r)
            y = rad_plane * np.sin(lon_r)
            px, py, _ = project_3d_point(x, y, z_plane, yaw, pitch, cx=w//2, cy=h//2)
            pts.append((px, py))
        draw.line(pts + [pts[0]], fill=(56, 189, 248, 90), width=1)

    # Animated radar sweep beam
    sweep_angle = (t / total_frames) * 4 * np.pi
    sw_x = r * np.cos(sweep_angle)
    sw_y = r * np.sin(sweep_angle)
    p_center = (w//2, h//2 + 50)
    p_edge, _, _ = project_3d_point(sw_x, sw_y, 0, yaw, pitch, cx=w//2, cy=h//2)
    draw.line([p_center, p_edge], fill=(250, 204, 21, 230), width=3)
    return img
```

---

### 5B: Modern Stylized Stickman Explainer System
*(Inspired by Image 3: MinutePhysics / Casually Explained / Vox Style)*

Used for: Conceptual mechanisms, paradoxes, thought experiments, economic theories, human decision dilemmas, and scientific analogies.

#### 1. Character Rig Model Sheet (The "Investigator Stickman")
- **Head**: Clean high-contrast circle with anime/manga stylized hair (brown `#3F2314`, organic layered tufts).
- **Face**: Expressive vertical capsule eyes (`#000000`), subtle eyebrows for emotion, smiling/perplexed mouth.
- **Torso**: Modern casual hoodie (cobalt blue `#2563EB` or slate `#334155`) with white drawstring cords.
- **Limbs**: Clean black architectural stick limbs (stroke width = 7px), rounded joint elbows and knees.
- **Lower Body**: Dark denim slim trousers (`#1E293B`) and two-tone sneakers (blue body `#2563EB` with white rubber toe caps and soles).

```
          [Anime Hair: #3F2314]
             (\__/ \_/)
            (  •   •  )   <-- Clean Capsule Eyes
             \   ‿   /    <-- Dynamic Expression
            ┌─────────┐
            │ [Hoodie]│===O  <-- Barbell / Pencil / Tablet
            │  /\ /\  │
            └─────────┘
             /       \    <-- Slim Denim Pants
           [==]     [==]  <-- Blue & White Sneakers
```

#### 2. The 10 Topic-Explaining Action Poses
1. **The Thinker / Eureka (Image 3 Right)**: Sitting in an ergonomic mesh office chair at a polished wooden desk, writing notes in a spiral pad with pencil, glowing yellow idea lightbulb (`#FACC15`) with radiating spark lines floating above head.
2. **The Heavy Lifter (Image 3 Left)**: Athletic stance, lifting a massive iron dumbbell overhead with sweat beads and velocity lines — used for explaining economic strain, high mass limits, or extreme energy consumption.
3. **The Blackboard Physicist**: Standing at a matte green chalkboard with white chalk in hand, sketching complex vectors, formulas, and optics curves while pointing with a wooden pointer stick.
4. **The Telescope Observer**: Peering through a large equatorial brass telescope pointing towards the top-right corner, discovering an anomaly.
5. **The Trampoline Jumper**: Jumping onto a flexible rubber grid sheet to demonstrate spacetime curvature and gravitational mass wells.
6. **The Scale Comparer**: Standing next to an object (atom, human, Earth, supermassive black hole) that scales up exponentially to trigger awe.
7. **The Algorithmic Tug-of-War**: Two stickmen pulling opposite ends of a glowing cybernetic fiber-optic rope to illustrate conflicting geopolitical or market forces.
8. **The Laptop Forensic Hacker**: Hunched intensely over a glowing laptop terminal with green terminal readouts reflecting off the hoodie.
9. **The Choke-Point Traffic Controller**: Holding illuminated runway light wands directing cargo ships through a narrow canal.
10. **The Perplexed Detective**: Scratching head with floating animated red question marks (`?`) tumbling around while inspecting an impossible clue.

#### 3. Procedural Stickman Rigging Script (`engine/stickman_animator.py`)
```python
from PIL import Image, ImageDraw

def draw_investigator_stickman(draw, x, y, pose="thinking", frame=0):
    # Palette
    HAIR = (63, 35, 20)
    SKIN = (255, 255, 255)
    HOODIE = (37, 99, 235)
    PANTS = (30, 41, 59)
    SHOES = (248, 250, 252)
    BLACK = (11, 15, 25)
    
    # Head & Anime Hair
    head_r = 38
    draw.ellipse([x-head_r, y-head_r, x+head_r, y+head_r], fill=SKIN, outline=BLACK, width=4)
    # Hair tufts
    draw.polygon([(x-40, y-10), (x-48, y-45), (x-15, y-55), (x+10, y-58), 
                  (x+42, y-48), (x+38, y-10), (x+25, y-35), (x-5, y-38), (x-25, y-30)], fill=HAIR)
    
    # Eyes & Expression
    draw.ellipse([x-14, y-8, x-6, y+8], fill=BLACK)
    draw.ellipse([x+6, y-8, x+14, y+8], fill=BLACK)
    if pose == "thinking":
        draw.arc([x-10, y+8, x+10, y+22], start=0, end=180, fill=BLACK, width=3)
        # Animated glowing lightbulb above head
        bulb_y = y - 90 + int(4 * np.sin(frame * 0.2))
        draw.ellipse([x-18, bulb_y-25, x+18, bulb_y+10], fill=(250, 204, 21), outline=(217, 119, 6), width=3)
    elif pose == "lifting":
        # Strain mouth
        draw.line([x-12, y+15, x+12, y+15], fill=BLACK, width=4)
        
    # Hoodie Body
    draw.rounded_rectangle([x-30, y+38, x+30, y+110], radius=12, fill=HOODIE, outline=BLACK, width=4)
    # Drawstrings
    draw.line([x-8, y+50, x-8, y+80], fill=SHOES, width=3)
    draw.line([x+8, y+50, x+8, y+80], fill=SHOES, width=3)
    
    # Pants & Legs
    draw.line([x-16, y+110, x-24, y+185], fill=PANTS, width=16)
    draw.line([x+16, y+110, x+24, y+185], fill=PANTS, width=16)
    
    # Sneakers
    draw.rounded_rectangle([x-36, y+182, x-12, y+198], radius=6, fill=HOODIE)
    draw.rounded_rectangle([x-36, y+194, x-12, y+200], radius=2, fill=SHOES)
    draw.rounded_rectangle([x+12, y+182, x+36, y+198], radius=6, fill=HOODIE)
    draw.rounded_rectangle([x+12, y+194, x+36, y+200], radius=2, fill=SHOES)
```

---

### 5C: Kurzgesagt Flat-Art Layered Parallax Animator
*(Inspired by Image 1: Rich Vector Parallax & Flowing Wave Dynamics)*

Used for: Geopolitical straits, deep space cosmic dawns, global supply chain corridors, energy grid collapses, and historical timeline transitions.

#### 1. Visual Composition Rules (Image 1 Anatomy)
- **Vignette Architecture**: Deep circular arch or cliff silhouette framing the edges in pitch burgundy/obsidian (`#1A050B` to `#0A0A10`).
- **Radiant Celestial Core**: Giant geometric sun/singularity filling 40% of the horizontal center frame with warm gradient transitions (crimson `#DC2626` $\rightarrow$ amber `#F59E0B` $\rightarrow$ golden sun `#FDE047`).
- **Procedural Multi-Tiered Sine Waves**: 3 to 5 overlapping horizontal fluid strata moving at differential wave speeds:
  $$y_i(x, t) = Y_{\text{base}, i} + A_i \sin(k_i x - \omega_i t + \phi_i)$$
- **Architectural & Hardware Silhouettes**: High-contrast black vector cutouts (pagodas, radar arrays, oil tankers, semiconductor fabs, satellite dishes) anchored along the horizon.
- **Ambient Floating Geometric Embers**: Golden diamond and circular embers drifting upward across the wave strata.

#### 2. Procedural Parallax Wave Script (`engine/render_kurzgesagt_waves.py`)
```python
import numpy as np
from PIL import Image, ImageDraw

def render_kurzgesagt_frame(t, total_frames=120, w=1920, h=1080):
    img = Image.new("RGBA", (w, h), (26, 5, 11, 255))
    draw = ImageDraw.Draw(img)
    
    # 1. Giant Radiant Sun
    sun_x, sun_y, sun_r = w // 2, int(h * 0.48), 340
    for r_i in range(sun_r, 0, -4):
        alpha = int(255 * (r_i / sun_r))
        color = (245, 158, 11, alpha) if r_i > 150 else (253, 224, 71, 255)
        draw.ellipse([sun_x - r_i, sun_y - r_i, sun_x + r_i, sun_y + r_i], fill=color)
        
    # 2. Multi-tier Layered Waves (Red -> Orange -> Gold)
    wave_layers = [
        {"y": 660, "color": (153, 27, 27), "amp": 26, "freq": 0.004, "speed": 0.05},
        {"y": 710, "color": (217, 119, 6), "amp": 22, "freq": 0.005, "speed": -0.04},
        {"y": 760, "color": (245, 158, 11), "amp": 18, "freq": 0.006, "speed": 0.06},
        {"y": 820, "color": (185, 28, 28), "amp": 24, "freq": 0.003, "speed": -0.03},
    ]
    
    for layer in wave_layers:
        pts = [(0, h)]
        for x in range(0, w + 10, 10):
            y = layer["y"] + layer["amp"] * np.sin(layer["freq"] * x + layer["speed"] * t)
            pts.append((x, int(y)))
        pts.append((w, h))
        draw.polygon(pts, fill=layer["color"])
        
    # 3. Silhouette Architecture (Pagoda / Watchtower / Radar Array)
    tower_x = int(w * 0.72)
    tower_y = 420
    draw.rectangle([tower_x, tower_y + 100, tower_x + 160, tower_y + 360], fill=(10, 3, 5))
    # Eaves
    draw.polygon([(tower_x - 30, tower_y + 100), (tower_x + 80, tower_y + 50), 
                  (tower_x + 190, tower_y + 100)], fill=(10, 3, 5))
    
    # 4. Floating Geometric Embers
    np.random.seed(42)
    for i in range(25):
        ex = (np.random.randint(0, w) + int(t * 1.5)) % w
        ey = (np.random.randint(500, h - 100) - int(t * 0.8)) % (h - 500) + 500
        draw.regular_polygon((ex, ey, 6), 4, fill=(254, 240, 138, 200))
        
    return img
```

---

### 5D: Visual Depth, Atmospheric Particles & Glow Engine
*(Inspired by Image 2: Multi-Plane Depth of Field & Tactical Callout HUDs)*

Used for: Microscopic bio-tech, deep forest military operations, subsea fiber-optic cables, dark matter filaments, and classified laboratory inspections.

#### 1. The 3-Plane Depth of Field (DoF) Architecture
- **Plane 0: Deep Background (Defocus Blur $\sigma = 16$)**: Moody midnight blue/charcoal forestry or cosmic dust with a heavy Gaussian blur filter (`ImageFilter.GaussianBlur(16)`).
- **Plane 1: Midground Hero Subject (Tack-Sharp $\sigma = 0$)**: The central character or machinery (e.g. hooded figure holding an undulating golden fireball).
- **Plane 2: Foreground Bokeh & Particle Field (Defocus Blur $\sigma = 6$)**: Large, semi-transparent bokeh orbs drifting close to the camera lens, creating genuine cinematic depth.

#### 2. Atmospheric Particle Systems & Glow Blending
- Particles have individual $(x, y, z, \text{life}, \text{radius}, \text{color})$.
- Fire/plasma motes use additive color blending:
  $$\text{Pixel}_{\text{out}} = \min(255, \text{Pixel}_{\text{bg}} + \text{Pixel}_{\text{glow}})$$

#### 3. Tactical HUD Callout Leader Lines (Image 2 Anatomy)
- **Anchor Node**: Concentric glowing rings (`target dot`) pinned directly onto the focal feature.
- **Leader Line**: Slanted $45^\circ$ vector line drawn to an open quadrant.
- **Data Pill Badge**: Sleek semi-transparent rectangle (`#0F172A` with 1px border `#38BDF8`) containing uppercase tracked typography (`"VISUAL DEPTH"`, `"PARTICLES"`, `"MASS DEFICIT: 4.2x"`).

```
   [Anchor Node] ◉───────┐
                          │
                          └─────── [ DATA PILL: "VISUAL DEPTH" ]
```

---

### 5E: Motion Graphics HUDs, Branching Trees & Leaderboards
*(Apple Keynote + Linear SaaS Aesthetic)*

Used for: AI model benchmarks, financial crashes, organizational breakdowns, multi-stage project engines, and geopolitical balance-of-power comparisons.

1. **Benchmark Leaderboards**: Dark slate stage cards with animated blue boundary outlines highlighting the outlier metric, with animated numerical counters.
2. **Hierarchical Branching Trees**: Root node card branching via cubic Bezier spline curves into 3 domain sub-cards. Active path glows cyan; unselected paths dim to 40% opacity.
3. **Animated Bar Charts with Over-Limit Shatter**: Competitor bars reach 100%; the subject bar animates at high speed, shatters the red limit line, and expands to 400% with impact foley.
4. **Kinetic Highlighter Wipes**: Real-time left-to-right yellow/cyan sweep (`scaleX(0) -> scaleX(1)`) precisely timed to the narration's spoken duration.

---

### 5F: AI Video Generation Engine (Gemini Omni Flash)

Used for: Photorealistic physics simulations, complex planetary interactions, underwater submarine maneuvers, and cinematic historical reconstructions where procedural code is insufficient.

- **Model**: `gemini-omni-1.1-flash` via Google GenAI SDK (`client.interactions.create`).
- **Core CLI Script**: `~/.gemini/config/plugins/gemini-api\skills\gemini-omni-flash-api\scripts\video\generate_video.py`
- **Output Resolutions**: Native `1080p` (`1920x1080` for Documentary; `1080x1920` for Shorts).
- **Prompt Grammar Rules for Omni Flash**:
  1. **Enforce Single Continuous Shot**: Always include `"In a single unbroken continuous shot. No scene cuts. No camera jumps."`
  2. **Camera Motion Tags**: Explicitly specify `[Slow continuous dolly push-in]`, `[Slow orbital tracking shot]`, or `[Fixed tripod view with high-speed subject motion]`.
  3. **Zero Anchor Prompt**: Explicitly instruct `"No human faces, no talking heads, no news anchors, cinematic documentary B-roll aesthetic."`
  4. **Audio Independence**: Always pass `--strip-audio` so that Omni Flash does not generate competing audio; our pipeline overlays Fenrir TTS and the -24dB ambient pink drone.

---

### 5G: AI Image Keyframe Asset Factory (Gemini Nano Banana 2.1)

Used for: High-resolution keyframe paintings, character reference sheets for video extension, and forensic document backgrounds.

- **Model**: `gemini-nano-banana-2.1` (high-efficiency image generation and multi-image reference fusion).
- **Aspect Ratios**: Pass `aspect_ratio="16:9"` or `aspect_ratio="9:16"` natively to avoid letterboxing.
- **Consistency Workflow**: Generate a master character or scene keyframe, then pass it as `<IMAGE_REF_0>` into Omni Flash for seamless video generation.

---

### 5H: Forensic Evidence Card & Browser Mockup Suite

- **Mac Browser Window**: Authentic macOS window frame with red/yellow/green control buttons, real article URL in address bar, verified publication date, and real headline.
- **Animated Yellow Highlighter Sweep**: Translucent fluorescent highlight (`rgba(254, 240, 138, 0.7)`) sweeping across the exact quoted words in sync with the voiceover.
- **Scientist Profile Card**: Lead author photo, institutional badge, paper citation, and key finding bullet points.

---

### 5X: The Zero-Randomness Semantic Audio-Visual Binding Protocol

Every second of video must have a 1:1 conceptual match between what the ears hear and what the eyes see:

| Spoken Narration Concept | Forbidden Random Choice ❌ | Mandatory Semantic Animation Choice ✅ |
|--------------------------|---------------------------|----------------------------------------|
| *"A theoretical contradiction breaking the laws of physics"* | Generic stock space footage | **5B Stickman**: Physicist scratching head at chalkboard as formula shatters into red question marks |
| *"Three ships vanished from satellite tracking"* | Random ocean waves | **5A 3D Wireframe**: Rotating radar dome where 3 vessel pings blink and dissolve into sonar rings |
| *"The narrow strait handles 20% of global oil shipments"* | Static photo of oil tanker | **5C Kurzgesagt**: Layered wave choke-point with animated cargo ships squeezing through red warning boundaries |
| *"Deep atmospheric mystery in classified test facilities"* | Generic office meeting clip | **5D Visual Depth**: Forest mist DoF scene with particle embers and HUD callout leader lines |
| *"The algorithm outperformed competitors by 400%"* | Stock code scrolling on screen | **5E Motion Graphics**: Leaderboard bar chart blowing through the 100% boundary line |
| *"Supermassive black hole ripping an accretion disk"* | Flat static 2D drawing | **5F Omni Flash AI Video**: 4K relativistic plasma jet simulation in continuous orbital push-in |

---

### 5Y: Per-Scene Animation Selection Decision Tree

```
Does the scene explain an abstract paradox, dilemma, or math/physics theory?
  ├── YES ──► Use 5B (Stylized Stickman Explainer) or 5E (Motion Graphics Tree)
  └── NO
       ├── Does it involve defense, radar, naval straits, terrain, or orbital physics?
       │     ├── YES ──► Use 5A (True 3D Wireframe Perspective)
       │     └── NO
       │          ├── Does it involve global choke points, grand landscapes, or cosmic dawns?
       │          │     ├── YES ──► Use 5C (Kurzgesagt Flat-Art Parallax)
       │          │     └── NO
       │          │          ├── Does it involve peer-reviewed papers, quotes, or metrics?
       │          │          │     ├── YES ──► Use 5H (Forensic Browser + Highlighter Card)
       │          │          │     └── NO
       │          │               ├── Does it require ultra-complex cinematic physics or live simulations?
       │          │               │     ├── YES ──► Use 5F (Gemini Omni Flash AI Video)
       │          │               │     └── NO  ──► Use 5D (Visual Depth & Particle System)
```

---

## 7. PHASE 6: Broadcast Assembly, Native 9:16 & Millisecond Sync

### 🚨 7.1 NATIVE 9:16 SHORTS ARCHITECTURE — ZERO CROPPED 16:9 GRAPHICS (HARD RULE)

> **NEVER CENTER-CROP A 16:9 VIDEO OR CARD INTO A 9:16 FRAME.**
> Center-cropping cuts off 60% of horizontal content, clippings graphs and text.

#### The 3-Zone Vertical Tactical HUD for 9:16 Shorts:
All 9:16 Shorts are built on a native `1080×1920` canvas structured into 4 dedicated zones:

```
┌──────────────────────────────────────────────┐ y = 0
│ TOP ZONE (y = 80 .. 620):                    │
│ Live 3D Wireframe / Kurzgesagt Parallax Loop │
│ (Rotating radar dome, 3D terrain mesh)       │
├──────────────────────────────────────────────┤ y = 650
│ CENTER VIEWPORT (y = 650 .. 1202):           │
│ Full-Width Uncropped 16:9 Media / Stickman   │
│ Scaled to 980x552 with Glowing HUD Brackets  │
├──────────────────────────────────────────────┤ y = 1202
│ LOWER TELEMETRY ZONE (y = 1255 .. 1510):     │
│ Live Audio Waveform Bars + Metric Callouts   │
├──────────────────────────────────────────────┤ y = 1580
│ BOTTOM CAPTION SAFE ZONE (y = 1580 .. 1920): │
│ PITCH-BLACK background exclusively reserved  │
│ for 40pt kinetic active-word subtitles       │
└──────────────────────────────────────────────┘ y = 1920
```

### 7.2 Millisecond Word Alignment (`faster-whisper`)
Run `faster-whisper` (`large-v3`, `float16`) on the synthesized Fenrir audio:
- Generates exact `t_start` and `t_end` timestamps for every word.
- Emits ASS subtitles with glowing cyan active word: `&H0038BDF8`.
- Renders every video segment to the exact millisecond duration of the corresponding spoken sentence.

### 7.3 Sonic Architecture & Final FFmpeg Mix
- **Voice Track**: Fenrir TTS normalized to -14 LUFS.
- **Sub-Bass Pink Drone**: 85–90Hz low-passed pink noise ducked to -24dB under speech.
- **Impact Foley**: Sub-bass impact booms on chapter title drops; high-frequency paper rustle and marker swooshes on highlighter sweeps.
- **Master Delivery**: `yuv420p`, 60 FPS, 1080x1920 (Shorts) and 1920x1080 (Documentary).

---

## 8. PHASE 7: Algorithm & Psychological Packaging + Dual A/B Thumbnails

### 🚨 8.1 DUAL A/B THUMBNAIL MANDATE (HARD RULE)

Every production must generate **2 distinct, A/B-testable 16:9 thumbnails** (`1280x720`):

1. **Option A (The "Curiosity Gap / Anomaly" Hook)**: High-contrast split frame showing an impossible radar/sensor anomaly on one side and a dramatic real-world impact on the other, anchored by a bold 3-word yellow/white query (e.g. `"3 GHOST SHIPS?"`).
2. **Option B (The "Escalation / Scale Cutaway" Hook)**: Multi-layer cutaway revealing the surface crisis on top and the hidden superpower machinery below, anchored by a 3-word title + red telemetry badge (e.g. `"THE HORMUZ TRAP"` + `"$76B FLEET"`).
3. **Hard Thumbnail Rules**: Strictly $\le 3$ visual elements, $\le 4$ words of massive mobile-legible text ($80\text{pt}+$), high contrast against dark obsidian (`#030712`), and **ZERO human faces**.

### 8.2 Algorithm Metadata
- **Titles**: 3 psychological documentary options (60–72 chars) + 2 punchy shorts options.
- **Description**: High-hook opening lines, frame-locked chapter timestamps, primary source citations with clickable URLs, key data metrics, and 30 tags across 4 tiers.
- **Pinned Comment**: Provocative debate question to spark high comment velocity within the first 60 minutes.

---

## 9. Production Standards, Typography & Color Tokens

```json
{
  "colors": {
    "background_obsidian": "#030712",
    "canvas_stage_white": "#FFFFFF",
    "cyan_active_hud": "#38BDF8",
    "gold_telemetry": "#FACC15",
    "red_warning_limit": "#EF4444",
    "highlighter_sweep": "rgba(254, 240, 138, 0.70)",
    "stickman_hoodie": "#2563EB",
    "stickman_hair": "#3F2314",
    "subtitle_white": "#F1F5F9"
  },
  "fonts": {
    "subtitles": "Segoe UI / Arial Bold (38-40pt)",
    "hud_telemetry": "JetBrains Mono / Arial Bold (22-26pt)",
    "thumbnail_hero": "Impact / Arial Black (84-110pt)"
  }
}
```

---

## 10. Operational Flow & Antigravity Automation Execution

```
USER PROMPT ──► "Let's make a video" / "Scout me a viral topic"
                         │
                         ▼
STAGE 1: SCOUT ──► 24-48h Recency Audit ──► Top 3 Topic Dossiers
                         │
                         ▼ (User picks topic)
STAGE 2: RESEARCH & SCRIPTING ──► Deep Forensics + Dual Scripts + Animation Blueprint
                         │
                         ▼
STAGE 3: TTS & ASSET GENERATION ──► Antigravity synthesizes Fenrir audio
                         │          Python/PIL/Omni Flash renders 8 animation sub-engines
                         │
                         ▼
STAGE 4: COMPILATION & PACKAGING ──► FFmpeg 60FPS assembly + kinetic subtitles
                                    Dual A/B Thumbnails + YOUTUBE_METADATA.md
```

---

## 11. Master Investigation Dossier Schema (YAML)

```yaml
---
INVESTIGATION_DOSSIER:
  TOPIC_TITLE: "The Official Investigative Topic Title"
  PRIMARY_NICHE: "Astrophysics | Defense Tech | Geopolitics | AI/Robotics | Frontier Science"
  RECENCY_PROOF:
    PRIMARY_SOURCE_URL: "https://exact-real-url-to-the-paper-or-article"
    PUBLICATION_TIMESTAMP: "2026-11-01T08:00:00Z"
    HOURS_AGO: 16
  LEAD_AUTHOR_AND_INSTITUTION: "Dr. Name (Institution)"
  VERBATIM_KEY_QUOTE: "Exact quote for yellow-highlighter sweep"
  VERIFIED_DATA_METRICS:
    - "Metric 1 with exact numbers and units"
    - "Metric 2 with exact numbers and units"
    - "Metric 3 with exact numbers and units"
    - "Metric 4 with exact numbers and units"

DOCUMENTARY_16X9:
  METADATA:
    TITLE: "Algorithm-Optimized Documentary Title (60-72 chars)"
    ESTIMATED_DURATION: "5m 30s"
    TOTAL_WORD_COUNT: 760
    PACING_WPM: 120
  CHAPTERS:
    - CHAPTER_01:
        NAME: "01 // THE ANOMALOUS DETECTION"
        VOICEOVER: "Full voiceover text with ellipses... and em-dashes—"
        SHOT_LIST:
          - SHOT_01:
              TYPE: "3D_WIREFRAME"
              ENGINE_SUB: "5A"
              SCENE_DESC: "Rotating 3D topographic ocean grid with scanning satellite beam"
              DURATION: "5.2s"
              SYNC_WORDS: "anomalous radar detection"
          - SHOT_02:
              TYPE: "STICKMAN_EXPLAINER"
              ENGINE_SUB: "5B"
              POSE: "the_thinker"
              SCENE_DESC: "Investigator stickman in blue hoodie at wooden desk with lightbulb pop"
              DURATION: "4.8s"
              SYNC_WORDS: "scientists could not explain"

SHORTS_9X16:
  METADATA:
    TITLE: "Short Punchy Title #Shorts"
    DURATION: "44s"
    WORD_COUNT: 128
    PACING_WPM: 138
  SHOT_LIST:
    - SHOT_S1:
        TYPE: "KURZGESAGT_PARALLAX"
        ENGINE_SUB: "5C"
        SCENE_DESC: "Layered amber wave fluid choke point with pagoda silhouette"
        DURATION: "3.5s"

VOICEOVER_PROMPTS:
  DOCUMENTARY_16X9:
    VOICE: "Fenrir"
    ENGINE: "gemini-3.8-flash-tts"
    SAMPLE_RATE: 24000
    SCRIPT: "..."
  SHORTS_9X16:
    VOICE: "Fenrir"
    ENGINE: "gemini-3.8-flash-tts"
    SAMPLE_RATE: 24000
    SCRIPT: "..."
```

---

## 12. Engine Scripts & CLI Automation Reference

| Automation Script | Location | Primary Function |
|-------------------|----------|------------------|
| `produce_daily_short.py` | `engine/` | Master daily 9:16 Shorts pipeline with Fenrir TTS + Whisper + FFmpeg assembly |
| `produce_dynamic_masterpiece.py` | `engine/` | Multi-cut 16:9 Documentary + 9:16 Shorts master assembly |
| `stickman_animator.py` | `engine/` | Renders 10 stylized hoodie stickman poses & frame-by-frame PNG sequences |
| `doodle_builder.py` | `engine/` | Chalkboard & blueprint procedural sketches with chalk-jitter |
| `build_ep2_motion_slides.py` | `engine/` | Infographics, leaderboard comparison columns & telemetry charts |
| `generate_ambient_music.py` | `engine/` | Programmatic D-minor analog synth pads + 85Hz sub-bass pink drone |
| `generate_video.py` | Gemini Omni Flash Skill | Calls `gemini-omni-1.1-flash` for high-end cinematic AI video loops |
| `generate_sleek_subtitles.py` | `engine/` | Word-level ASS subtitle generation with active cyan highlighting |
