# /// script
# dependencies = ["pillow"]
# ///
"""Build the v0.1.4 asset pack: the v0.1.3 pack plus the art approved on 2026-12-27.
Run from the repo root: uv run handoff/2026-12-27/dong-goi-hinh.py OLD.tar.gz NEW.tar.gz
Only files committed to git go in, and `ship` lets only approved pictures into git."""
import gzip
import subprocess
import sys
import tarfile
from io import BytesIO
from pathlib import Path

from PIL import Image

old, new = sys.argv[1:]
ART, GAME, RAW = 'assets/imagegen/', 'public/assets/', 'src/client/assets-raw/'


def tracked(folder):
    names = subprocess.run(['git', 'ls-files', ART + folder], check=True, capture_output=True, text=True).stdout.split()
    return [Path(n) for n in names if n.endswith(('.png', '.webp'))]


def png(path):
    """The game asks for KEY.png, and its build drops only unused .png files."""
    picture, out = Image.open(path).convert('RGBA'), BytesIO()
    picture.save(out, 'PNG', optimize=True)
    assert Image.open(BytesIO(out.getvalue())).tobytes() == picture.tobytes(), path
    return out.getvalue()


assert not subprocess.run(['git', 'status', '--porcelain', ART], check=True, capture_output=True).stdout, 'uncommitted art'
with tarfile.open(old) as pack:
    before = {m.name: pack.extractfile(m).read() for m in pack if m.isfile()}
after = dict(before)
for p in tracked('sheets/characters/frames'):  # the game calls the two players char and charf
    after[GAME + p.name.replace('anim-char-', 'char-').replace('anim-charf-', 'charf-')] = p.read_bytes()
for p in tracked('sheets/characters/nhan-vat'):
    after[RAW + p.name] = p.read_bytes()
for p in tracked('sheets/quai'):
    after[GAME + p.name] = p.read_bytes()
for p in tracked('chieu'):
    after[GAME + p.stem + '.png'] = png(p)

with open(new, 'wb') as raw, gzip.GzipFile('', 'wb', mtime=0, fileobj=raw) as zipped, \
        tarfile.open(fileobj=zipped, mode='w', format=tarfile.USTAR_FORMAT) as pack:
    for name in sorted(after):
        info = tarfile.TarInfo(name)
        info.size = len(after[name])
        pack.addfile(info, BytesIO(after[name]))

changed = [n for n in after if n in before and after[n] != before[n]]
added = [n for n in after if n not in before]
print(f'{len(after)} files | changed {len(changed)} | added {len(added)} | removed {len(before.keys() - after.keys())}')
print('raw sheets changed:', *sorted(n.removeprefix(RAW) for n in changed if n.startswith(RAW)))
