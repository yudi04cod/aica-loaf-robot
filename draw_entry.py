#!/usr/bin/env python3
"""Draw entry.png (1024x1024): a flour-dusted kitchen robot proudly
holding up a lopsided sourdough. Rendered at 2x and downscaled."""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = H = 1024 * S
img = Image.new("RGB", (W, H), (250, 228, 196))
d = ImageDraw.Draw(img, "RGBA")


def sc(box):
    return tuple(v * S for v in box)


def ell(box, **kw):
    d.ellipse(sc(box), **kw)


def rr(box, rad, **kw):
    d.rounded_rectangle(sc(box), radius=rad * S, **kw)


def line(pts, **kw):
    kw["width"] = kw.get("width", 1) * S
    d.line([(x * S, y * S) for x, y in pts], **kw)


def poly(pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


# --- warm kitchen wall gradient ---
top, bot = (252, 233, 205), (243, 196, 152)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
# subtle wall tiles
for x in range(0, 1025, 128):
    line([(x, 0), (x, 760)], fill=(255, 255, 255, 46), width=3)
for y in range(0, 761, 128):
    line([(0, y), (1024, y)], fill=(255, 255, 255, 46), width=3)

# --- window with morning light (top-left) ---
rr([64, 70, 330, 380], 26, fill=(255, 246, 214), outline=(176, 116, 72), width=10 * S)
ell([96, 104, 196, 204], fill=(255, 214, 110))                     # sun
poly([(64, 380), (180, 268), (262, 380)], fill=(214, 164, 110))    # hills
poly([(196, 380), (292, 292), (330, 380)], fill=(196, 144, 92))
line([(197, 70), (197, 380)], fill=(176, 116, 72), width=8)
line([(64, 225), (330, 225)], fill=(176, 116, 72), width=8)
poly([(330, 380), (760, 760), (430, 760)], fill=(255, 240, 190, 60))  # light spill

# --- shelf with jars (top-right) ---
rr([640, 196, 972, 222], 8, fill=(150, 96, 58))
for jx, jc, jh in [(672, (232, 150, 90), 92), (752, (170, 196, 150), 74), (828, (240, 200, 120), 100), (908, (206, 130, 110), 68)]:
    rr([jx, 196 - jh, jx + 54, 196], 12, fill=jc)
    rr([jx + 6, 196 - jh - 16, jx + 48, 196 - jh + 4], 6, fill=(120, 76, 46))
    ell([jx + 12, 196 - jh + 18, jx + 30, 196 - 24], fill=(255, 255, 255, 70))

# hanging lamp
line([(512, 0), (512, 66)], fill=(110, 72, 44), width=6)
poly([(452, 128), (572, 128), (534, 62), (490, 62)], fill=(214, 110, 80))
ell([478, 118, 546, 156], fill=(255, 224, 140))

# --- counter ---
d.rectangle(sc([0, 756, 1024, 1024]), fill=(168, 108, 66))
d.rectangle(sc([0, 756, 1024, 786]), fill=(196, 134, 84))
for x in range(40, 1024, 170):
    line([(x, 800), (x + 90, 800)], fill=(146, 92, 54), width=4)
    line([(x + 30, 920), (x + 150, 920)], fill=(146, 92, 54), width=4)

# soft shadow under robot
ell([300, 920, 740, 992], fill=(90, 52, 30, 90))

# --- flour sack, tipped, left of robot ---
poly([(120, 952), (150, 792), (262, 768), (300, 952)], fill=(226, 204, 168))
poly([(150, 792), (262, 768), (276, 830), (162, 852)], fill=(240, 222, 190))
ell([196, 838, 268, 906], fill=(255, 252, 244))                    # flour mound in sack mouth
poly([(268, 900), (392, 952), (268, 962)], fill=(255, 252, 244))  # spill
ell([300, 930, 420, 972], fill=(255, 252, 244))
for fx, fy, fr in [(330, 872, 16), (372, 906, 12), (300, 902, 10)]:
    ell([fx - fr, fy - fr, fx + fr, fy + fr], fill=(255, 255, 255, 190))

# --- robot body ---
rr([392, 560, 648, 950], 90, fill=(94, 170, 168))                  # torso
rr([392, 560, 648, 950], 90, outline=(58, 118, 118), width=6 * S)
ell([448, 600, 540, 880], fill=(255, 255, 255, 46))                # sheen
# apron
poly([(452, 612), (588, 612), (622, 930), (418, 930)], fill=(253, 248, 236))
line([(452, 612), (520, 560)], fill=(253, 248, 236), width=16)     # straps
line([(588, 612), (520, 560)], fill=(253, 248, 236), width=16)
rr([478, 792, 566, 876], 14, outline=(214, 196, 168), width=5 * S)  # pocket
line([(418, 930), (622, 930)], fill=(232, 150, 110), width=12)     # apron hem stripe
# flour smears on apron
for fx, fy, fr in [(492, 700, 26), (556, 756, 18), (470, 838, 15), (584, 664, 12)]:
    ell([fx - fr, fy - fr * 0.7, fx + fr, fy + fr * 0.7], fill=(243, 238, 226, 255))
# feet
rr([420, 936, 506, 978], 18, fill=(58, 118, 118))
rr([534, 936, 620, 978], 18, fill=(58, 118, 118))

# --- arms raised, holding the loaf overhead ---
line([(420, 640), (342, 398)], fill=(94, 170, 168), width=52)      # left arm
line([(620, 640), (688, 372)], fill=(94, 170, 168), width=52)      # right arm
ell([308, 352, 378, 422], fill=(58, 118, 118))                     # left hand
ell([652, 326, 724, 398], fill=(58, 118, 118))                     # right hand
for hx, hy in [(342, 380), (688, 356)]:                            # flour on hands
    ell([hx - 26, hy - 18, hx + 26, hy + 18], fill=(255, 255, 255, 200))

# --- head ---
rr([386, 300, 654, 580], 110, fill=(112, 190, 186))
rr([386, 300, 654, 580], 110, outline=(58, 118, 118), width=6 * S)
ell([352, 408, 398, 482], fill=(58, 118, 118))                     # ear caps
ell([642, 408, 688, 482], fill=(58, 118, 118))
line([(520, 300), (520, 238)], fill=(58, 118, 118), width=10)      # antenna
ell([496, 196, 544, 244], fill=(255, 196, 84))                     # antenna bulb
ell([508, 204, 528, 224], fill=(255, 236, 180))
# face screen
rr([424, 348, 616, 540], 84, fill=(38, 52, 66))
# eyes: left wide hopeful, right squinting proud (glowing)
ell([456, 412, 496, 464], fill=(140, 240, 220))
ell([468, 422, 484, 442], fill=(255, 255, 255))
d.arc(sc([534, 404, 590, 452]), start=15, end=165, fill=(140, 240, 220), width=13 * S)  # squint
# raised proud brow over squint
d.arc(sc([530, 386, 594, 424]), start=200, end=330, fill=(140, 240, 220), width=8 * S)
# small open hopeful smile
d.arc(sc([486, 462, 552, 522]), start=20, end=160, fill=(255, 214, 150), width=11 * S)
ell([508, 494, 530, 512], fill=(255, 150, 130))                    # tongue hint
# rosy cheeks
ell([438, 472, 482, 502], fill=(255, 150, 140, 170))
ell([560, 472, 604, 502], fill=(255, 150, 140, 170))
# flour dust all over the face/head
random.seed(7)
for _ in range(30):
    fx = random.uniform(400, 644)
    fy = random.uniform(308, 560)
    fr = random.uniform(4, 12)
    ell([fx - fr, fy - fr * 0.75, fx + fr, fy + fr * 0.75], fill=(255, 255, 255, random.randint(60, 150)))
ell([478, 320, 566, 356], fill=(255, 255, 255, 200))               # big dust cap on dome

# --- the lopsided sourdough, held high, sagging to the right ---
loaf = Image.new("RGBA", (470 * S, 300 * S), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
ld.ellipse([24 * S, 50 * S, 446 * S, 268 * S], fill=(206, 138, 72, 255))       # crust
ld.ellipse([58 * S, 70 * S, 396 * S, 210 * S], fill=(226, 164, 96, 255))       # golden top
ld.ellipse([302 * S, 158 * S, 458 * S, 288 * S], fill=(196, 126, 64, 255))     # sagging bulge
ld.ellipse([336 * S, 250 * S, 420 * S, 298 * S], fill=(186, 116, 58, 255))     # drip sag
for i, sx in enumerate([124, 200, 276]):                                        # scoring slashes
    ld.arc([sx * S, 80 * S, (sx + 92) * S, 160 * S], start=200, end=340,
           fill=(250, 226, 182, 255), width=17 * S)
random.seed(11)
for _ in range(60):                                                             # flour dusting
    fx = random.uniform(66, 404) * S
    fy = random.uniform(76, 196) * S
    fr = random.uniform(4, 15) * S
    ld.ellipse([fx - fr, fy - fr * 0.7, fx + fr, fy + fr * 0.7], fill=(255, 250, 238, random.randint(80, 190)))
loaf = loaf.rotate(-11, resample=Image.BICUBIC, expand=True)                    # tilt: sliding!
img.paste(loaf, (int(272 * S), int(34 * S)), loaf)
d = ImageDraw.Draw(img, "RGBA")
# fingertips gripping loaf underside
for fx, fy in [(342, 372), (688, 348)]:
    ell([fx - 30, fy - 22, fx + 30, fy + 22], fill=(58, 118, 118))
    ell([fx - 22, fy - 26, fx + 22, fy - 2], fill=(255, 255, 255, 190))

# --- bowl + rolling pin on counter right ---
poly([(764, 884), (940, 884), (908, 956), (796, 956)], fill=(214, 110, 80))
ell([764, 862, 940, 906], fill=(240, 222, 190))
ell([800, 866, 904, 900], fill=(255, 252, 244))
line([(716, 968), (884, 940)], fill=(196, 144, 92), width=30)
line([(700, 972), (724, 966)], fill=(150, 96, 58), width=16)
line([(880, 942), (906, 936)], fill=(150, 96, 58), width=16)

# flour specks drifting in the air
random.seed(23)
for _ in range(70):
    fx, fy = random.uniform(40, 990), random.uniform(60, 900)
    fr = random.uniform(2, 6)
    ell([fx - fr, fy - fr, fx + fr, fy + fr], fill=(255, 255, 255, random.randint(70, 170)))

# gentle vignette
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-W * 0.25, -H * 0.25, W * 1.25, H * 1.25], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(160 * S))
dark = Image.new("RGB", (W, H), (120, 70, 40))
img = Image.composite(img, dark, vig.point(lambda v: int(90 + v * 0.65)))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved", img.size)
