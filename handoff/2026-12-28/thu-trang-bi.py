"""Put the game's equipment on the V4 standing and seated male, by the rules of the game (src/client/wardrobe.ts, dressing.ts).

Usage: python3 handoff/2026-12-28/thu-trang-bi.py POSE_FOLDER GAME_REPO OUT_FOLDER
Needs Pillow. Writes vu-khi.png and thoi-trang.png. Other poses: POSE_FOLDER/vi-tri.csv with the columns file,x,y,side,lean,head,
one line per 360 px picture, measured on it. See POSES for what they mean.
"""
import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw

POSE_DIR, GAME, OUT = map(Path, sys.argv[1:4])
ART = GAME / 'src/client'
UP = 3  # work larger, so turned pieces stay clean
GROWTH = 268 / 240  # drawn height of the V4 figure in its 360 frame / of the V3 figure in its 180 x 246 frame
MAP = 0.34 / GROWTH  # frame pixels to map pixels
# picture: middle of the right palm, side the weapon leans to (-1 left), extra lean, how far the head is below the standing one.
# The game leans 14 to the right; on this pose, with the arm further back, that lays the weapon across the face.
POSES = {
    'dung/down-360.png': ((145, 206), -1, 0, 0),
    'dung/right-360.png': ((147, 203), 1, -19, 0),
    'ha-nguoi/down-360.png': ((131, 235), -1, 0, 39),
    'thien/down-360.png': ((134, 263), -1, 0, 73),
}
if (POSE_DIR / 'vi-tri.csv').exists():
    with open(POSE_DIR / 'vi-tri.csv', newline='') as lines:
        POSES = {r['file']: ((int(r['x']), int(r['y'])), int(r['side']), int(r['lean']), int(r['head'])) for r in csv.DictReader(lines)}
OLD = {'char-down-1': ((56, 139), -1, 0), 'char-right-1': ((111, 144), 1, 14)}
HELD = {'kiem': (.5, .84, 14), 'dao': (.46, .84, 14), 'thuong': (.5, .56, 5), 'truong': (.53, .56, 5), 'cung': (.3, .5, 6), 'quat': (.8, .58, 0), 'but': (.5, .72, 14)}


def turned(img, size, at, pivot, zoom, angle, flip=False):
    """The picture on an empty canvas: its pivot (fractions) at `at`, turned clockwise like a browser canvas."""
    img = img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
    px, py = (1 - pivot[0] if flip else pivot[0]) * img.width * zoom, pivot[1] * img.height * zoom
    img = img.resize((round(img.width * zoom), round(img.height * zoom)), Image.LANCZOS)
    out = Image.new('RGBA', size)
    out.paste(img, (round(at[0] - px), round(at[1] - py)))
    return out.rotate(-angle, Image.BICUBIC, center=at)


def skin_near(body, at, reach):
    """The fingers, laid over the grip again: skin colours of design/tach-lop.py inside the circle of dressing.ts."""
    part, seen = Image.new('RGBA', body.size), body.load()
    put = part.load()
    for y in range(int(at[1] - reach), int(at[1] + reach) + 1):
        for x in range(int(at[0] - reach), int(at[0] + reach) + 1):
            r, g, b, a = seen[x, y]
            if a and (x - at[0]) ** 2 + (y - at[1]) ** 2 <= reach ** 2 and r > 90 and .19 < (r - b) / r < .75 and .06 < (r - g) / r < .6:
                put[x, y] = r, g, b, a
    return part


def wield(body, name, fist, side, lean, growth):
    gx, gy, tilt = HELD[name]
    at = fist[0] * UP, fist[1] * UP
    art = Image.open(ART / f'trang-suc/binh-khi/{name}.webp').convert('RGBA')
    out = Image.alpha_composite(body, turned(art, body.size, at, (gx, gy), UP * growth, (tilt + lean) * side, side < 0))
    return Image.alpha_composite(out, skin_near(body, at, 14 * UP * growth))


def load(path):
    img = Image.open(path).convert('RGBA')
    return img.resize((img.width * UP, img.height * UP), Image.LANCZOS)


def old_figure(name):
    """The V3 frame on a 360 canvas with the same soles; the scale stays that of V3 until it is shown."""
    img, canvas = Image.open(ART / f'son-thon/{name}.png').convert('RGBA'), Image.new('RGBA', (360, 360))
    canvas.paste(img, (90, 69))
    return canvas.resize((360 * UP, 360 * UP), Image.LANCZOS)


def board(rows, cols, cells, name):
    wide, high = 300, 330
    out = Image.new('RGB', (150 + wide * len(cols), 26 + high * len(rows)), '#8ea696')
    pen = ImageDraw.Draw(out)
    for i, col in enumerate(cols):
        pen.text((155 + i * wide, 6), col, fill='black')
    for j, row in enumerate(rows):
        pen.text((6, 40 + j * high), row, fill='black')
        for i in range(len(cols)):
            fig = cells[j][i]
            big = fig.resize((360, 360), Image.LANCZOS).crop((40, 0, 320, 330))
            out.paste(big, (150 + i * wide, 26 + j * high), big)
            side = round(360 * MAP)
            small = fig.resize((side, side), Image.LANCZOS)
            out.paste(small, (150 + i * wide + 205, 26 + j * high + 230), small)
    out.save(OUT / name)


def fashion(body, side_view, drop, fist_side):
    """Six looks: a back weapon three times, the crown, wings, ring with treasure."""
    size, centre = body.size, (180 * UP, (315 - 42 / MAP + drop * .5) * UP)
    piece = lambda key: Image.open(next(p for p in (ART / f'{key}.webp', GAME / f'public/assets/{key}.webp', GAME / f'public/assets/{key}.png', ART / f'icon/{key}.webp') if p.exists())).convert('RGBA')
    spot = lambda x, y: ((180 + (x * 180 - 90) * GROWTH) * UP, (315 - (246 - y * 246) * GROWTH + drop) * UP)
    looks = []
    for key in ('trang-suc/bach-ngoc-kiem', 'weapon3-2', 'weapon2-4'):
        art = piece(key)
        x, y, angle, flip = (.48, .44, -8, True) if side_view else (.54, .4, 0, False)
        back = turned(art, size, spot(x, y), (.5, .5), .74 * 246 * GROWTH * UP / art.height, angle, flip)
        looks.append(Image.alpha_composite(back, body))
    art = piece('trang-suc/ngoc-quan')
    looks.append(Image.alpha_composite(body, turned(art, size, spot(.5 if side_view else .49, .06 if side_view else .055), (.5, .5), .12 * 246 * GROWTH * UP / art.height, 0, side_view)))
    back = Image.new('RGBA', size)
    for hand, x, y, h, angle in ([(-1, -4, -8, 38, -26), (-1, -7, -8, 32, -48)] if side_view else [(-1, -5, -7, 44, 0), (1, 5, -7, 44, 0)]):
        art = piece('trang-suc/canh-phai' if hand > 0 else 'trang-suc/canh-trai')
        at = centre[0] + x / MAP * UP, centre[1] + y / MAP * UP
        back = Image.alpha_composite(back, turned(art, size, at, (0 if hand > 0 else 1, .72), h / MAP * UP / art.height, angle))
    looks.append(Image.alpha_composite(back, body))
    ring, orb = piece('trang-suc/phap-tran'), piece('trang-suc/linh-chau')
    ground = turned(ring, size, (180 * UP, (315 - 26 / MAP) * UP), (.5, 0), 88 / MAP * UP / ring.width, 0)
    dressed = Image.alpha_composite(ground, body)
    looks.append(Image.alpha_composite(dressed, turned(orb, size, (centre[0] - 36 * fist_side / MAP * UP, centre[1] - 22 / MAP * UP), (.5, .5), 17 / MAP * UP / orb.height, 0)))
    return looks


OUT.mkdir(parents=True, exist_ok=True)
rows, cells = [], []
for name, (fist, side, lean) in OLD.items():
    body = old_figure(name)
    rows.append('V3 ' + name)
    cells.append([wield(body, w, (fist[0] + 90, fist[1] + 69), side, lean, 1) for w in HELD])
worn = []
for name, (fist, side, lean, drop) in POSES.items():
    body = load(POSE_DIR / name)
    rows.append('V4 ' + name)
    cells.append([wield(body, w, fist, side, lean, GROWTH) for w in HELD])
    worn.append(fashion(body, side > 0, drop, side))
board(rows, list(HELD), cells, 'vu-khi.png')
board(rows[2:], ['bach-ngoc-kiem', 'lam-tinh-thuong', 'dao-hoa-cung', 'ngoc-quan', 'canh', 'phap-tran + linh-chau'], worn, 'thoi-trang.png')
