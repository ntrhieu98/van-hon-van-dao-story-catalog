# /// script
# dependencies = ["pillow"]
# ///
"""Copy the approved spells and the Spirit Rabbit into the live set. Run from the repo root.
Without --write it only compares. The approved version of each spell comes from handoff/duyet.md."""
import re
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image

ART = Path('assets/imagegen')
RABBIT = ART / 'sheets/characters/ban-thu/linh-tho-2'

spells = re.findall(r'^- `assets/imagegen/chieu/([a-z-]+)-\?\.webp`.* bản `([a-z0-9-]+)`$',
                    Path('handoff/duyet.md').read_text('utf-8'), re.M)
assert len(spells) == len(dict(spells)) == 40, f'{len(spells)} approved spells, expected 40'
want = {ART / f'chieu/{code}-{i}.webp': (ART / f'hieu-ung/ban-thu/{version}/{i}.webp').read_bytes()
        for code, version in spells for i in range(8)}
for pose in ['idle', 'run', 'windup', 'kick', 'hurt', 'down']:
    buffer, picture = BytesIO(), Image.open(RABBIT / f'{pose}.png')
    picture.save(buffer, 'WEBP', lossless=True, exact=True)
    assert Image.open(BytesIO(buffer.getvalue())).convert('RGBA').tobytes() == picture.convert('RGBA').tobytes()
    want[ART / f'quai/mob-rabbit-{pose}.webp'] = buffer.getvalue()
    want[ART / f'sheets/quai/mob-rabbit-{pose}.png'] = (RABBIT / f'{pose}-game.png').read_bytes()

if '--write' in sys.argv:
    for path, data in want.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
wrong = [p for p, data in want.items() if not p.exists() or p.read_bytes() != data]
extra = [p for d in ['chieu', 'quai', 'sheets/quai'] for p in (ART / d).glob('*.*') if p not in want]
print(f'{len(want)} files | wrong or missing {len(wrong)} | not approved {len(extra)}', *extra[:5])
sys.exit(bool(wrong or extra))
