"""Loaf Achieved: a flour-dusted robot proudly hoists a lopsided sourdough."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersample, final 1024x1024
W = H = 1024 * S
random.seed(7)


def font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size * S)
    return ImageFont.load_default()


def rr(d, box, r, **kw):
    d.rounded_rectangle([c * S for c in box], radius=r * S, **kw)


def ell(d, box, **kw):
    d.ellipse([c * S for c in box], **kw)


def line(d, pts, **kw):
    kw["width"] = kw.get("width", 4) * S
    d.line([(x * S, y * S) for x, y in pts], **kw)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def main():
    img = Image.new("RGB", (W, H), (250, 226, 190))
    d = ImageDraw.Draw(img, "RGBA")
    # warm wall gradient
    for y in range(1024):
        t = y / 1024
        c = (int(252 - 30 * t), int(231 - 52 * t), int(196 - 62 * t))
        d.line([(0, y * S), (W, y * S)], fill=c, width=S)
    # window with morning light, left
    rr(d, (70, 90, 330, 420), 26, fill=(255, 244, 205), outline=(176, 116, 72), width=10 * S)
    line(d, [(200, 95), (200, 415)], fill=(176, 116, 72), width=7)
    line(d, [(75, 255), (325, 255)], fill=(176, 116, 72), width=7)
    ell(d, (105, 120, 175, 190), fill=(255, 205, 92))
    poly(d, [(330, 420), (760, 1024), (430, 1024), (120, 420)], fill=(255, 236, 180, 70))
    # shelf right with jars
    rr(d, (822, 300, 965, 322), 8, fill=(165, 102, 62))
    for x, col, h in [(838, (96, 160, 140), 104), (902, (240, 180, 84), 78)]:
        rr(d, (x, 300 - h, x + 58, 302), 14, fill=col)
        rr(d, (x + 8, 292 - h, x + 50, 306 - h), 6, fill=(120, 74, 44))
    # hanging pans / bunting
    for i, col in enumerate([(214, 96, 77), (240, 180, 84), (96, 160, 140), (240, 140, 160)]):
        x = 430 + i * 120
        poly(d, [(x, 60), (x + 84, 60), (x + 42, 128)], fill=col)
    line(d, [(415, 58), (920, 58)], fill=(150, 100, 66), width=4)
    # floor + rug
    d.rectangle([0, 830 * S, W, H], fill=(196, 130, 84))
    for x in range(0, 1024, 128):
        line(d, [(x, 830), (x - 60, 1024)], fill=(172, 108, 66), width=4)
    ell(d, (215, 880, 815, 995), fill=(206, 96, 80))
    ell(d, (265, 898, 765, 978), fill=(232, 140, 110))

    # ---- robot shadow
    ell(d, (330, 880, 700, 945), fill=(120, 70, 40, 90))

    # ---- arms raised holding board high above the head (behind board)
    line(d, [(405, 650), (298, 352)], fill=(88, 150, 150), width=42)
    line(d, [(625, 650), (738, 338)], fill=(88, 150, 150), width=42)
    ell(d, (270, 320, 328, 378), fill=(255, 214, 150), outline=(150, 100, 60), width=5 * S)
    ell(d, (710, 306, 768, 364), fill=(255, 214, 150), outline=(150, 100, 60), width=5 * S)

    # ---- body
    rr(d, (385, 585, 650, 885), 95, fill=(116, 190, 182), outline=(52, 110, 108), width=7 * S)
    # belly apron, flour dusted
    poly(d, [(445, 620), (592, 620), (625, 860), (412, 860)], fill=(255, 250, 238))
    line(d, [(445, 620), (412, 860)], fill=(215, 195, 170), width=5)
    line(d, [(592, 620), (625, 860)], fill=(215, 195, 170), width=5)
    rr(d, (478, 745, 560, 812), 16, outline=(215, 180, 150), width=5 * S)
    # feet
    ell(d, (398, 862, 500, 912), fill=(214, 96, 77))
    ell(d, (540, 862, 642, 912), fill=(214, 96, 77))

    # ---- head, clear below the board so the hopeful face reads at a glance
    rr(d, (340, 368, 695, 652), 120, fill=(240, 248, 246), outline=(52, 110, 108), width=8 * S)
    ell(d, (312, 478, 352, 558), fill=(240, 180, 84))
    ell(d, (683, 478, 723, 558), fill=(240, 180, 84))
    # face screen
    rr(d, (382, 410, 653, 612), 88, fill=(34, 62, 74))
    # glowing proud eye (left, open) + squinting eye (right, happy arc)
    ell(d, (428, 468, 494, 548), fill=(140, 240, 220))
    ell(d, (447, 482, 475, 518), fill=(255, 255, 255))
    d.arc([543 * S, 476 * S, 614 * S, 540 * S], start=200, end=340, fill=(140, 240, 220), width=14 * S)
    # tiny proud open smile
    d.arc([478 * S, 532 * S, 560 * S, 600 * S], start=15, end=165, fill=(255, 214, 150), width=11 * S)
    ell(d, (505, 572, 533, 594), fill=(240, 130, 140))
    # rosy cheeks
    ell(d, (400, 545, 452, 578), fill=(255, 150, 150, 170))
    ell(d, (586, 545, 638, 578), fill=(255, 150, 150, 170))

    # ---- board + lopsided loaf (the punchline, leaning right)
    board = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(board)
    rr(bd, (230, 308, 805, 350), 20, fill=(196, 140, 88), outline=(140, 92, 52), width=6 * S)
    # loaf body: big sagging blob, high left, drooping right tip sliding off
    loaf = [(298, 312), (308, 228), (378, 162), (488, 132), (602, 150),
            (700, 204), (770, 270), (760, 314), (695, 330), (362, 330)]
    poly(bd, loaf, fill=(222, 154, 82))
    ell(bd, (302, 142, 642, 332), fill=(232, 168, 96))
    poly(bd, [(602, 150), (700, 204), (770, 270), (760, 314), (642, 328), (612, 238)], fill=(214, 140, 74))
    # scoring slashes, pale and bold
    for x, y in [(398, 208), (490, 186), (578, 200)]:
        bd.arc([(x - 46) * S, (y - 22) * S, (x + 46) * S, (y + 38) * S],
               start=200, end=335, fill=(255, 230, 178), width=16 * S)
    # light flour dusting on loaf (not polka dots)
    for _ in range(46):
        x = random.gauss(500, 145); y = random.gauss(232, 48)
        r = random.uniform(2, 8)
        ell(bd, (x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(255, 250, 240, 110))
    img.paste(Image.alpha_composite(img.convert("RGBA"), board).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- flour everywhere: face, apron, floor, cloud puffs
    for _ in range(130):
        x = random.gauss(517, 165); y = random.gauss(500, 120)
        if 382 < x < 653 and 410 < y < 612:
            continue
        r = random.uniform(2, 10)
        ell(d, (x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(255, 255, 255, 190))
    for _ in range(90):
        x = random.gauss(517, 95); y = random.gauss(735, 105)
        r = random.uniform(2, 11)
        ell(d, (x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(255, 255, 255, 200))
    for cx, cy, cr in [(250, 360, 52), (795, 330, 44), (180, 520, 36), (845, 500, 40), (700, 180, 34)]:
        for _ in range(16):
            x = random.gauss(cx, cr * 0.55); y = random.gauss(cy, cr * 0.34)
            r = random.uniform(10, 30)
            ell(d, (x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(255, 252, 246, 105))
    for _ in range(70):
        x = random.gauss(517, 230); y = random.gauss(915, 32)
        r = random.uniform(3, 14)
        ell(d, (x - r, y - r * 0.45, x + r, y + r * 0.45), fill=(255, 250, 240, 170))
    # flour handprint on apron + nose dab
    ell(d, (505, 522, 530, 545), fill=(255, 255, 255, 220))
    # sparkles of pride
    for x, y, r in [(215, 235, 22), (825, 215, 26), (885, 620, 20), (150, 660, 18)]:
        poly(d, [(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y), (x + r * 0.28, y + r * 0.28),
                 (x, y + r), (x - r * 0.28, y + r * 0.28), (x - r, y), (x - r * 0.28, y - r * 0.28)],
             fill=(255, 205, 92))
    # little sign
    rr(d, (742, 742, 962, 830), 18, fill=(255, 250, 238), outline=(165, 102, 62), width=6 * S)
    d.text((852 * S, 770 * S), "1st loaf!", font=font(44), fill=(150, 80, 50), anchor="mm")
    d.text((852 * S, 808 * S), "(mostly)", font=font(28, bold=False), fill=(170, 120, 90), anchor="mm")

    img = img.resize((1024, 1024), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", "PNG", optimize=True)
    print("saved", os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
