"""Build assets/imagegen/mau/, the reference pictures agents attach when they draw.

  python3 tools/build-mau.py                                build everything
  python3 tools/build-mau.py overlay KHOP.csv OUT.png FRAME...   draw a joint table over finished frames

Sources stay where they are. nguon.csv says which file feeds which stable name; khung-xuong/*.csv holds the joints.
the-cam-3d.csv holds one 3D pose per hold; khung-xuong/cam-*.csv is generated from it, one row per view.
don-danh-3d.csv holds the key poses of a blow; dang3d.py turns them into khung-xuong/don-*.csv and van-cong.csv.
Needs Pillow.
"""
import csv
import math
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import dang3d

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / 'assets/imagegen'
MAU = ART / 'mau'
CELL = 444
RIGHT, LEFT, BODY, WEAPON = '#e8641b', '#2a7fcf', '#262a33', '#1f9d63'
# Degrees he turns on screen from facing the camera.
VIEWS = {'trai': -90, '34-trai': -45, 'truoc': 0, '34-phai': 45, 'phai': 90, 'sau': 180}
GAME_VIEWS = ('phai', 'truoc', 'sau')  # left is the mirror of right
PARTS = {
    'T-chan': ('T-hong', 'T-goi', 'T-co-chan', 'T-mui'), 'T-tay': ('T-vai', 'T-khuyu', 'T-co-tay'),
    'than': ('co', 'P-hong', 'T-hong'), 'dau': ('dau',),
    'P-chan': ('P-hong', 'P-goi', 'P-co-chan', 'P-mui'), 'vk-duoi': ('nam', 'duoi'), 'vk-mui': ('nam', 'dau-vk'),
    'P-tay': ('P-vai', 'P-khuyu', 'P-co-tay'),
}
SKILLS = {
    'kiem': 'luu-van-thu phong-hoi tat-phong-hoan thanh-phong-bat-tuyet thap-tam-kiem-anh',
    'dao': 'ban-nguyet cuong-lang-dot sa-bao-tram huyet-nham-luyen-the huyet-nguyet-duong-khong',
    'truong': 'lac-diep xuyen-huyet thanh-vu hoi-xuan-lien-cham bach-mach-quy-nguyen',
    'quyen': 'son-hoanh nham-tiet son-bang dinh-can that-thu-quy-nhat',
    'cung': 'linh-tien truy-hon-tien van-tien-te-phat phong-hanh-thuat xuyen-van-than-tien',
    'quat': 'loan-huyen doan-huyen khap-huyet-dieu luu-thuy vong-nguyet',
    'thuong': 'pha-giap-thu hoi-ma-thuong tuyet-lac-lien-thu thiet-bich-tran pha-quan-nhat-kich',
    'but': 'tinh-la thien-la-vong tu-mon huu-mon bat-mon-kim-toa',
}


def rows(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def point(row, name):
    x, y = row.get(name + '-x'), row.get(name + '-y')
    return (float(x), float(y)) if x and y else None


def project(pose, turn):
    """One 3D pose seen from one side: 2D joints, plus the drawing order from far to near."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    row, depth = {key: pose[key] for key in ('tay', 'ms') if key in pose}, {}
    for joint in {j for part in PARTS.values() for j in part}:
        if pose[joint + '-r'] != '':
            right, front, up = (float(pose[f'{joint}-{axis}']) for axis in 'rfu')
            row[joint + '-x'], row[joint + '-y'] = round(CELL / 2 - right * c + front * s), round(430 - up)
            depth[joint] = front * c + right * s
    near = {name: sum(depth[j] for j in part) / len(part) for name, part in PARTS.items() if part[-1] in depth}
    row['thu-tu'] = ' '.join(sorted(near, key=near.get))
    return row


def check_pose(pose):
    """A typo in one number shows up as a stretched limb or a weapon out of the hand."""
    def gap(a, b):
        return math.dist(*([float(pose[f'{j}-{axis}']) for axis in 'rfu'] for j in (a, b)))

    limits = [(f'{s}-{a}', f'{s}-{b}', low, high) for s in 'PT' for a, b, low, high in (
        ('vai', 'khuyu', 55, 65), ('khuyu', 'co-tay', 45, 55), ('hong', 'goi', 95, 120), ('goi', 'co-chan', 70, 90))]
    if pose['tay']:
        limits.append((pose['tay'] + '-co-tay', 'nam', 8, 20))
    for a, b, low, high in limits:
        assert low <= gap(a, b) <= high, f'{pose["vu-khi"]}: {a} to {b} is {gap(a, b):.0f}, expected {low} to {high}'


def skeleton(image, row, top=0, side=0):
    """Draw the parts from far to near; tables without an order use the one for facing right."""
    pen = ImageDraw.Draw(image)

    def limb(points, color, width):
        points = [(p[0] + side, p[1] + top) for p in points if p]
        if len(points) > 1:
            pen.line(points, color, width, joint='curve')
        r = width * .7
        for x, y in points:
            pen.ellipse((x - r, y - r, x + r, y + r), color)

    for part in (row.get('thu-tu') or ' '.join(PARTS)).split():
        points = [point(row, joint) for joint in PARTS[part]]
        if part == 'dau':
            x, y = points[0][0] + side, points[0][1]
            pen.ellipse((x - 26, y + top - 32, x + 26, y + top + 32), BODY)
        elif part == 'than':
            hips = [p for p in points[1:] if p]
            limb([points[0], tuple(sum(v) / len(hips) for v in zip(*hips))], BODY, 13)
        elif part.startswith('vk'):
            if all(points):
                limb(points, WEAPON, 6)
        else:
            if part[2:] == 'tay' and row.get('tay') == part[0]:
                points.append(point(row, 'nam'))
            limb(points, RIGHT if part[0] == 'P' else LEFT, 9 if part[2:] == 'tay' else 11)


def grid(cells, columns, background):
    width, height = max(c.width for c in cells), max(c.height for c in cells)
    sheet = Image.new('RGBA', (columns * width, -(-len(cells) // columns) * height), background)
    for i, cell in enumerate(cells):
        at = (i % columns * width + (width - cell.width) // 2, i // columns * height + (height - cell.height) // 2)
        sheet.alpha_composite(cell.convert('RGBA'), at)
    return sheet


def write_views(name, cells):
    views = [{'khung': label, **project(pose, VIEWS[view])} for label, pose, view in cells]
    first = [key for key in ('khung', 'ms', 'tay', 'thu-tu') if key in views[0]]
    names = first + sorted({key for view in views for key in view} - set(first))
    with open(MAU / f'khung-xuong/{name}.csv', 'w', encoding='utf-8', newline='') as f:
        table = csv.DictWriter(f, names, lineterminator='\n')
        table.writeheader()
        table.writerows(views)


def draw_skeleton(path):
    joints, cells = rows(path), []
    # Spears and staffs stick out above the cell: add room on top, the ground stays where the table says.
    tips = [p[1] for row in joints if 'thu-tu' in row for p in [point(row, 'dau-vk')] if p]
    top = max(0, 40 - int(min(tips, default=40)))
    ends = [p[0] for row in joints for p in [point(row, 'dau-vk'), point(row, 'duoi')] if p]
    # The holds keep the 444 cell; a blow gets the same extra room on both sides, so his centre stays the centre.
    side = 0 if path.stem[:4] not in ('don-', 'van-') else max(0, *(int(max(12 - x, x + 12 - CELL)) for x in ends or [0]))
    for row in joints:
        cell = Image.new('RGBA', (CELL + 2 * side, CELL + top), 'white')
        ImageDraw.Draw(cell).line((0, 430 + top, cell.width, 430 + top), '#c8c8c8', 2)
        skeleton(cell, row, top, side)
        label = f'{path.stem[4:]} {row["khung"]}' if path.stem.startswith(('cam-', 'don-')) else row['khung']
        ImageDraw.Draw(cell).text((12, 10), label, 'black', font_size=26)
        cells.append(cell)
    if 'ms' in joints[0]:  # one loop facing right, at the speed of the game
        loop = [cell.convert('P') for cell in cells[:6]]
        loop[0].save(path.with_suffix('.gif'), save_all=True, append_images=loop[1:], loop=0,
                     duration=[int(row['ms']) for row in joints[:6]])
    columns = len(VIEWS) if 'thu-tu' in joints[0] else min(4, len(cells))
    grid(cells, columns, 'white').convert('RGB').save(path.with_suffix('.png'))


def overlay(table, out, frames):
    joints = rows(table)
    assert len(joints) == len(frames), f'{len(joints)} rows in the table, {len(frames)} frames'
    cells = []
    for row, frame in zip(joints, frames):
        image = Image.open(frame).convert('RGBA')
        # Blows use a wider canvas than CELL; the table must already be in that canvas's coordinates.
        assert image.height >= CELL and image.width >= CELL, f'{frame}: {image.size}, smaller than {CELL} x {CELL}'
        cell = Image.new('RGBA', image.size, '#8a918a')
        cell.alpha_composite(image)
        marks = Image.new('RGBA', image.size)
        skeleton(marks, row)
        cells.append(Image.blend(cell, Image.alpha_composite(cell, marks), .6))
    grid(cells, 4, '#8a918a').convert('RGB').save(out)


def build():
    missing = []
    for row in rows(MAU / 'nguon.csv'):
        target = MAU / row['ten']
        found = sorted(ART.glob(row['nguon']))
        if not found:
            missing.append(row['nguon'])
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if len(found) == 1:
            shutil.copyfile(found[0], target)
        else:
            grid([Image.open(f) for f in found], 4, (0, 0, 0, 0)).save(target)
    holds = {pose['vu-khi']: pose for pose in rows(MAU / 'the-cam-3d.csv')}
    for name, pose in holds.items():
        check_pose(pose)
        write_views(f'cam-{name}', [(view, pose, view) for view in VIEWS])
    keys = {}
    for row in rows(MAU / 'don-danh-3d.csv'):
        keys.setdefault(row['vu-khi'], {})[row['dang']] = dang3d.controls(row)
    for name, poses in keys.items():
        start = dang3d.rest(holds.get(name + '-ha', holds[name]))  # a sabre strikes from the lowered hold
        frames = dang3d.blow(start, poses, name)
        write_views(f'don-{name}', [(f'{view} {i}', pose, view) for view in GAME_VIEWS for i, pose in enumerate(frames)])
    write_views('van-cong', [(f'{name} {view}', dang3d.solve(poses['van-cong'], name, name + ' van-cong'), view)
                             for name, poses in keys.items() for view in GAME_VIEWS])
    for path in sorted((MAU / 'khung-xuong').glob('*.csv')):
        draw_skeleton(path)
    pictures = [Image.open(MAU / f'khung-xuong/cam-{name}.png') for name in SKILLS]
    grid([h.resize((h.width // 2, h.height // 2)) for h in pictures], 1, 'white').convert('RGB').save(MAU / 'the-cam/tam-he.png')
    (MAU / 'vfx').mkdir(exist_ok=True)
    for name, skills in SKILLS.items():
        frames = [ART / f'chieu/{skill}-{i}.webp' for skill in skills.split() for i in range(8)]
        cells = [Image.open(f).convert('RGBA').resize((192, 192)) for f in frames]
        grid(cells, 8, '#25272e').convert('RGB').save(MAU / f'vfx/he-{name}.png')
    print(f'built {len(list(MAU.rglob("*.png")))} pictures in {MAU.relative_to(ROOT)}')
    if missing:
        sys.exit('missing sources, the old copies were kept:\n' + '\n'.join(missing))


if __name__ == '__main__':
    if len(sys.argv) > 4 and sys.argv[1] == 'overlay':
        overlay(Path(sys.argv[2]), sys.argv[3], sys.argv[4:])
    elif len(sys.argv) == 1:
        build()
    else:
        sys.exit(__doc__)
