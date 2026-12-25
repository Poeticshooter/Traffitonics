#!/usr/bin/env python3
"""Generate Traffitonics app icons + OG image from the original logo mark.

Mark: lime "T" (traffic) crossed by a coral rising route arrow (growth)
on a dark rounded tile. Pure PIL, no external assets.
Run: python3 scripts/make-assets.py
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
DARK_TOP, DARK_BOT = (22, 36, 26), (11, 16, 12)
LIME_TOP, LIME_BOT = (217, 255, 122), (155, 225, 93)
CORAL = (255, 122, 89)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(size, top, bot):
    w, h = size
    img = Image.new("RGB", size)
    d = ImageDraw.Draw(img)
    for y in range(h):
        d.line([(0, y), (w, y)], fill=lerp(top, bot, y / max(h - 1, 1)))
    return img


def draw_mark(size, pad_ratio=0.0, full_bleed=False):
    """Logo mark at `size` px (supersampled 4x internally by caller scale)."""
    s = size
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    pad = int(s * pad_ratio)
    box = [pad, pad, s - pad, s - pad]
    tile_w = box[2] - box[0]
    # tile
    grad = vgrad((tile_w, tile_w), DARK_TOP, DARK_BOT).convert("RGBA")
    mask = Image.new("L", (tile_w, tile_w), 0)
    md = ImageDraw.Draw(mask)
    radius = 0 if full_bleed else int(tile_w * 15 / 64)
    md.rounded_rectangle([0, 0, tile_w - 1, tile_w - 1], radius=radius, fill=255)
    img.paste(grad, (box[0], box[1]), mask)
    d = ImageDraw.Draw(img)
    u = tile_w / 64.0  # design units
    ox, oy = box[0], box[1]
    # T (lime, vertical gradient via clipped strips)
    t_poly = [(12, 15), (52, 15), (52, 25), (37.5, 25), (37.5, 49),
              (26.5, 49), (26.5, 25), (12, 25)]
    t_mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(t_mask).polygon([(ox + x * u, oy + y * u) for x, y in t_poly], fill=255)
    lime = vgrad((s, s), LIME_TOP, LIME_BOT).convert("RGBA")
    img.paste(lime, (0, 0), t_mask)
    d = ImageDraw.Draw(img)
    # rising route arrow: dark halo then coral
    pts = [(ox + x * u, oy + y * u) for x, y in [(15, 51), (29, 39), (37, 43), (49, 29)]]
    d.line(pts, fill=(11, 16, 12, 255), width=max(2, int(9 * u)), joint="curve")
    d.line(pts, fill=CORAL + (255,), width=max(2, int(5 * u)), joint="curve")
    for p in pts:
        r = 2.5 * u
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=CORAL + (255,))
    head = [(ox + 42 * u, oy + 28.5 * u), (ox + 49.5 * u, oy + 28.5 * u), (ox + 49.5 * u, oy + 36 * u)]
    d.line(head, fill=CORAL + (255,), width=max(2, int(5 * u)), joint="curve")
    return img


def save_icon(name, size, pad_ratio=0.0, full_bleed=False):
    big = draw_mark(size * 4, pad_ratio=pad_ratio, full_bleed=full_bleed)
    big.resize((size, size), Image.LANCZOS).save(os.path.join(ROOT, name))
    print(name, size)


def rounded(draw, box, radius, **kw):
    draw.rounded_rectangle(box, radius=radius, **kw)


def make_og():
    S = 2  # supersample
    W, H = 1200 * S, 630 * S
    img = vgrad((W, H), (16, 26, 18), (9, 13, 10)).convert("RGBA")
    # glows
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.52, -H * 0.55, W * 1.25, H * 0.55], fill=(200, 241, 105, 90))
    gd.ellipse([-W * 0.25, H * 0.45, W * 0.35, H * 1.3], fill=(124, 108, 255, 70))
    gd.ellipse([W * 0.55, H * 0.55, W * 1.15, H * 1.35], fill=(255, 122, 89, 55))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90 * S)))
    d = ImageDraw.Draw(img)

    def font(path, px):
        return ImageFont.truetype(path, px * S)

    # logo tile + wordmark
    tile = draw_mark(104 * S)
    img.alpha_composite(tile, (72 * S, 64 * S))
    d = ImageDraw.Draw(img)
    d.text((200 * S, 78 * S), "Traffitonics", font=font(BOLD, 54), fill=(242, 244, 238))
    d.text((202 * S, 140 * S), "WE DRIVE DIGITALLY", font=font(BOLD, 21), fill=(200, 241, 105))

    d.text((72 * S, 238 * S), "Be the business", font=font(BOLD, 66), fill=(242, 244, 238))
    d.text((72 * S, 316 * S), "nearby customers find.", font=font(BOLD, 66), fill=(200, 241, 105))
    d.text((72 * S, 412 * S), "Google profile · Social media · Reels · Ads",
           font=font(REG, 29), fill=(190, 199, 186))
    d.text((72 * S, 452 * S), "Local businesses · Wagholi, Kharadi & Hadapsar",
           font=font(REG, 29), fill=(190, 199, 186))

    # chips
    chips = [("1 FREE REEL", (255, 122, 89), (255, 255, 255)),
             ("₹4,999/mo onwards", (200, 241, 105), (22, 36, 16))]
    x = 72 * S
    for label, bg, fg in chips:
        f = font(BOLD, 24)
        tw = d.textlength(label, font=f)
        rounded(d, [x, 522 * S, x + tw + 44 * S, 576 * S], 27 * S, fill=bg)
        d.text((x + 22 * S, 534 * S), label, font=f, fill=fg)
        x += tw + 44 * S + 18 * S

    # phone mock (right)
    px, py, pw, ph = 905 * S, 92 * S, 205 * S, 446 * S
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [px, py + 16 * S, px + pw, py + ph + 16 * S], radius=42 * S, fill=(0, 0, 0, 130))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(18 * S)))
    d = ImageDraw.Draw(img)
    rounded(d, [px, py, px + pw, py + ph], 42 * S, fill=(16, 20, 16))
    # reel gradient inside
    reel = Image.new("RGBA", (pw - 22 * S, ph - 22 * S))
    rd = ImageDraw.Draw(reel)
    stops = [(124, 108, 255), (244, 93, 156), (255, 122, 89), (245, 166, 35)]
    for yy in range(reel.height):
        t = yy / reel.height * (len(stops) - 1)
        i = min(int(t), len(stops) - 2)
        rd.line([(0, yy), (reel.width, yy)], fill=lerp(stops[i], stops[i + 1], t - i) + (255,))
    rmask = Image.new("L", reel.size, 0)
    ImageDraw.Draw(rmask).rounded_rectangle([0, 0, reel.width - 1, reel.height - 1],
                                            radius=32 * S, fill=255)
    img.paste(reel, (px + 11 * S, py + 11 * S), rmask)
    d = ImageDraw.Draw(img)
    cx, cy = px + pw // 2, py + int(ph * 0.44)
    d.ellipse([cx - 38 * S, cy - 38 * S, cx + 38 * S, cy + 38 * S], fill=(255, 255, 255, 240))
    d.polygon([(cx - 11 * S, cy - 17 * S), (cx - 11 * S, cy + 17 * S), (cx + 19 * S, cy)],
              fill=(16, 20, 16))
    for i, wlen in enumerate([110, 70]):
        yy = py + ph - (78 - i * 24) * S
        rounded(d, [px + 26 * S, yy, px + (26 + wlen) * S, yy + 10 * S], 5 * S,
                fill=(255, 255, 255, 235 if i == 0 else 170))
    rounded(d, [px + 26 * S, py + ph - 34 * S, px + pw - 26 * S, py + ph - 28 * S],
            3 * S, fill=(255, 255, 255, 90))
    rounded(d, [px + 26 * S, py + ph - 34 * S, px + 26 * S + int((pw - 52 * S) * 0.42),
                py + ph - 28 * S], 3 * S, fill=(200, 241, 105))

    # floating mini cards
    for (fx, fy, dot, lines) in [(742, 150, (200, 241, 105), [96, 64]),
                                 (760, 452, (37, 192, 95), [84, 56])]:
        fx, fy = fx * S, fy * S
        rounded(d, [fx, fy, fx + 168 * S, fy + 62 * S], 18 * S, fill=(255, 255, 255, 242))
        d.ellipse([fx + 14 * S, fy + 15 * S, fx + 46 * S, fy + 47 * S], fill=dot)
        for i, wlen in enumerate(lines):
            yy = fy + (18 + i * 20) * S
            rounded(d, [fx + 58 * S, yy, fx + (58 + wlen) * S, yy + 9 * S], 4 * S,
                    fill=(40, 48, 40) if i == 0 else (170, 178, 166))

    og = img.convert("RGB").resize((1200, 630), Image.LANCZOS)
    # Palette-quantise: ~46KB instead of ~222KB, text stays crisp.
    og.quantize(colors=256, method=Image.Quantize.FASTOCTREE,
                dither=Image.Dither.FLOYDSTEINBERG).save(
        os.path.join(ROOT, "og.png"), optimize=True)
    print("og.png 1200x630")


if __name__ == "__main__":
    save_icon("icon-192.png", 192)
    save_icon("icon-512.png", 512)
    # maskable: full-bleed dark bg, mark inside the safe zone
    bg = vgrad((512, 512), DARK_TOP, DARK_BOT).convert("RGBA")
    inner = draw_mark(400 * 4).resize((400, 400), Image.LANCZOS)
    bg.alpha_composite(inner, (56, 56))
    bg.save(os.path.join(ROOT, "icon-maskable-512.png"))
    print("icon-maskable-512.png 512")
    save_icon("apple-touch-icon.png", 180, full_bleed=True)
    make_og()
