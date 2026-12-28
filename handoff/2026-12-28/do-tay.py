"""Compare the walk arm layers with the approved standing arm: colour, outline, sleeve width, hand size.

Usage: python3 do-tay.py TRIAL_DIR        right arm, TRIAL_DIR/{right,down}/lop/arm-0..7.png
       python3 do-tay.py TRIAL_DIR trai   left arm, .../lop/arm-trai-0..7.png
The front view of the left arm is compared mirrored; in side view it is the far arm, 8% darker.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image

TRIALS = Path(__file__).resolve().parents[2] / "assets/imagegen/sheets/characters/ban-thu"
JOINTS = TRIALS / "v4-nam-di-8/claude/tay/tay.csv"
LEFT_JOINTS = TRIALS / "v4-nam-di-11/claude/tay-trai/tay-trai.csv"
# Forearm direction of the standing arm, read off the approved layers.
IDLE_FOREARM = {"right": (-0.36, 0.93), "down": (-0.17, 0.98)}


def measure(path, forearm, mirror=False):
    a = np.array(Image.open(path).convert("RGBA")).astype(int)
    if mirror:
        a, forearm = a[:, ::-1], (-forearm[0], forearm[1])
    r, g, b, alpha = a.transpose(2, 0, 1)
    luma = (30 * r + 59 * g + 11 * b) // 100
    solid = alpha > 200
    skin = solid & (r > 170) & (r - b > 45) & (r - g > 18) & (g > 90)
    cloth = solid & (r > 200) & (g > 185) & (r - b < 45)
    # Darkest pixel in the outer 7 px of the sleeve, per row, below the shoulder.
    edge = []
    for y in range(430, 550):
        xs = np.flatnonzero(solid[y])
        if len(xs):
            edge.append(luma[y, xs[0]:xs[0] + 7].min())
    # Widest slice of the sleeve across the forearm.
    d = np.array(forearm, float)
    d /= np.hypot(*d)
    ys, xs = np.nonzero(solid & ~skin & (np.arange(a.shape[0])[:, None] > 500))
    along = np.round(xs * d[0] + ys * d[1]).astype(int)
    across = xs * d[1] - ys * d[0]
    width = max(np.ptp(across[along == k]) for k in np.unique(along))
    return np.median(a[skin][:, :3], 0), np.median(a[cloth][:, :3], 0), np.median(edge), width, skin.sum()


def main(root, left=False):
    rows = {(r["huong"], int(r["khung"])): r for r in csv.DictReader(open(LEFT_JOINTS if left else JOINTS))}
    failed = 0
    for side in ("right", "down"):
        ref = measure(TRIALS / f"v4-nam-mem-4/dung/lop/{side}-tay-phai.png", IDLE_FOREARM[side])
        if left and side == "right":
            ref = (ref[0] * .92, ref[1] * .92, *ref[2:])
        print(f"{side} idle   skin {ref[0]} cloth {ref[1]} edge {ref[2]:.0f} cuff {ref[3]:.0f} hand {ref[4]}")
        for i in range(8):
            row = rows[side, i]
            forearm = [float(row[f"co-tay-{k}"]) - float(row[f"khuyu-{k}"]) for k in "xy"]
            m = measure(Path(root) / side / f"lop/arm-{'trai-' if left else ''}{i}.png", forearm, left and side == "down")
            skin, cloth = (abs(m[k] - ref[k]).max() for k in (0, 1))
            cuff, hand = m[3] / ref[3], m[4] / ref[4]
            bad = [name for name, wrong in (
                ("skin", skin > 6), ("cloth", cloth > 4), ("edge", abs(m[2] - ref[2]) > 15),
                ("cuff", not .9 <= cuff <= 1.1), ("hand", not .8 <= hand <= 1.25)) if wrong]
            failed += bool(bad)
            print(f"{side} {i} skin {skin:4.0f} cloth {cloth:4.0f} edge {m[2]:4.0f} cuff {cuff:.2f} hand {hand:.2f}",
                  "BAD " + " ".join(bad) if bad else "ok")
    return failed


if __name__ == "__main__":
    sys.exit(bool(main(sys.argv[1], sys.argv[2:] == ["trai"])))
