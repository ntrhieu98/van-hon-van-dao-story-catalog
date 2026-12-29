#!/usr/bin/env python3
"""Remove the grey haze ImageGen leaves around cut-out sprites.

Usage: python3 handoff/2026-12-30/khu-quang.py OUT_DIR SPRITE.png ...
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

# White fur, feathers and silk look like haze to the saturation test.
WHITE = {"boss-tien-chu", "hon-thu-hac", "hon-thu-ho-ly"}


def clean(image, white=False):
    a = np.array(image.convert("RGBA")).astype(float)
    rgb, alpha = a[..., :3], a[..., 3]
    if white:
        low, high = 150, 235
    else:
        saturation = (rgb.max(-1) - rgb.min(-1)) / np.maximum(rgb.max(-1), 1)
        glow = np.clip((saturation - 0.10) / 0.15, 0, 1)  # 0 = grey haze, 1 = coloured glow
        low, high = 225 - 115 * glow, 253 - 28 * glow
    a[..., 3] = np.clip((alpha - low) / (high - low), 0, 1) * 255
    return Image.fromarray(a.round().astype("uint8"))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name in map(Path, sys.argv[2:]):
        target = out / name.name
        if target.resolve() == name.resolve():
            sys.exit(f"refusing to overwrite {name}")
        clean(Image.open(name), name.stem in WHITE).save(target)
