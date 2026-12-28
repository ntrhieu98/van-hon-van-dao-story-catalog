# /// script
# dependencies = ["pillow", "numpy", "scipy"]
# ///
"""Export isolated review copies from the original Muse canvases."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

root = Path(__file__).resolve().parents[2] / "assets"
out = root / "imagegen/hieu-ung/lam-sach-1"
out.mkdir(exist_ok=True, parents=True)
# Half-open limits exclude adjacent cells while retaining smoke and small stones.
bounds = {
    "npc4-elder-2": (0, 0, 174, 220), "npc4-elder-5": (40, 0, 154, 170),
    "npc4-elder-6": (0, 0, 137, 168), "npc4-elder-10": (0, 0, 140, 170),
    "gate": (0, 22, 139, 150), "house": (0, 22, 139, 150),
    "lantern": (2, 26, 92, 149), "pavilion": (0, 20, 117, 150),
    "building2-10": (12, 0, 132, 145), "building2-12": (0, 0, 150, 140),
    "tree2-11": (12, 0, 138, 108), "tree2-14": (0, 30, 139, 145),
    "tree3-10": (0, 0, 143, 134), "prop2-2": (0, 0, 111, 150),
    "prop4-4": (0, 28, 113, 150), "prop4-6": (0, 16, 138, 143),
    "prop4-9": (24, 0, 138, 150), "prop4-13": (0, 0, 149, 150),
}
boards = [Image.new("RGB", (4*450, 5*250), bg) for bg in ("#152434", "#fff0da")]
log = ["name removed_pixels edge_pixels_adjusted"]
for i, (name, box) in enumerate(bounds.items()):
    folder = "characters" if name.startswith("npc") else "maps"
    original = Image.open(root / "muse/reference" / folder / (name+".webp")).convert("RGBA")
    data = np.array(original)
    x,y,w,h = box
    keep = np.zeros(data.shape[:2], bool)
    keep[y:h,x:w] = True
    if name == "prop4-6":
        keep[137:,23:34] = False
    if name == "prop4-9":
        keep[:40] = True
    visible = data[:,:,3] > 0
    data[~keep] = 0
    # Decontaminate only the outer rim. Preserve the incense smoke.
    r,g,b,a = data.astype(int).transpose(2,0,1)
    rim = (a>0) & ~ndimage.binary_erosion(a>0, iterations=2, border_value=1)
    spill = rim & (r>g+25) & (b>g+25)
    if name == "prop4-9":
        spill[:45] = False
    excess = np.minimum(r,b)-g-12
    for channel in (0,2):
        data[:,:,channel][spill] -= excess[spill].astype('uint8')
    im = Image.fromarray(data)
    path = out / (name+".webp")
    im.save(path, lossless=True)
    assert np.array_equal(np.asarray(Image.open(path))[:,:,3], np.where(keep, np.asarray(original)[:,:,3],0))
    log.append(f"{name} {(visible & ~keep).sum()} {spill.sum()}")
    for board in boards:
        u,v = (i%4)*450,(i//4)*250
        for j, tile in enumerate((original,im)):
            board.paste(tile,(u+225*j,v),tile)
        ImageDraw.Draw(board).text((u,v+225),name,fill="#a47c50")
for board,label in zip(boards,("toi","sang")):
    board.resize((5400,3750),Image.Resampling.NEAREST).save(out/f"{label}-3x.png")
boards[1].save(out/"so-sanh.png")
(out/"kiem-tra.txt").write_text("\n".join(log)+"\n")
