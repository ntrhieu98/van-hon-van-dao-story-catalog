# /// script
# dependencies = ["pillow"]
# ///
"""Put the approved frames of 13 characters into the set in use.

uv run handoff/2026-12-27/thay-bo.py [--write] [OUT]   run from the repo root
Without --write it only compares. OUT defaults to assets/imagegen.
"""
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ART = Path('assets/imagegen')
TRIAL = ART / 'sheets/characters/ban-thu/13-nhan-vat'
WALK = {'diepv': 6, 'namcung': 5, 'uyennhi': 4, 'thanhthuy2': 4, 'tuyetvu': 3, 'langhau': 3, 'chudat': 4,
        'thacsen': 6, 'liumy': 4, 'thienco': 3, 'donthien2': 3, 'char': 4, 'charf': 4}
ACTION = {'langhau': 'frames', 'chudat': 'frames', 'diepv': 'frames', 'thacsen': 'frames', 'uyennhi': 'frames',
          'donthien': 'hanh-dong-2/frames', 'thienco': 'hanh-dong-2/frames', 'liumy': 'hanh-dong-1/frames'}
V3 = ('namcung', 'thanhthuy', 'tuyetvu')  # action frames approved as they were first drawn
NO_LINE = ('langhau', 'chudat', 'uyennhi', *V3)  # these take life-0 and life-1 from day-cau-2, the others have them redrawn


def approved():
    found = {}
    for code, n in WALK.items():
        found |= {p.name: p for p in (TRIAL / code / f'buoc-chan-{n}/frames').glob('anim-*.png')}
    for code, folder in ACTION.items():
        found |= {p.name: p for p in (TRIAL / code / folder).glob('cast-*.png')}
    for code in V3:
        found |= {p.name: p for p in (ART / 'sheets/characters/review/frames').glob(f'cast-{code}-*.png')}
    for code in NO_LINE:
        found |= {p.name: p for p in (TRIAL / 'day-cau-2').glob(f'cast-{code}-*.png')}
    assert len(found) == 13 * 16 + 11 * 16, len(found)
    return found


def in_catalog(name):
    return name.startswith('cast-') or '-down-' in name and not name.startswith(('anim-char-', 'anim-charf-'))


def to_webp(source, target):
    Image.open(source).convert('RGBA').save(target, quality=96 if source.name.startswith('anim-') else 92, method=4)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--write']
    out = Path(args[0]) if args else ART
    frames, webps = out / 'sheets/characters/frames', out / 'characters'
    pictures = approved()
    if '--write' in sys.argv:
        frames.mkdir(parents=True, exist_ok=True)
        webps.mkdir(parents=True, exist_ok=True)
        for name, source in pictures.items():
            shutil.copyfile(source, frames / name)
        with ThreadPoolExecutor(5) as pool:  # Pillow frees the GIL while it encodes
            list(pool.map(lambda n: to_webp(pictures[n], (webps / n).with_suffix('.webp')), filter(in_catalog, pictures)))
    wrong = [n for n, s in pictures.items() if not (frames / n).exists() or (frames / n).read_bytes() != s.read_bytes()]
    shown = {n[:-4] + '.webp': s for n, s in pictures.items() if in_catalog(n)}
    for n, s in shown.items():
        if not (webps / n).exists():
            wrong.append(n)
            continue
        a, b = Image.open(s).convert('RGBA'), Image.open(webps / n).convert('RGBA')
        if a.size != b.size or a.getchannel('A').tobytes() != b.getchannel('A').tobytes():
            wrong.append(n)
    extra = [p.name for p in [*frames.glob('*'), *webps.glob('*')]
             if p.name not in pictures and p.name not in shown and '-lamnghich-' not in p.name]
    print(f'{len(pictures)} PNG, {len(shown)} WebP | wrong or missing {len(wrong)} | not approved {len(extra)}', wrong[:5], extra[:5])
    sys.exit(bool(wrong or extra))
