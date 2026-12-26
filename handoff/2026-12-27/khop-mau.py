"""Match the tone of a redrawn frame to reference frames: one curve per colour channel, applied to the whole figure.
Run from the repo root: uv run --no-project --with pillow --with numpy python handoff/2026-12-27/khop-mau.py FRAME OUT REFERENCE..."""
import sys

import numpy as np
from PIL import Image


def match(im, references):
    out = np.asarray(im.convert('RGBA')).copy()
    pixels = [np.asarray(r.convert('RGBA')) for r in references]
    target = np.concatenate([p[p[..., 3] > 200][:, :3] for p in pixels])
    solid, steps = out[..., 3] > 200, range(0, 101, 5)
    for c in range(3):
        source = np.percentile(out[solid][:, c], steps) + np.arange(21) * 1e-3  # np.interp needs rising values
        out[..., c] = np.interp(out[..., c], source, np.percentile(target[:, c], steps))
    return Image.fromarray(out)


ramp = Image.fromarray(np.dstack([np.tile(np.arange(100, dtype='uint8'), (4, 1))] * 3 + [np.full((4, 100), 255, 'uint8')]))
assert abs(int(np.asarray(match(ramp, [ramp.point(lambda v: min(255, v * 2))]))[0, 50, 0]) - 100) <= 2

if __name__ == '__main__':
    frame, out, *references = sys.argv[1:]
    match(Image.open(frame), [Image.open(r) for r in references]).save(out)
