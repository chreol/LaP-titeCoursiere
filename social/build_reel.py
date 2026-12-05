"""Vertical social video for La P'Tite Coursière. Facts only, no invented claims."""
from pathlib import Path
import subprocess

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
ROOT = Path(r"D:\VibeCode") / "LaP'titeCoursiere"
LOGO = ROOT / "public" / "images" / "LOGO La P'tite Coursiere Fond Transparent.webp"
OUT = Path(__file__).resolve().parent / "la-ptite-coursiere-reseaux.mp4"

PLUM = (74, 21, 68)
INK = (44, 14, 41)
GOLD = (223, 163, 36)
GOLD_LT = (245, 203, 92)
GOLD_DEEP = (122, 78, 10)
CREAM = (250, 238, 231)
MUTED = (107, 66, 103)

FONT_B = Path(r"C:\Windows\Fonts\segoeuib.ttf")
FONT_R = Path(r"C:\Windows\Fonts\segoeui.ttf")


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def gradient(top, bottom) -> Image.Image:
    column = Image.new("RGB", (1, H))
    pixels = column.load()
    for y in range(H):
        t = y / (H - 1)
        pixels[0, y] = tuple(int(a + (b - a) * t) for a, b in zip(top, bottom))
    return column.resize((W, H), Image.Resampling.BILINEAR)


def ease(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def load_logo(size: int) -> Image.Image:
    logo = Image.open(LOGO).convert("RGBA")
    logo.thumbnail((size, size), Image.Resampling.LANCZOS)
    return logo


def paste_logo(base: Image.Image, logo: Image.Image, center_y: int, dy: int) -> None:
    x = (W - logo.width) // 2
    y = center_y - logo.height // 2 + dy
    base.paste(logo, (x, y), logo)


def center(draw: ImageDraw.ImageDraw, y: int, text: str, face, fill, dy: int = 0) -> None:
    draw.text((W // 2, y + dy), text, font=face, fill=fill, anchor="mm")


BG_PLUM = gradient((44, 14, 41), (74, 21, 68))
BG_CREAM = gradient(CREAM, (242, 224, 216))
LOGO_LG = load_logo(520)
LOGO_SM = load_logo(280)


def scene_hook(local_t: float) -> Image.Image:
    img = BG_PLUM.copy()
    draw = ImageDraw.Draw(img)
    dy = int((1 - ease(local_t / 0.28)) * 36)
    paste_logo(img, LOGO_LG, 760, dy)
    center(draw, 1180, "Soufflez.", font(FONT_B, 108), CREAM, dy)
    center(draw, 1290, "On s’occupe de tout", font(FONT_R, 48), GOLD_LT, dy)
    center(draw, 1360, "à Yaoundé.", font(FONT_B, 64), GOLD, dy)
    center(draw, 1760, "Aide à domicile", font(FONT_R, 32), (250, 238, 231))
    return img


def scene_services(local_t: float) -> Image.Image:
    img = BG_CREAM.copy()
    draw = ImageDraw.Draw(img)
    dy = int((1 - ease(local_t / 0.28)) * 36)
    center(draw, 280, "CE QU’ON PREND EN CHARGE", font(FONT_B, 28), GOLD_DEEP, dy)
    center(draw, 390, "Le quotidien,", font(FONT_B, 84), PLUM, dy)
    center(draw, 490, "sans le porter seul.", font(FONT_B, 64), INK, dy)
    lines = [
        "Ménage et entretien",
        "Lessive et repassage",
        "Vaisselle",
        "Repas",
        "Courses",
        "Coiffure enfant",
        "Transport",
        "Assistance quotidienne",
    ]
    y = 640
    for line in lines:
        box = (140, y - 38 + dy, 940, y + 38 + dy)
        draw.rounded_rectangle(box, radius=28, fill=(255, 255, 255))
        draw.text((190, y + dy), line, font=font(FONT_B, 38), fill=PLUM, anchor="lm")
        y += 108
    return img


def scene_prices(local_t: float) -> Image.Image:
    img = BG_PLUM.copy()
    draw = ImageDraw.Draw(img)
    dy = int((1 - ease(local_t / 0.28)) * 36)
    center(draw, 300, "DES PRIX CLAIRS", font(FONT_B, 28), GOLD, dy)
    center(draw, 420, "Dès le départ.", font(FONT_B, 84), CREAM, dy)
    rows = [
        ("Ménage de chambre", "3 500 FCFA"),
        ("Vaisselle studio", "1 500 FCFA"),
        ("Courses", "2 000 FCFA"),
    ]
    y = 620
    for name, price in rows:
        draw.rounded_rectangle((120, y + dy, 960, y + 180 + dy), radius=32, fill=(255, 248, 242))
        draw.text((170, y + 58 + dy), name, font=font(FONT_R, 36), fill=MUTED, anchor="lm")
        draw.text((170, y + 120 + dy), price, font=font(FONT_B, 52), fill=INK, anchor="lm")
        y += 220
    center(draw, 1560, "Ce sont des prix de départ.", font(FONT_R, 34), GOLD_LT, dy)
    center(draw, 1620, "Le montant exact se confirme", font(FONT_R, 34), CREAM, dy)
    center(draw, 1680, "par message.", font(FONT_R, 34), CREAM, dy)
    return img


def scene_where(local_t: float) -> Image.Image:
    img = BG_CREAM.copy()
    draw = ImageDraw.Draw(img)
    dy = int((1 - ease(local_t / 0.28)) * 36)
    center(draw, 320, "À YAOUNDÉ", font(FONT_B, 28), GOLD_DEEP, dy)
    center(draw, 460, "7j/7", font(FONT_B, 140), PLUM, dy)
    center(draw, 620, "de 07h à 18h", font(FONT_B, 64), INK, dy)
    center(draw, 820, "Quartiers desservis", font(FONT_B, 36), PLUM, dy)
    areas = [
        "Tam-Tam  ·  Jouvence  ·  Simbock",
        "Mendong  ·  Acacia  ·  Damas",
        "Nsimeyong  ·  Terre Rouge",
        "Rond-Point Express",
    ]
    y = 960
    for line in areas:
        center(draw, y, line, font(FONT_R, 36), INK, dy)
        y += 90
    center(draw, 1500, "Un quartier voisin ?", font(FONT_B, 40), PLUM, dy)
    center(draw, 1570, "On vérifie la disponibilité", font(FONT_R, 36), MUTED, dy)
    center(draw, 1630, "ensemble.", font(FONT_R, 36), MUTED, dy)
    return img


def scene_cta(local_t: float) -> Image.Image:
    img = BG_PLUM.copy()
    draw = ImageDraw.Draw(img)
    dy = int((1 - ease(local_t / 0.28)) * 36)
    paste_logo(img, LOGO_SM, 430, dy)
    center(draw, 760, "Un message suffit.", font(FONT_B, 64), CREAM, dy)
    draw.rounded_rectangle((140, 900 + dy, 940, 1180 + dy), radius=48, fill=GOLD)
    center(draw, 990, "WhatsApp", font(FONT_B, 42), INK, dy)
    center(draw, 1080, "671 290 827", font(FONT_B, 78), INK, dy)
    center(draw, 1360, "CHREOL EMPIRE SARL", font(FONT_B, 32), GOLD_LT, dy)
    center(draw, 1430, "La P’Tite Coursière", font(FONT_R, 36), CREAM, dy)
    center(draw, 1500, "Yaoundé, Cameroun", font(FONT_R, 32), CREAM, dy)
    return img


SCENES = [scene_hook, scene_services, scene_prices, scene_where, scene_cta]
HOLD = 4 * FPS
FADE = 12


def frame_at(index: int) -> Image.Image:
    span = HOLD
    scene_i = min(index // span, len(SCENES) - 1)
    local = (index % span) / span
    current = SCENES[scene_i](local if index < span * len(SCENES) else 1)
    boundary = index % span
    if scene_i > 0 and boundary < FADE:
        previous = SCENES[scene_i - 1](1)
        return Image.blend(previous, current, boundary / FADE)
    return current


def main() -> None:
    total = HOLD * len(SCENES)
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ffmpeg, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(OUT),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    for i in range(total):
        proc.stdin.write(frame_at(i).tobytes())
    proc.stdin.close()
    code = proc.wait()
    if code != 0:
        raise SystemExit(code)
    print(OUT)


if __name__ == "__main__":
    main()
