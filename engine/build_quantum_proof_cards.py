import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

os.makedirs('assets/proof_cards', exist_ok=True)
W, H = 1920, 1080

def get_fonts():
    try:
        f_title = ImageFont.truetype('arialbd.ttf', 36)
        f_h2 = ImageFont.truetype('arialbd.ttf', 26)
        f_sub = ImageFont.truetype('arialbd.ttf', 20)
        f_body = ImageFont.truetype('arial.ttf', 22)
        f_mono = ImageFont.truetype('consola.ttf', 24)
        f_big = ImageFont.truetype('arialbd.ttf', 44)
    except:
        f = ImageFont.load_default()
        f_title = f_h2 = f_sub = f_body = f_mono = f_big = f
    return {'title': f_title, 'h2': f_h2, 'sub': f_sub, 'body': f_body, 'mono': f_mono, 'big': f_big}

fonts = get_fonts()

# ==============================================================================
# PROOF 1: Official Science Journal / Google Quantum AI Evidence Window
# ==============================================================================
c1 = Image.new('RGB', (W, H), (8, 12, 20))
d1 = ImageDraw.Draw(c1)

# Subtle grid
for x in range(40, W-40, 48):
    for y in range(40, H-40, 48):
        d1.point((x, y), fill=(20, 28, 44))

# Top Broadcast Bar
d1.rectangle([(0, 40), (W, 44)], fill=(56, 189, 248))
d1.text((70, 56), 'ZERO HORIZON BRIEF', font=fonts['h2'], fill=(255, 255, 255))
d1.text((W - 740, 56), 'FORENSIC EVIDENCE // SCIENCE PEER REVIEW', font=fonts['h2'], fill=(56, 189, 248))

# Browser window container
bx, by, bw, bh = 120, 125, 1680, 880
d1.rounded_rectangle([(bx, by), (bx+bw, by+bh)], radius=18, fill=(15, 20, 32), outline=(56, 189, 248), width=2)

# Mac window title bar
d1.rounded_rectangle([(bx, by), (bx+bw, by+54)], radius=18, fill=(24, 32, 50))
d1.rectangle([(bx, by+36), (bx+bw, by+54)], fill=(24, 32, 50))
d1.ellipse([(bx+20, by+18), (bx+36, by+34)], fill=(239, 68, 68))
d1.ellipse([(bx+46, by+18), (bx+62, by+34)], fill=(245, 158, 11))
d1.ellipse([(bx+72, by+18), (bx+88, by+34)], fill=(16, 185, 129))

# URL Bar
d1.rounded_rectangle([(bx+130, by+12), (bx+bw-130, by+42)], radius=8, fill=(11, 15, 25))
d1.text((bx+150, by+16), 'https://www.science.org/doi/10.1126/science.contextuality.magic-square', font=fonts['sub'], fill=(148, 163, 184))

# Journal Badge
d1.rounded_rectangle([(bx+60, by+90), (bx+330, by+136)], radius=8, fill=(225, 29, 72))
d1.text((bx+80, by+102), 'SCIENCE  |  RESEARCH ARTICLE', font=fonts['sub'], fill=(255, 255, 255))

d1.text((bx+60, by+160), 'Quantum-Classical Separation in Bounded-Resource Tasks', font=fonts['big'], fill=(255, 255, 255))
d1.text((bx+60, by+216), 'Arising from Measurement Contextuality', font=fonts['title'], fill=(56, 189, 248))
d1.text((bx+60, by+275), 'AUTHORS: Google Quantum AI & Collaborators (Kumar, Roushan, Devoret et al.)', font=fonts['h2'], fill=(203, 213, 225))
d1.text((bx+60, by+315), 'HARDWARE: Google Willow Superconducting Processor  |  BENCHMARK: Mermin-Peres Game', font=fonts['sub'], fill=(148, 163, 184))

# Highlight Box
hx, hy, hw, hh = bx+60, by+370, bw-120, 290
d1.rounded_rectangle([(hx, hy), (hx+hw, hy+hh)], radius=14, fill=(10, 14, 24), outline=(245, 158, 11), width=2)
d1.text((hx+30, hy+25), 'CRITICAL FINDING: THE 8/9 PARADOX BROKEN', font=fonts['sub'], fill=(245, 158, 11))

# Vox-style yellow highlighter sweep
d1.rectangle([(hx+30, hy+65), (hx+hw-30, hy+115)], fill=(254, 240, 138))
d1.text((hx+40, hy+75), 'No classical strategy can exceed a theoretical success rate of 8/9 (~88.89%).', font=fonts['title'], fill=(15, 23, 42))

d1.text((hx+30, hy+140), 'Google Willow Measured Win Rate: 98.3% (+-0.4%)', font=fonts['big'], fill=(56, 189, 248))
d1.text((hx+30, hy+200), 'Definitively proves quantum pseudo-telepathy and refutes non-contextual hidden variable models,', font=fonts['body'], fill=(226, 232, 240))
d1.text((hx+30, hy+230), 'confirming that physical values do not exist independent of the measurement context.', font=fonts['body'], fill=(148, 163, 184))

# Footer telemetry
d1.line([(bx+60, by+720), (bx+bw-60, by+720)], fill=(30, 41, 59), width=1)
d1.text((bx+60, by+745), 'VERIFIED EVIDENCE: Real superconducting qubits executing non-local parity games without classical communication.', font=fonts['sub'], fill=(100, 116, 139))

c1.save('assets/proof_cards/proof_1_science_paper.png')
print('Proof 1 generated: assets/proof_cards/proof_1_science_paper.png')

# ==============================================================================
# PROOF 2: The Mermin-Peres 3x3 Magic Square Parity Contradiction Proof
# ==============================================================================
c2 = Image.new('RGB', (W, H), (8, 12, 20))
d2 = ImageDraw.Draw(c2)

# Subtle grid
for x in range(40, W-40, 48):
    for y in range(40, H-40, 48):
        d2.point((x, y), fill=(20, 28, 44))

# Top Broadcast Bar
d2.rectangle([(0, 40), (W, 44)], fill=(56, 189, 248))
d2.text((70, 56), 'ZERO HORIZON BRIEF', font=fonts['h2'], fill=(255, 255, 255))
d2.text((W - 740, 56), 'MATHEMATICAL PROOF // MERMIN-PERES PARITY', font=fonts['h2'], fill=(56, 189, 248))

# Main Frame
fx, fy, fw, fh = 120, 125, 1680, 880
d2.rounded_rectangle([(fx, fy), (fx+fw, fy+fh)], radius=18, fill=(15, 20, 32), outline=(56, 189, 248), width=2)

d2.text((fx+60, fy+45), 'THE MERMIN-PERES 3x3 MAGIC SQUARE CONTRADICTION', font=fonts['big'], fill=(255, 255, 255))
d2.text((fx+60, fy+105), 'Why classical physics mathematically caps win rates at 8 out of 9 (88.9%)', font=fonts['h2'], fill=(56, 189, 248))

# 3x3 Grid on Left
gx, gy, cell = fx+80, fy+170, 140
for r in range(3):
    for c in range(3):
        x1, y1 = gx + c * cell, gy + r * cell
        x2, y2 = x1 + cell, y1 + cell
        d2.rectangle([(x1, y1), (x2, y2)], outline=(56, 189, 248), width=3, fill=(11, 15, 25))

# Cell values showing an optimal classical attempt
labels = [
    ['+1', '+1', '+1'],
    ['+1', '-1', '-1'],
    ['+1', '-1', '? (-1)']
]
for r in range(3):
    for c in range(3):
        tx, ty = gx + c * cell + 45, gy + r * cell + 50
        val = labels[r][c]
        color = (239, 68, 68) if '?' in val else (255, 255, 255)
        d2.text((tx - (20 if '?' in val else 0), ty), val, font=fonts['title'], fill=color)

# Row parity arrows on the right of grid
row_targets = ['Row 1 Product = +1', 'Row 2 Product = +1', 'Row 3 Product = +1']
for r in range(3):
    ry = gy + r * cell + 50
    d2.line([(gx + 3 * cell + 20, ry + 15), (gx + 3 * cell + 70, ry + 15)], fill=(16, 185, 129), width=3)
    d2.polygon([(gx + 3 * cell + 80, ry + 15), (gx + 3 * cell + 65, ry + 5), (gx + 3 * cell + 65, ry + 25)], fill=(16, 185, 129))
    d2.text((gx + 3 * cell + 95, ry), row_targets[r], font=fonts['h2'], fill=(16, 185, 129))

# Col parity arrows at the bottom of grid
col_targets = ['Col 1 = -1', 'Col 2 = -1', 'Col 3 = -1']
for c in range(3):
    cx = gx + c * cell + 70
    d2.line([(cx, gy + 3 * cell + 20), (cx, gy + 3 * cell + 70)], fill=(245, 158, 11), width=3)
    d2.polygon([(cx, gy + 3 * cell + 80), (cx - 10, gy + 3 * cell + 65), (cx + 10, gy + 3 * cell + 65)], fill=(245, 158, 11))
    d2.text((cx - 50, gy + 3 * cell + 95), col_targets[c], font=fonts['sub'], fill=(245, 158, 11))

# Right Column: The Rigorous Proof
rx = fx + 900
d2.rounded_rectangle([(rx, fy+170), (rx+720, fy+680)], radius=14, fill=(10, 14, 24), outline=(239, 68, 68), width=2)
d2.text((rx+30, fy+195), 'THE IMPOSSIBLE PARITY EQUATION', font=fonts['title'], fill=(239, 68, 68))

d2.text((rx+30, fy+260), '1. Total Row Product:', font=fonts['h2'], fill=(255, 255, 255))
d2.text((rx+50, fy+295), '(+1) * (+1) * (+1) = +1', font=fonts['mono'], fill=(16, 185, 129))

d2.text((rx+30, fy+350), '2. Total Column Product:', font=fonts['h2'], fill=(255, 255, 255))
d2.text((rx+50, fy+385), '(-1) * (-1) * (-1) = -1', font=fonts['mono'], fill=(245, 158, 11))

d2.text((rx+30, fy+440), '3. Classical Contradiction:', font=fonts['h2'], fill=(255, 255, 255))
d2.text((rx+50, fy+475), 'Product of all 9 cells = +1 AND -1 simultaneously!', font=fonts['h2'], fill=(239, 68, 68))

d2.text((rx+30, fy+535), '4. Classical Limit:', font=fonts['h2'], fill=(255, 255, 255))
d2.text((rx+50, fy+565), 'Max solvable cells = 8 out of 9  ==>  WIN RATE <= 88.89%', font=fonts['title'], fill=(245, 158, 11))

d2.text((rx+30, fy+615), '5. Quantum Entanglement Solution:', font=fonts['h2'], fill=(255, 255, 255))
d2.text((rx+50, fy+645), 'Quantum Pseudo-Telepathy = 100% Win Rate (98.3% Measured on Willow)', font=fonts['title'], fill=(56, 189, 248))

# Bottom telemetry
d2.line([(fx+60, fy+780), (fx+fw-60, fy+780)], fill=(30, 41, 59), width=1)
d2.text((fx+60, fy+805), 'CONCLUSION: Reality is non-classical. The state of a particle depends strictly on how it is observed.', font=fonts['sub'], fill=(148, 163, 184))

c2.save('assets/proof_cards/proof_2_mermin_peres_grid.png')
print('Proof 2 generated: assets/proof_cards/proof_2_mermin_peres_grid.png')
