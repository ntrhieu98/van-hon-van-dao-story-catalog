# /// script
# dependencies = ["pillow", "numpy", "scipy"]
# ///
"""Check trial outputs only. Run with uv run kiem-thu-v4.py FOLDER ..."""
from pathlib import Path
import sys
from PIL import Image, ImageSequence
import numpy as np
from scipy import ndimage

def inspect(folder):
    player = (folder / "walk-0.png").is_file()
    frames = ([f"idle-{i}" for i in range(4)] + [f"walk-{i}" for i in range(8)]
              if player else "idle run windup attack hurt down".split())
    clips = ["preview-1", "preview-4"] if player else ["move", "attack", "down"]
    assert (folder / "prompt.txt").read_text().strip(), folder
    print(folder)
    for frame in frames:
        with Image.open(folder / (frame + ".png")) as im:
            a = np.asarray(im.getchannel("A"))
            assert a.min() == 0 and a.max() == 255, frame
            if player:
                assert im.size == (120, 120), im.size
            labels, n = ndimage.label(a > 0, np.ones((3, 3)))
            sizes = np.bincount(labels.ravel())[1:]
            print(frame, im.size, "detached pixels", int(sizes.sum()-sizes.max()),
                  "min visible alpha", int(a[a>0].min()))
    with Image.open(folder / "sheet.png") as sheet:
        sheet.verify()
    for clip in clips:
        with Image.open(folder / (clip + ".gif")) as im:
            timing = []
            for frame in ImageSequence.Iterator(im):
                frame.load()
                timing.append(frame.info["duration"])
            print(clip, im.size, len(timing), sum(timing), "ms")
            assert len(timing) >= 2 and min(timing) > 0

if __name__ == "__main__":
    for path in sys.argv[1:]:
        inspect(Path(path))
