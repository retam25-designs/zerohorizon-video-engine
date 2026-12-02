import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_evidence_card(
    source_name: str,
    source_tag: str,
    quote_text: str,
    highlight_text: str,
    output_path: str = "card.png",
    card_width: int = 940,
    card_height: int = 560
):
    """
    Renders an authentic, elevated documentary evidence card with metadata pill badge.
    Returns card image path and bounding box of the highlighted text (for animation).
    """
    # 1. Base card with transparency
    padding = 40
    img = Image.new("RGBA", (card_width + 60, card_height + 60), (0, 0, 0, 0))
    
    # 2. Ambient drop shadow
    shadow = Image.new("RGBA", (card_width, card_height), (0, 0, 0, 160))
    # Soft rounded shadow mask
    shadow_mask = Image.new("L", (card_width, card_height), 0)
    ImageDraw.Draw(shadow_mask).rounded_rectangle([(0, 0), (card_width, card_height)], radius=24, fill=255)
    
    # Paste shadow with blur
    shadow_canvas = Image.new("RGBA", img.size, (0, 0, 0, 0))
    shadow_canvas.paste(shadow, (30, 38), shadow_mask)
    shadow_canvas = shadow_canvas.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(shadow_canvas)
    
    # 3. White card surface (sleek minimalist card)
    card_surface = Image.new("RGBA", (card_width, card_height), (255, 255, 255, 250))
    card_mask = Image.new("L", (card_width, card_height), 0)
    ImageDraw.Draw(card_mask).rounded_rectangle([(0, 0), (card_width, card_height)], radius=24, fill=255)
    
    # Border stroke (subtle dark gray border)
    draw_card = ImageDraw.Draw(card_surface)
    draw_card.rounded_rectangle([(0, 0), (card_width - 1, card_height - 1)], radius=24, outline=(225, 228, 232, 255), width=2)
    
    # 4. Header metadata pill badge
    # e.g., [ NATURE • BREAKTHROUGH ]
    pill_text = f"●  {source_name.upper()}  |  {source_tag.upper()}"
    try:
        font_pill = ImageFont.truetype("arialbd.ttf", 22)
        font_headline = ImageFont.truetype("arialbd.ttf", 36)
        font_body = ImageFont.truetype("arial.ttf", 28)
    except IOError:
        font_pill = ImageFont.load_default()
        font_headline = ImageFont.load_default()
        font_body = ImageFont.load_default()
        
    pill_w = draw_card.textlength(pill_text, font=font_pill) + 40
    pill_h = 44
    draw_card.rounded_rectangle([(padding, padding), (padding + pill_w, padding + pill_h)], radius=12, fill=(240, 243, 246, 255))
    draw_card.text((padding + 20, padding + 10), pill_text, fill=(36, 41, 47, 255), font=font_pill)
    
    # 5. Headline / Quote Rendering
    y_cursor = padding + pill_h + 36
    draw_card.text((padding, y_cursor), "INVESTIGATION REPORT", fill=(101, 109, 118, 255), font=font_pill)
    y_cursor += 40
    
    # Word wrap quote_text
    words = quote_text.split()
    lines = []
    curr_line = []
    for w in words:
        test_line = " ".join(curr_line + [w])
        if draw_card.textlength(test_line, font=font_headline) < (card_width - (padding * 2)):
            curr_line.append(w)
        else:
            lines.append(" ".join(curr_line))
            curr_line = [w]
    if curr_line:
        lines.append(" ".join(curr_line))
        
    highlight_coords = []
    # Render lines & locate highlight_text
    for line in lines:
        line_w = draw_card.textlength(line, font=font_headline)
        # Check if line contains highlight_text or part of it
        if highlight_text.lower() in line.lower():
            # calculate exact bounding box of highlight_text inside this line
            idx = line.lower().find(highlight_text.lower())
            prefix = line[:idx]
            prefix_w = draw_card.textlength(prefix, font=font_headline)
            hl_w = draw_card.textlength(line[idx:idx+len(highlight_text)], font=font_headline)
            highlight_coords.append({
                "x": 30 + padding + prefix_w,
                "y": 30 + y_cursor,
                "w": hl_w,
                "h": 46
            })
        draw_card.text((padding, y_cursor), line, fill=(17, 24, 39, 255), font=font_headline)
        y_cursor += 54
        
    img.paste(card_surface, (30, 30), card_mask)
    img.save(output_path, "PNG")
    print(f"[OK] Evidence card created: {output_path}")
    return output_path, highlight_coords

if __name__ == "__main__":
    create_evidence_card(
        source_name="Nature Journal",
        source_tag="Published Oct 2026",
        quote_text="Astronomers have detected an unprecedented repeating signal from deep space that defies existing astrophysics models.",
        highlight_text="defies existing astrophysics models",
        output_path="test_card.png"
    )
