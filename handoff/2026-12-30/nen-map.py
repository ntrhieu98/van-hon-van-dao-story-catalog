"""Ground of the hunting map: colour layout, window cutting, and joining each painted window without a visible seam.

  python3 handoff/2026-12-30/nen-map.py khoi       write khoi.png, lang.png and mau.png
  python3 handoff/2026-12-30/nen-map.py tong       match tong.png to the nine approved tiles, write tong-mau.png and toan.jpg
  python3 handoff/2026-12-30/nen-map.py cat 2 1    write o2-1.png, the 1280 px window to repaint
  python3 handoff/2026-12-30/nen-map.py noi 2 1    join net2-1.png, write nen/, mep/ and toan.jpg
  python3 handoff/2026-12-30/nen-map.py thu        self-check, needs only the approved tiles

datX-Y.txt (optional) swaps soil that ImageGen got wrong for soil cut from the approved tiles, then run noi again.
One line each, in pixels of the 1280 px window (oX-Y.png):
  dat 560 620 bac      replace the soil area holding this point; bac = blue north soil, giua = green middle soil,
                       duong = trail surface (cracked earth); it keeps the light and colour ImageGen gave the trail
  giu 236 655 64 48    keep this ellipse (centre, radii): a boulder standing on that soil

dem/ holds joined windows so a rerun only joins what changed; safe to delete.

The approved tiles are only read. Copies in nen/ change within 128 px (256 px at the map border) of a new tile.
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

TRIAL = Path(__file__).resolve().parents[2] / 'assets/imagegen/hieu-ung/ban-thu'
OUT, BASE = TRIAL / '30-map-san-2', TRIAL / '30-map-mau-7'
W, H, T, WIN = 8192, 5120, 1024, 1280
APPROVED = [(x, y) for x in range(3, 6) for y in range(3)]
np.seterr(all='ignore')  # numpy 2.0 on macOS raises false matmul warnings

def rgb(path, size=None):
    im = Image.open(path).convert('RGB')
    return im.resize(size, 1) if size and im.size != size else im

def curve(points, step=24):
    """Catmull-Rom through the points, so trails bend instead of turning at corners."""
    p = np.array([points[0], *points, points[-1]], float); out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        t = np.linspace(0, 1, max(2, int(np.hypot(*(c - b)) / step)))[:, None]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.concatenate(out)

# Numbers are spots in bo-cuc.json. Only one trail leaves the approved tiles: south, at x 4150.
TRAILS = [
    [(4096, 5120), 0, (3850, 4200), (3480, 3820), (3820, 3420), (4150, 3060)],
    [0, (3420, 4860), 19, (2330, 4640), 31, (1420, 4420), 1, (2080, 3640), 15, (3100, 3760), (3480, 3820)],
    [31, (1100, 4930), 18],
    [1, (900, 3990), 26, (300, 3250), 11, (1080, 2560), 21, (1880, 1960), 7],
    [15, (2480, 3000), (2860, 2380), (2700, 1880), 7],
    [0, (4720, 4860), 22, (5900, 4600), 32, (6980, 4880), 17, (7900, 4200), 29, (7480, 3340), 8, (7700, 2360), 13],
    [(3820, 3420), (4640, 3380), 16, (5900, 3960), 2, (6760, 3480), 34, (6900, 2820), 8],
    [34, (6330, 2640), 28],
    [7, (1960, 1130), 5, (980, 420), 20],
    [7, (2620, 1260), (2880, 930)],
    [5, (1840, 420), 33],
    [(6420, 830), 4, (7380, 700), 24],
]
RIVER = [(0, 1430), (1200, 1560), (2300, 1500), (3072, 1427), (6144, 1664), (7000, 1590), (8192, 1480)]

def khoi():
    spots = [(s['x'], s['y']) for s in json.loads((BASE / 'bo-cuc.json').read_text())['spots']]
    im = Image.new('RGB', (W, H), '#f9eee0'); d = ImageDraw.Draw(im)
    river = [tuple(p) for p in curve(RIVER)]
    edge = [tuple(p) for p in curve([(0, 3330), (1200, 3550), (2600, 3290), (3900, 3430), (5300, 3200), (7000, 3550), (W, 3420)])]
    d.polygon([(0, 0), (W, 0), *edge[::-1]], '#a2bbba')
    d.polygon([(0, 0), (W, 0), *river[::-1]], '#c7dbf3')
    for k, ids in enumerate(TRAILS):
        for i, (x, y) in enumerate(curve([spots[p] if isinstance(p, int) else p for p in ids])):
            # Slow wobble in place and width: 200 to 260 px, as asked for the approved tiles.
            x += 26 * np.sin(i / 11 + k); y += 26 * np.sin(i / 14 + 2 * k); r = 115 + 15 * np.sin(i / 9 + k)
            d.ellipse((x - r, y - r, x + r, y + r), '#91765e')
    for w, c in [(315, '#364456'), (205, '#39a4bc')]:
        for x, y in river: d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), c)
    for x, y in APPROVED: im.paste(rgb(BASE / f'nen/{x}-{y}.png'), (T * x, T * y))
    im.resize((1638, 1024), 1).save(OUT / 'khoi.png')
    s = rgb(TRIAL / '30-bai-san-2/scene/3.webp')
    s.resize((1664, 945), 1).save(OUT / 'lang.png'); s.crop((1680, 900, 3360, 1854)).save(OUT / 'mau.png')

def blur(a, r):
    pad = int(3 * r)
    k = np.exp(-np.arange(-pad, pad + 1) ** 2 / (2 * r * r)); k /= k.sum()
    for axis in (0, 1):
        w = [(0, 0)] * a.ndim; w[axis] = (pad, pad)
        a = np.apply_along_axis(np.convolve, axis, np.pad(a, w, mode='edge'), k, 'valid')
    return a

def shift(new, old, known, block=96, step=48, reach=14):
    """Smooth per-pixel (dy, dx) that lines `new` up with `old` where the canvas is painted."""
    g = [np.pad(a.mean(2), reach, mode='edge') for a in (new, old)]
    h, w = known.shape
    pts = []
    for y in range(0, h - block + 1, step):
        for x in range(0, w - block + 1, step):
            if not known[y:y + block, x:x + block].all(): continue
            t = g[1][y + reach:y + reach + block, x + reach:x + reach + block]
            t = t - t.mean(); best = None
            for dy in range(-reach, reach + 1):
                for dx in range(-reach, reach + 1):
                    s = g[0][y + reach + dy:y + reach + dy + block, x + reach + dx:x + reach + dx + block]
                    s = s - s.mean()
                    e = ((s - t) ** 2).mean() + .15 * (dy * dy + dx * dx)
                    if best is None or e < best[0]: best = (e, dy, dx)
            pts.append((y + block / 2, x + block / 2, best[1], best[2], t.std()))
    p = np.array(pts)
    # Coarse grid, distance-weighted: far from the overlap the shift settles to the median.
    gy, gx = np.mgrid[0:h:32, 0:w:32]
    d = (gy[..., None] - p[:, 0]) ** 2 + (gx[..., None] - p[:, 1]) ** 2
    wt = np.exp(-d / (2 * 60 ** 2)) * p[:, 4] + 1e-9
    near = np.exp(-d.min(2) / (2 * 160 ** 2))
    field = []
    for k in (2, 3):
        m = np.median(p[:, k])
        f = m + ((wt * p[:, k]).sum(2) / wt.sum(2) - m) * near
        field.append(np.asarray(Image.fromarray(f.astype('float32')).resize((w, h), Image.BICUBIC)))
    print('shift median', np.median(p[:, 2]), np.median(p[:, 3]), 'max', abs(p[:, 2:4]).max())
    return field

def sample(a, dy, dx):
    h, w = a.shape[:2]; y, x = np.mgrid[:h, :w]
    y = (y + dy).clip(0, h - 1.001); x = (x + dx).clip(0, w - 1.001)
    i, j = y.astype(int), x.astype(int); v, u = (y - i)[..., None], (x - j)[..., None]
    return (a[i, j] * (1 - v) + a[i + 1, j] * v) * (1 - u) + (a[i, j + 1] * (1 - v) + a[i + 1, j + 1] * v) * u

def recolour(new, old, known):
    """One affine colour change learnt on the overlap, then a soft local correction that fades out."""
    n, o = blur(new, 3), blur(old, 3)
    N = np.c_[n.reshape(-1, 3), np.full(n[..., 0].size, 255.)]; same = known
    for _ in range(3):
        X, Y = N[same.ravel()], o[same]
        keep = 30. * len(X)  # ridge toward "no change", so a poor overlap cannot swing the colours
        M = np.linalg.solve(X.T @ X + keep * np.eye(4), X.T @ Y + keep * np.eye(4)[:, :3])
        # Snow over soil is a different shape, not a colour error: learnt as colour, it fades the tile and spreads a white glow or grey smear.
        same = known & (abs(o - (N @ M).reshape(n.shape)).max(2) < 40)
    out = np.c_[new.reshape(-1, 3), np.full(new[..., 0].size, 255.)] @ M
    out = out.reshape(new.shape)
    m = same.astype(float)
    small = lambda a: np.stack([np.asarray(Image.fromarray(c.astype('float32')).resize((w // 8, h // 8), Image.BOX)) for c in np.moveaxis(a, 2, 0)], 2)
    h, w = known.shape
    diff = small((old - out) * m[..., None]); ms = small(m[..., None])
    sm = blur(ms, 7)
    corr = blur(diff, 7) / (sm + .02)
    # sm falls to 0 away from the overlap, so the correction fades by itself
    corr = np.stack([np.asarray(Image.fromarray(c.astype('float32')).resize((w, h), Image.BICUBIC)) for c in np.moveaxis(corr, 2, 0)], 2)
    return (out + corr).clip(0, 255)

def path(cost):
    """Cheapest top-to-bottom path through cost; True on the right of it."""
    d = cost.copy(); par = np.zeros(d.shape, int); w = d.shape[1]
    for i in range(1, len(d)):
        q = np.pad(d[i - 1], 1, constant_values=np.inf)
        s = np.stack([q[:-2], q[1:-1], q[2:]]); par[i] = s.argmin(0) - 1; d[i] += s.min(0)
    j = int(d[-1].argmin()); m = np.zeros(d.shape, bool)
    for i in reversed(range(len(d))):
        m[i, j:] = True; j += par[i, j]
    return m

SOIL = {'bac': ((3, 0), (4, 0), (5, 0)), 'giua': ((3, 2), (4, 2), (5, 2)), 'duong': ((3, 2), (4, 2), (5, 2))}

def snowy(a):
    b = blur(a, 1.2); blue = b[..., 2] - b[..., 0]
    lum = b.mean(2); near = blur((lum > 185).astype(float), 5) > .08  # grey shade counts only beside white snow
    return (b[..., 2] > 105) & (blue > 32) | (lum > 138) & near

def quilt(zone, seed, B=128, L=40):
    """1280 px of soil sewn from snow-free blocks of the approved tiles, cut where they differ least."""
    src = [np.array(rgb(BASE / f'nen/{x}-{y}.png'), float) for x, y in SOIL[zone]]; cands = []
    for k, a in enumerate(src):
        b = blur(a, 4)
        wide = blur(a, 20)
        warm = wide[..., 0] - wide[..., 2]
        bad = (b[..., 2] >= 165) | (b.mean(2) >= 175) | (warm < 14) if zone == 'duong' else (b[..., 2] >= 180) | (b.mean(2) >= 145) | (warm >= 18)
        bad |= blur(a, 7).mean(2) < 58  # the shaded face of a boulder
        s = np.pad(bad.astype(int).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        cands += [(k, y, x) for y in range(0, T - B, 12) for x in range(0, T - B, 12)
                  if s[y + B, x + B] - s[y, x + B] - s[y + B, x] + s[y, x] < B * B * .03]
    assert len(cands) > 50, f'{zone}: only {len(cands)} soil blocks'
    rng = np.random.default_rng(seed); st = B - L; n = -(-(WIN - L) // st)
    out = np.zeros((n * st + L,) * 2 + (3,)); used = []
    soft = lambda m: np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))[..., None] / 255.
    for y in range(0, n * st, st):
        # Sew a whole row first, then cut it onto the rows above in one go: cutting block by block left short upright steps.
        row = np.zeros((B, out.shape[1], 3))
        for x in range(0, n * st, st):
            err = []
            for k, v, u in cands:
                p = src[k][v:v + B, u:u + B]; e = 1.
                if x: e += ((p[::3, :L:3] - row[::3, x:x + L:3]) ** 2).mean()
                if y: e += ((p[:L:3, ::3] - out[y:y + L:3, x:x + B:3]) ** 2).mean()
                err.append(e * (1 + .6 * sum(k == i and abs(v - j) + abs(u - h) < 70 for i, j, h in used)))
            c = cands[rng.choice(np.argsort(err)[:4])]; used.append(c); k, v, u = c
            p = src[k][v:v + B, u:u + B]; m = np.ones((B, B), bool)
            if x: m[:, :L] = path(blur(((p - row[:, x:x + B]) ** 2).mean(2), 1)[:, :L])
            a = soft(m); row[:, x:x + B] = row[:, x:x + B] * (1 - a) + p * a
        m = np.ones(row.shape[:2], bool)
        if y: m[:L] = path(blur(((row[:L] - out[y:y + L]) ** 2).mean(2), 1).T).T
        a = soft(m); out[y:y + B] = out[y:y + B] * (1 - a) + row * a
    return out[:WIN, :WIN].round().clip(0, 255).astype('uint8')

def resoil(new, x, y):
    lines = [l.split() for l in (OUT / f'dat{x}-{y}.txt').read_text().splitlines() if l.strip()]
    snow = snowy(new)
    if any(l[-1] == 'duong' for l in lines):  # pale trail slabs beside snow are warm; ivory snow in the south is too, but brighter and wider
        b = blur(new, 1.2); snow &= (b[..., 0] - b[..., 2] < 6) | (b.mean(2) > 195) & (blur((b.mean(2) > 195).astype(float), 9) > .3)
    ground = (~snow).astype(float)
    # Trails are warm over a wide area, soil is neutral or cool.
    wide = blur(new * ground[..., None], 34) / (blur(ground, 34)[..., None] + 1e-3)
    cool = np.clip((14 - (wide[..., 0] - wide[..., 2])) / 6, 0, 1)
    shade = 1 - .9 * np.clip(blur(1 - ground, 7), 0, .5) * ground
    keep = Image.new('L', (WIN, WIN)); d = ImageDraw.Draw(keep)
    for cx, cy, rx, ry in [map(int, l[1:]) for l in lines if l[0] == 'giu']: d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), 255)
    out = new
    for zone in {l[3] for l in lines if l[0] == 'dat'}:
        area = Image.fromarray((ground * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
        for px, py in [(int(l[1]), int(l[2])) for l in lines if l[0] == 'dat' and l[3] == zone]:
            assert area.getpixel((px, py)), f'dat {px} {py} is on snow'
            ImageDraw.floodfill(area, (px, py), 128)
        cache = OUT / f'dat/{x}-{y}-{zone}.png'
        if not cache.exists():
            cache.parent.mkdir(exist_ok=True); Image.fromarray(quilt(zone, 10 * x + y)).save(cache)
        w = blur(((np.array(area) == 128) & (np.array(keep) == 0)).astype(float), 1.2) * (1 - cool if zone == 'duong' else cool)
        soil = np.array(rgb(cache), float)
        if zone == 'duong': soil += wide - blur(soil, 34)
        out = out * (1 - w[..., None]) + soil * shade[..., None] * w[..., None]
    return out

def join(new, old, known, sides, soil=None):
    """sides: overlap in px at each window edge that touches painted ground."""
    new = new.astype(float); old = old.astype(float)
    new = sample(new, *shift(new, old, known))
    new = recolour(new, old, known)
    if soil: new = soil(new)
    diff = blur(((new - old) ** 2).mean(2), 1.5) + 4
    use = np.ones(known.shape, bool)
    for s, lap in sides.items():
        t = {'trai': lambda a: a, 'phai': lambda a: a[:, ::-1], 'tren': lambda a: a.T, 'duoi': lambda a: a[::-1].T}[s]
        back = {'trai': lambda a: a, 'phai': lambda a: a[:, ::-1], 'tren': lambda a: a.T, 'duoi': lambda a: a.T[::-1]}[s]
        c = t(diff)[:, :lap].copy(); c[:, :10] = c[:, -10:] = 1e7
        m = np.ones(t(known).shape, bool); m[:, :lap] = path(c)
        use &= back(m)
    use |= ~known
    a = np.asarray(Image.fromarray((use * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6)))[..., None] / 255.
    a = np.where(known[..., None], a, 1)
    return (old * (1 - a) + new * a).round().clip(0, 255).astype('uint8')

def around(x, y):
    """Window origin, kept inside the map, and which edges of it can touch other tiles."""
    ox, oy = min(max(T * x - 128, 0), W - WIN), min(max(T * y - 128, 0), H - WIN)
    laps = {'trai': T * x - ox, 'phai': ox + WIN - T * (x + 1), 'tren': T * y - oy, 'duoi': oy + WIN - T * (y + 1)}
    return ox, oy, laps

def window(canvas, painted, x, y):
    ox, oy, laps = around(x, y)
    known = np.zeros((WIN, WIN), bool)
    for i, j in painted - {(x, y)}:
        known[max(T * j - oy, 0):max(T * (j + 1) - oy, 0), max(T * i - ox, 0):max(T * (i + 1) - ox, 0)] = True
    near = {'trai': (x - 1, y), 'phai': (x + 1, y), 'tren': (x, y - 1), 'duoi': (x, y + 1)}
    sides = {s: laps[s] for s, n in near.items() if n in painted}
    return ox, oy, known, sides, canvas[oy:oy + WIN, ox:ox + WIN]

def place(canvas, painted, x, y, new):
    ox, oy, known, sides, old = window(canvas, painted, x, y)
    assert sides, f'{x}-{y} touches no painted tile: paint outwards from the approved ones'
    dat = OUT / f'dat{x}-{y}.txt'
    key = hashlib.sha1(b''.join([Path(__file__).read_bytes(), new.tobytes(), old.tobytes(), known.tobytes(), dat.read_bytes() if dat.exists() else b'']))
    kept = OUT / f'dem/{x}-{y}-{key.hexdigest()[:12]}.png'
    if kept.exists(): out = np.array(rgb(kept))
    else:
        out = join(new, old, known, sides, (lambda a: resoil(a, x, y)) if dat.exists() else None)
        kept.parent.mkdir(parents=True, exist_ok=True)
        for f in kept.parent.glob(f'{x}-{y}-*.png'): f.unlink()
        Image.fromarray(out).save(kept)
    write = known.copy(); write[T * y - oy:T * (y + 1) - oy, T * x - ox:T * (x + 1) - ox] = True
    old[write] = out[write]; painted.add((x, y))
    return ox, oy, sides

def build():
    canvas = np.array(rgb(OUT / 'tong-mau.png', (W, H)))
    for x, y in APPROVED: canvas[T * y:T * (y + 1), T * x:T * (x + 1)] = rgb(BASE / f'nen/{x}-{y}.png')
    painted = set(APPROVED); order = OUT / 'thu-tu.txt'
    for line in order.read_text().split() if order.exists() else []:
        x, y = map(int, line.split('-'))
        ox, oy, sides = place(canvas, painted, x, y, np.array(rgb(OUT / f'net{x}-{y}.png', (WIN, WIN))))
    return canvas, painted

def save(canvas, painted):
    (OUT / 'nen').mkdir(exist_ok=True)
    for x, y in painted: Image.fromarray(canvas[T * y:T * (y + 1), T * x:T * (x + 1)]).save(OUT / f'nen/{x}-{y}.png')
    Image.fromarray(canvas).resize((1200, 750), 1).save(OUT / 'toan.jpg', quality=95)

def thu():
    """An approved tile, shifted 5 px and recoloured, must come back almost unchanged."""
    canvas = np.zeros((H, W, 3), 'uint8')
    for x, y in APPROVED: canvas[T * y:T * (y + 1), T * x:T * (x + 1)] = rgb(BASE / f'nen/{x}-{y}.png')
    want = canvas.copy(); ox, oy, _ = around(4, 1)
    fake = np.roll(want[oy:oy + WIN, ox:ox + WIN], (3, -5), (0, 1)) * [.8, .95, 1.1] + [20, 4, -8]
    canvas[T:2 * T, 4 * T:5 * T] = 0
    place(canvas, set(APPROVED) - {(4, 1)}, 4, 1, fake.clip(0, 255))
    off = abs(canvas.astype(int) - want)[T:2 * T, 4 * T:5 * T].mean()
    assert off < 5, off
    assert around(0, 4) == (0, H - WIN, {'trai': 0, 'phai': 256, 'tren': 256, 'duoi': 0})
    print('ok, mean difference', round(off, 2))

def main(cmd, *at):
    if cmd == 'thu': return thu()
    OUT.mkdir(exist_ok=True)
    if cmd == 'khoi': return khoi()
    if cmd == 'tong':
        # The painting does not line up with the tiles, so match mean and contrast, north and south of the river apart.
        t = T // 4; new = np.array(rgb(OUT / 'tong.png', (W // 4, H // 4)), float)
        old = np.concatenate([np.concatenate([np.array(rgb(BASE / f'nen/{x}-{y}.png', (t, t)), float) for x in range(3, 6)], 1) for y in range(3)])
        inset = new[:3 * t, 3 * t:6 * t]; y, x = np.mgrid[:H // 4, :W // 4]
        bank = np.interp(x[0] * 4, *zip(*RIVER)) / 4
        north = np.clip((bank - y) / 40 + .5, 0, 1); out = np.zeros_like(new)
        for weight in (north, 1 - north):
            m = weight[:3 * t, 3 * t:6 * t] > .99
            out += weight[..., None] * ((new - inset[m].mean(0)) * old[m].std(0) / inset[m].std(0) + old[m].mean(0))
        Image.fromarray(out.clip(0, 255).astype('uint8')).save(OUT / 'tong-mau.png')
        return save(*build())
    x, y = map(int, at)
    assert (x, y) not in APPROVED, 'approved tile'
    if cmd == 'cat':
        canvas, painted = build()
        ox, oy, _, sides, old = window(canvas, painted, x, y)
        assert sides, 'paint outwards from the approved tiles'
        return Image.fromarray(old).save(OUT / f'o{x}-{y}.png')
    assert cmd == 'noi', __doc__
    order = OUT / 'thu-tu.txt'; done = order.read_text().split() if order.exists() else []
    if f'{x}-{y}' not in done: order.write_text('\n'.join([*done, f'{x}-{y}']) + '\n')
    canvas, painted = build(); before = painted - {(x, y)}; save(canvas, painted)
    (OUT / 'mep').mkdir(exist_ok=True)
    for s, n in {'trai': (x - 1, y), 'phai': (x + 1, y), 'tren': (x, y - 1), 'duoi': (x, y + 1)}.items():
        if n not in before: continue
        cx, cy = T * x + (T if s == 'phai' else 0), T * y + (T if s == 'duoi' else 0)
        box = (cx - 300, T * y, cx + 300, T * (y + 1)) if s in ('trai', 'phai') else (T * x, cy - 300, T * (x + 1), cy + 300)
        Image.fromarray(canvas).crop(box).save(OUT / f'mep/{x}-{y}-{s}.png')

if __name__ == '__main__':
    main(*sys.argv[1:] or ['thu'])
