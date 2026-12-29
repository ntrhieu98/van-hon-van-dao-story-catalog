"""Color and head size of the plain-robe walk against its approved model.

python3 handoff/2026-12-29/do-mau-di.py FRAME.png ...   (444 px frames, no weapon)
Fails when an area differs from ao-vai.png by more than 12 levels, or the head by more than 3 %.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

MODEL = Path(__file__).resolve().parents[2] / 'assets/imagegen/mau/nhan-vat/ao-vai.png'
H = 412  # height of the walking man in a 444 px cell


def areas(path):
    img = Image.open(path).convert('RGBA')
    img = img.crop(img.getchannel(3).point(lambda v: 255 if v > 60 else 0).getbbox())
    img = img.resize((img.width * H // img.height, H), Image.LANCZOS)
    x = np.asarray(img).astype(int)
    r, g, b, a = np.moveaxis(x, 2, 0)
    y = np.arange(H)[:, None]
    solid, total = a > 250, r + g + b
    blue = solid & (b > r + 12) & (b > g + 12) & (total < 420)
    brown = solid & (r > b + 5) & (total > 60) & (total < 330)
    skin = solid & (r > 200) & (r - b > 45) & (r - b < 120) & (y < 110)
    masks = {'ao': blue & (y > 90) & (y < 150), 'quan': blue & (y > 270) & (y < 330),
             'toc': brown & (y < 130), 'da': skin, 'giay': brown & (y > 340)}
    # widest row between the topknot and the loose hair
    head = max(int(np.ptp(np.where(row)[0])) for row in (a > 128)[24:44])
    return {k: np.median(x[m][:, :3], 0) for k, m in masks.items()}, head


want, _ = areas(MODEL)
print('mau', {k: v.astype(int).tolist() for k, v in want.items()})
heads, ok = [], True
for path in sys.argv[1:]:
    got, head = areas(path)
    heads.append(head)
    diff = {k: int(np.abs(got[k] - want[k]).max()) for k in want}
    ok &= max(diff.values()) <= 12
    print(Path(path).name, 'lech', diff, 'dau rong', head)
if heads:
    spread = (max(heads) - min(heads)) / np.mean(heads)
    print(f'co dau lech {spread:.1%}')
    ok &= spread <= .03
    print('DAT' if ok else 'CHUA DAT')
    sys.exit(not ok)
