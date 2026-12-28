"""Flag idle or walk frames where a detail turns blurry compared with the first frame.

Usage: python3 handoff/2026-12-28/do-do-net.py X0,Y0,X1,Y1 FRAME.png...
Pick a box that holds the same detail in every frame. Needs Pillow and numpy.
A box around hair or a fold also changes when the shape changes, so check it by eye.
"""
import sys

import numpy as np
from PIL import Image

MAX_LOSS = 12  # percent; a warp done at 3x size loses at most 9 on the sleeve trim


def detail(path, box):
    image = Image.open(path).convert('RGBA')
    flat = Image.new('RGBA', image.size, '#77838a')
    flat.alpha_composite(image)
    gray = np.array(flat.convert('RGB').crop(box), float).mean(2)
    return abs(np.diff(gray, axis=0)).mean() + abs(np.diff(gray, axis=1)).mean()


if len(sys.argv) < 4:
    sys.exit(__doc__)
box = tuple(int(n) for n in sys.argv[1].split(','))
first = detail(sys.argv[2], box)
bad = 0
for path in sys.argv[2:]:
    change = 100 * (detail(path, box) / first - 1)
    bad += change < -MAX_LOSS
    print(f'{"FAIL" if change < -MAX_LOSS else "ok  "} {change:+5.1f}%  {path}')
sys.exit(int(bad > 0))
