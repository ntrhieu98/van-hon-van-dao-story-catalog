"""Compare hair and shoe tones of the action frames with the approved walk frames, and draw both side by side.
Run from the repo root: uv run --no-project --with pillow --with numpy python handoff/2026-12-27/so-voi-khung-di.py char|charf TRIAL_DIR OUT.png"""
import sys

import numpy as np
from PIL import Image

who, trial, out = sys.argv[1:]
names = [f'assets/imagegen/sheets/characters/frames/anim-{who}-right-{i}.png' for i in range(4)]
names += [f'{trial}/cast-{who}-{kind}-{i}.png' for kind in ('attack', 'cast') for i in range(4)]
sheet = Image.new('RGB', (len(names) * 420, 460), '#fff3de')
for i, name in enumerate(names):
    im = Image.open(name).convert('RGBA')
    a = np.asarray(im).astype(int)
    rows = np.flatnonzero(a[..., 3].max(1) > 80)
    top, bottom = rows[0], rows[-1]
    total, solid, y = a[..., :3].sum(2), a[..., 3] > 200, np.arange(len(a))[:, None]
    hair = a[solid & (y < top + (bottom - top) * .55) & (total > 100) & (total < 260) & (abs(a[..., 0] - a[..., 2]) < 70)]
    shoe = a[solid & (y >= bottom - int((bottom - top) * .07)) & (total > 110)]
    light, tall = solid & (total > 450), bottom - top
    pale = [np.median(a[light & (y > bottom - tall * low) & (y <= bottom - tall * high)][:, :3], 0) for low, high in ((.05, 0), (.17, .1))]
    print(f"{name.split('/')[-1]:26} hair {np.median(hair[:, :3], 0)} R-G {(hair[:, 0] - hair[:, 1]).mean():5.1f}"
          f" | shoe {np.median(shoe[:, :3], 0)} B-R {(shoe[:, 2] - shoe[:, 0]).mean():6.1f}"
          f" | shoe to shin {abs(pale[0] - pale[1]).sum():5.1f}")
    columns = np.flatnonzero(a[..., 3].max(0) > 80)
    middle = (columns[0] + columns[-1]) // 2
    tile = Image.new('RGBA', im.size, '#fff3de')
    tile.alpha_composite(im)
    left = middle - 105
    x0, x1 = max(0, left), min(im.width, left + 210)
    crop = tile.convert('RGB').crop((x0, max(0, bottom - 228), x1, bottom + 1))
    sheet.paste(crop.resize((crop.width * 2, crop.height * 2), 0), (i * 420 + (x0 - left) * 2, 458 - crop.height * 2))
sheet.save(out)
