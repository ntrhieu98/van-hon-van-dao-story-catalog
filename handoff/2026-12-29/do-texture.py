# /// script
# dependencies = ["pillow", "numpy"]
# ///
"""Cloth texture that survives at game size: uv run do-texture.py FIGURE.png ... (B6 figure, 900x1240 or 900x1120).

Shrinks the 1000 px figure to 90 px and prints, per area, the mean brightness and how far apart
the bright and dark folds are (90th minus 10th percentile). Flat cloth gives a small spread.
"""
import sys
import numpy as np
from PIL import Image

AREAS = {'nguc': (450, 450, 600, 590), 'quan': (430, 770, 650, 1000), 'giay': (380, 1020, 650, 1200), 'toc': (620, 320, 760, 560)}
S = .09

for path in sys.argv[1:]:
    img = Image.open(path).convert('RGBA')
    assert img.size in ((900, 1240), (900, 1120)), f'{path}: {img.size}'
    up = 1240 - img.height  # the older frame has 120 fewer rows on top
    a = np.asarray(img.resize((round(img.width * S), round(img.height * S)), Image.BOX), float)
    light = a[..., :3] @ [.299, .587, .114]
    out = []
    for name, (x0, y0, x1, y1) in AREAS.items():
        box = np.s_[round((y0 - up) * S):round((y1 - up) * S), round(x0 * S):round(x1 * S)]
        v = light[box][a[..., 3][box] > 230]
        out.append(f'{name} sang {v.mean():.0f} chenh {np.percentile(v, 90) - np.percentile(v, 10):.0f}')
    print(path.split('/')[-2], '|', ' | '.join(out))
