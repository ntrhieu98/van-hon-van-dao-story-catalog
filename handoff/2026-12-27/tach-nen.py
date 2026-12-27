# /// script
# dependencies = ["pillow", "numpy"]
# ///
"""Cut a spell effect out of its black background without a dirty rim on snow.

Dim light keeps a low alpha and a bright colour, painted strokes (brightness above HIGH) stay solid.
The old gain of 3.2 for every pixel turned glow into black smoke on light ground.

tint() runs before cut(): ImageGen paints white stars and steel, whose dim edges turn grey on snow.

Copy the functions into the frame script. Self-check: uv run handoff/2026-12-27/tach-nen.py
"""
import numpy as np
from PIL import Image

LOW, HIGH = 60, 130


def tint(picture, hue):
    """Give dim neutral pixels the element colour, e.g. (.35, .8, .9) for ice. White cores stay white."""
    data = np.asarray(picture.convert('RGB')).astype(float)
    light = data.max(axis=2)
    neutral = np.clip((.3 - (light - data.min(axis=2)) / np.maximum(1, light)) / .15, 0, 1)
    k = (neutral * np.clip((250 - light) / 40, 0, 1))[..., None]
    return Image.fromarray((data * (1 - k) + light[..., None] * np.array(hue) * k).round().astype('uint8'))


def cut(picture):
    data = np.asarray(picture.convert('RGB')).astype(float)
    light = data.max(axis=2)
    t = np.clip((light - LOW) / (HIGH - LOW), 0, 1)
    alpha = np.clip((light - 7) * (1 + 2.2 * t * t * (3 - 2 * t)), 0, 255)
    colour = np.clip(data * (255 / np.maximum(1, alpha))[..., None], 0, 255)
    return Image.fromarray(np.dstack((colour, alpha)).round().astype('uint8'), 'RGBA')


if __name__ == '__main__':
    glow, stroke, black = cut(Image.fromarray(np.array([[[40, 30, 10], [160, 30, 10], [0, 0, 0]]], 'uint8'))).getdata()
    assert glow[3] < 40 and glow[0] == 255, glow      # dim light: almost clear, bright colour
    assert stroke[3] == 255 and stroke[0] == 160, stroke  # paint: solid, colour unchanged
    assert black[3] == 0, black
    grey, white, red = tint(Image.fromarray(np.array([[[150, 150, 150], [255, 255, 255], [160, 30, 10]]], 'uint8')), (.35, .8, .9)).getdata()
    assert grey == (52, 120, 135), grey               # dim neutral: element colour
    assert white == (255, 255, 255) and red == (160, 30, 10), (white, red)  # core and paint: unchanged
    print('ok')
