"""Compare redrawn walk frames 0 and 2 with frames 1 and 3 of the same row: height and tone of the upper body.
Run from the repo root: uv run --no-project --with pillow --with numpy python handoff/2026-12-27/do-lech-khung.py FRAMES_DIR...
Tone is the mean brightness of the top 45% of the figure (hair, face, torso), as % of frames 1 and 3.
The ground line is not checked: the game's design/dong-atlas.py puts the feet of every frame on the bottom edge."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def measure(im):
    a = np.asarray(im.convert('RGBA')).astype(float)
    rows = np.nonzero((a[..., 3] > 128).any(1))[0]
    height = rows[-1] - rows[0] + 1
    upper = a[rows[0]:rows[0] + int(height * .45)]
    return height, (upper[..., :3] @ [.3, .59, .11])[upper[..., 3] > 200].mean()


assert measure(Image.new('RGBA', (9, 20), (50, 50, 50, 255)))[0] == 20

for folder in map(Path, sys.argv[1:]):
    for row in ('down', 'left', 'right', 'up'):
        frames = [measure(Image.open(next(folder.glob(f'anim-*-{row}-{i}.png')))) for i in range(4)]
        height, tone = np.mean([frames[1], frames[3]], 0)
        print(folder.parent, row, *(f'{i}: {frames[i][0] - height:+.0f} px, tone {frames[i][1] / tone:.0%}' for i in (0, 2)))
