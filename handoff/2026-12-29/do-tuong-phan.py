# /// script
# dependencies = ["pillow", "numpy"]
# ///
"""How well a skill effect stands out: share of solid pixels, and share of the drawn shape that differs from the ground.

Run from the repo root: uv run handoff/2026-12-29/do-tuong-phan.py PREFIX...
PREFIX is what comes before the frame number, e.g. assets/imagegen/chieu/vong-nguyet- or a draft folder ending in /.
Each row is the mean of frames 3 to 5. `colour` counts Lab distance of 30 or more, `grey` a lightness difference of 15 or more.
"""
import sys
import numpy as np
from PIL import Image

GROUNDS = {'snow': (232, 238, 242), 'grass': (96, 120, 62), 'sand': (201, 160, 104), 'night': (24, 28, 48)}


def lab(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    xyz = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.9505, 1, 1.089]
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack((116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])), -1)


def measure(image):
    data = np.asarray(image.convert('RGBA')).astype(float)
    alpha = data[..., 3]
    drawn, row = alpha > 16, [100 * (alpha > 200).mean()]
    for ground in GROUNDS.values():
        a = alpha[drawn][:, None] / 255
        gap = lab(data[drawn][:, :3] * a + np.array(ground) * (1 - a)) - lab(ground)
        row += [100 * (np.linalg.norm(gap, axis=-1) >= 30).mean(), 100 * (abs(gap[:, 0]) >= 15).mean()]
    return row


if __name__ == '__main__':
    assert abs(lab((255, 255, 255))[0] - 100) < .1 and abs(lab((0, 0, 0))[0]) < .1
    print('solid | ' + ' | '.join(f'{g} colour/grey' for g in GROUNDS))
    for prefix in sys.argv[1:]:
        r = np.mean([measure(Image.open(f'{prefix}{i}.webp')) for i in (3, 4, 5)], axis=0)
        print(f'{r[0]:5.1f} | ' + ' | '.join(f'{r[k]:3.0f}/{r[k + 1]:3.0f}' for k in range(1, len(r), 2)), '|', prefix)
