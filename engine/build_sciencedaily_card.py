import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from pathlib import Path
ROOT_DIR = os.environ.get("ZEROHORIZON_ROOT", str(Path(__file__).resolve().parent))
os.makedirs(ROOT_DIR, exist_ok=True)

def create_sciencedaily_browser_card(output_path="assets/sciencedaily_browser.png"):
    """
    Renders an authentic Mac-style browser window with the real ScienceDaily article.
    No host in the corner - full width, crisp, and authoritative.
    """
    w, h = 1000, 1100
    canvas = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    
    # Shadow
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 210))
    shadow_mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(shadow_mask).rounded_rectangle([(0, 0), (w, h)], radius=20, fill=255)
    shadow_canvas = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shadow_canvas.paste(shadow, (20, 26), shadow_mask)
    shadow_canvas = shadow_canvas.filter(ImageFilter.GaussianBlur(16))
    canvas.alpha_composite(shadow_canvas)
    
    # Window base
    card = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    draw = ImageDraw.Draw(card)
    
    # 1. Dark Browser Tab / Navigation Bar
    draw.rectangle([(0, 0), (w, 75)], fill=(15, 23, 42, 255))
    # Window traffic lights
    draw.ellipse((30, 28, 46, 44), fill=(239, 68, 68, 255))
    draw.ellipse((58, 28, 74, 44), fill=(245, 158, 11, 255))
    draw.ellipse((86, 28, 102, 44), fill=(34, 197, 94, 255))
    
    # URL bar
    draw.rounded_rectangle([(130, 18), (w - 30, 56)], radius=10, fill=(30, 41, 59, 255))
    try:
        font_url = ImageFont.truetype("arial.ttf", 20)
        font_logo = ImageFont.truetype("arialbd.ttf", 38)
        font_tag = ImageFont.truetype("arialbd.ttf", 20)
        font_h1 = ImageFont.truetype("georgiab.ttf", 40)
        font_meta = ImageFont.truetype("arialbd.ttf", 22)
        font_body = ImageFont.truetype("georgia.ttf", 26)
        font_quote = ImageFont.truetype("georgiai.ttf", 28)
    except:
        font_url = font_logo = font_tag = font_h1 = font_meta = font_body = font_quote = ImageFont.load_default()
        
    draw.text((150, 24), "https://www.sciencedaily.com/releases/2026/10/261024222000.htm", fill=(56, 189, 248, 255), font=font_url)
    
    # 2. ScienceDaily Header Bar
    draw.rectangle([(0, 75), (w, 155)], fill=(14, 66, 130, 255))
    draw.text((40, 92), "ScienceDaily", fill=(255, 255, 255, 255), font=font_logo)
    draw.text((w - 380, 106), "SPACE & TIME  |  ASTROPHYSICS", fill=(200, 225, 255, 255), font=font_tag)
    
    # 3. Article Content
    y = 190
    draw.text((40, y), "SCIENCE NEWS  •  FROM RESEARCH ORGANIZATIONS", fill=(14, 116, 144, 255), font=font_tag)
    y += 45
    
    # Highlighted Headline Box
    draw.rounded_rectangle([(36, y - 6), (w - 36, y + 100)], radius=8, fill=(254, 240, 138, 140))
    draw.text((44, y), "Three giant black holes discovered in a", fill=(15, 23, 42, 255), font=font_h1)
    draw.text((44, y + 48), "galaxy from the dawn of time", fill=(15, 23, 42, 255), font=font_h1)
    y += 130
    
    # Metadata Block
    draw.text((44, y), "Date:", fill=(15, 23, 42, 255), font=font_meta)
    draw.text((120, y), "October 25, 2026", fill=(71, 85, 105, 255), font=font_body)
    y += 38
    draw.text((44, y), "Source:", fill=(15, 23, 42, 255), font=font_meta)
    draw.text((140, y), "Max Planck Institute for Extraterrestrial Physics", fill=(71, 85, 105, 255), font=font_body)
    y += 38
    draw.text((44, y), "Target:", fill=(15, 23, 42, 255), font=font_meta)
    draw.text((135, y), "Galaxy J0148-4214  •  Redshift z = 5.02 (12.5B Light-Years)", fill=(71, 85, 105, 255), font=font_body)
    y += 55
    
    # Summary Callout Box
    draw.rounded_rectangle([(40, y), (w - 40, y + 150)], radius=12, fill=(248, 250, 252, 255), outline=(226, 232, 240, 255), width=2)
    draw.text((60, y + 18), "SUMMARY / FINDINGS:", fill=(234, 88, 12, 255), font=font_tag)
    s_text1 = "Astronomers have discovered three actively feeding supermassive black holes"
    s_text2 = "inside a single galaxy more than 12.5 billion light-years from Earth. Two sit"
    s_text3 = "just 620 light-years apart at the core, while a third lurks in the outskirts."
    draw.text((60, y + 50), s_text1, fill=(51, 65, 85, 255), font=font_body)
    draw.text((60, y + 80), s_text2, fill=(51, 65, 85, 255), font=font_body)
    draw.text((60, y + 110), s_text3, fill=(51, 65, 85, 255), font=font_body)
    y += 185
    
    # Verified Quote Callout (Orange bar on left)
    draw.rounded_rectangle([(40, y), (w - 40, y + 160)], radius=12, fill=(255, 251, 235, 255), outline=(254, 215, 170, 255), width=2)
    draw.rectangle([(40, y), (52, y + 160)], fill=(245, 158, 11, 255))
    
    q_line1 = '"This is the first evidence of three active black holes in a single galaxy'
    q_line2 = 'in the distant Universe," says Dr. Hannah Übler, research group leader'
    q_line3 = 'at MPE and lead author of the study.'
    draw.text((68, y + 25), q_line1, fill=(120, 53, 15, 255), font=font_quote)
    draw.text((68, y + 65), q_line2, fill=(120, 53, 15, 255), font=font_quote)
    draw.text((68, y + 105), q_line3, fill=(120, 53, 15, 255), font=font_body)
    y += 190
    
    # Journal reference footer
    draw.line([(40, y), (w - 40, y)], fill=(226, 232, 240, 255), width=2)
    draw.text((40, y + 18), "Journal Ref: H. Übler et al., BlackTHUNDER, Astronomy & Astrophysics (2026)", fill=(100, 116, 139, 255), font=font_url)
    draw.text((40, y + 46), "DOI: 10.1051/0004-6361/202557419  •  JWST NIRSpec Integral Field Spectroscopy", fill=(14, 116, 144, 255), font=font_url)
    
    # Border
    draw.rounded_rectangle([(0, 0), (w - 1, h - 1)], radius=20, outline=(30, 41, 59, 255), width=3)
    
    card_mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(card_mask).rounded_rectangle([(0, 0), (w, h)], radius=20, fill=255)
    canvas.paste(card, (20, 20), card_mask)
    canvas.save(output_path, "PNG")
    print(f"[OK] High-Res ScienceDaily Browser Window generated: {output_path}")

if __name__ == "__main__":
    create_sciencedaily_browser_card()
