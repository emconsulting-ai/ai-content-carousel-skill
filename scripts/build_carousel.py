#!/usr/bin/env python3
"""
Carrossel Movimento.ai — gerador de slides de carrossel (Instagram/LinkedIn).

Uso:
    python3 build_carousel.py config.json

O config.json descreve a marca (cores, rodapé, foto de fundo opcional) e a
lista de slides. Veja references/config_example.json neste skill para um
exemplo completo e references/schema.md para a referência de campos.

Saída: um PNG por slide (1080x1350, proporção 4:5 do Instagram) na pasta
de saída indicada em "output_dir".
"""

import json
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

W, H = 1080, 1350
FONT_DIR = "/usr/share/fonts/truetype/liberation/"
BOLD = FONT_DIR + "LiberationSans-Bold.ttf"
REG = FONT_DIR + "LiberationSans-Regular.ttf"

DEFAULT_COLORS = {
    "bg": [255, 255, 255],
    "green": [0, 110, 72],        # títulos
    "green_light": [30, 140, 100],  # destaques / frases-chave
    "text": [35, 38, 42],          # corpo do texto
    "grey": [110, 118, 128],       # texto secundário / rodapé
    "line": [225, 228, 232]        # linha divisória do rodapé
}


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_wrapped(draw, text, xy, fnt, fill, max_width, line_spacing=1.25, align="left"):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        bbox = draw.textbbox((0, 0), test, font=fnt)
        if bbox[2] - bbox[0] <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    x, y = xy
    line_h = int(fnt.size * line_spacing)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=fnt)
        lw = bbox[2] - bbox[0]
        lx = x + (max_width - lw) / 2 if align == "center" else x
        draw.text((lx, y), line, font=fnt, fill=tuple(fill))
        y += line_h
    return y


def make_bg_photo_layer(photo_path, bg_color):
    """
    Prepara uma versão suave e esmaecida da foto para ficar atrás do texto,
    com fade total no topo (onde ficam os títulos) e mais visível na parte
    inferior/central do slide. Fica como uma "marca d'água" discreta.
    """
    photo = Image.open(photo_path).convert("RGB")
    pw, ph = photo.size
    target_ratio = W / H
    src_ratio = pw / ph
    if src_ratio > target_ratio:
        new_w = int(ph * target_ratio)
        left = (pw - new_w) // 2
        photo = photo.crop((left, 0, left + new_w, ph))
    else:
        new_h = int(pw / target_ratio)
        photo = photo.crop((0, 0, pw, new_h))
    photo = photo.resize((W, H), Image.LANCZOS)

    photo = ImageEnhance.Color(photo).enhance(0.35)
    photo = ImageEnhance.Brightness(photo).enhance(1.35)
    photo = ImageEnhance.Contrast(photo).enhance(0.9)
    photo = photo.filter(ImageFilter.GaussianBlur(2))

    mask = Image.new("L", (W, H), 0)
    mdraw = ImageDraw.Draw(mask)
    for y in range(H):
        t = y / H
        if t < 0.30:
            v = 0
        elif t < 0.75:
            v = int(70 * (t - 0.30) / 0.45)
        else:
            v = 70
        mdraw.line([(0, y), (W, y)], fill=v)

    edge_mask = Image.new("L", (W, H), 255)
    edraw = ImageDraw.Draw(edge_mask)
    fade = 200
    for x in range(fade):
        a = int(255 * (x / fade))
        edraw.line([(x, 0), (x, H)], fill=a)
        edraw.line([(W - 1 - x, 0), (W - 1 - x, H)], fill=a)

    mask = ImageChops.multiply(mask, edge_mask)
    mask = mask.filter(ImageFilter.GaussianBlur(30))

    white = Image.new("RGB", (W, H), tuple(bg_color))
    return Image.composite(photo, white, mask)


def build(config_path):
    with open(config_path) as f:
        cfg = json.load(f)

    colors = dict(DEFAULT_COLORS)
    colors.update(cfg.get("colors", {}))
    brand_label = cfg.get("brand_label", "MOVIMENTO.AI")
    photo_path = cfg.get("photo_path")
    output_dir = cfg.get("output_dir", "./carousel_output")
    os.makedirs(output_dir, exist_ok=True)

    slides = cfg["slides"]
    total = len(slides)

    if photo_path and os.path.exists(photo_path):
        base_bg = make_bg_photo_layer(photo_path, colors["bg"])
    else:
        base_bg = Image.new("RGB", (W, H), tuple(colors["bg"]))

    def footer(d, page):
        f = font(BOLD, 24)
        d.text((60, H - 70), brand_label, font=f, fill=tuple(colors["grey"]))
        pg = f"{page:02d}/{total:02d}"
        bbox = d.textbbox((0, 0), pg, font=f)
        d.text((W - 60 - (bbox[2] - bbox[0]), H - 70), pg, font=f, fill=tuple(colors["grey"]))
        d.line([(60, H - 90), (W - 60, H - 90)], fill=tuple(colors["line"]), width=2)

    def accent_bar(d, y, x=60, w=90, h=10):
        d.rectangle([x, y, x + w, y + h], fill=tuple(colors["green"]))

    color_map = {
        "green": colors["green"],
        "green_light": colors["green_light"],
        "text": colors["text"],
        "grey": colors["grey"],
    }

    for i, slide in enumerate(slides, start=1):
        img = base_bg.copy()
        d = ImageDraw.Draw(img)
        stype = slide.get("type", "content")

        if stype == "cover":
            accent_bar(d, 120)
            if slide.get("kicker"):
                d.text((60, 150), slide["kicker"], font=font(BOLD, 30), fill=tuple(colors["green"]))
            y = draw_wrapped(d, slide["title"], (60, 230), font(BOLD, slide.get("title_size", 80)),
                              colors["green"], W - 120, line_spacing=1.08)
            if slide.get("subtitle"):
                sub_y = slide.get("subtitle_y", 990)
                draw_wrapped(d, slide["subtitle"], (60, sub_y), font(REG, 36), colors["text"], W - 120, line_spacing=1.3)

        elif stype == "content":
            y = 110
            if slide.get("number"):
                d.text((60, y), slide["number"], font=font(BOLD, 50), fill=tuple(colors["green_light"]))
                y = 190
            else:
                y = 160
            y = draw_wrapped(d, slide["heading"], (60, y), font(BOLD, slide.get("heading_size", 52)),
                              colors["green"], W - 120, line_spacing=1.1)
            y += slide.get("gap_after_heading", 90)
            for para in slide.get("paragraphs", []):
                col = color_map.get(para.get("color", "text"), colors["text"])
                y = draw_wrapped(d, para["text"], (60, y), font(REG, para.get("size", 38)), col, W - 120, line_spacing=1.4)
                y += para.get("gap_after", 50)

        elif stype == "cta":
            accent_bar(d, 140)
            y = draw_wrapped(d, slide["heading"], (60, 190), font(BOLD, slide.get("heading_size", 58)),
                              colors["green"], W - 120, line_spacing=1.1)
            y += 40
            for para in slide.get("paragraphs", []):
                col = color_map.get(para.get("color", "text"), colors["text"])
                y = draw_wrapped(d, para["text"], (60, y), font(para.get("font", REG) if para.get("font") != "bold" else BOLD,
                                  para.get("size", 38)), col, W - 120, line_spacing=1.35)
                y += para.get("gap_after", 50)
            if slide.get("closing"):
                closing_y = slide.get("closing_y", 1150)
                draw_wrapped(d, slide["closing"], (60, closing_y), font(BOLD, 40), colors["grey"], W - 120)

        footer(d, i)
        img.save(os.path.join(output_dir, f"slide_{i:02d}.png"))

    print(f"OK: {total} slides salvos em {output_dir}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python3 build_carousel.py config.json")
        sys.exit(1)
    build(sys.argv[1])
