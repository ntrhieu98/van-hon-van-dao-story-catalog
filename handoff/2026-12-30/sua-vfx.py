"""Patch a copy of the 30-vfx-dai trial: python3 sua-vfx.py <copied folder>"""
import sys
from pathlib import Path

root = Path(sys.argv[1])
assert root.name != '30-vfx-dai', 'patch a copy, not the original'


def swap(name, *pairs):
    path = root / name
    text = path.read_text()
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old[:60])
        text = text.replace(old, new)
    path.write_text(text)


# Each flame tongue started at full width, which cut the ring into square blocks.
swap('slash.js', ('k*(1-s)*(32-9*j)', 'k*(1-s)*fade(s,0,.4)*(32-9*j)'),
     # The vertical thickness cancelled out on the far half, so the ribbon twisted and showed a flat cut.
     ('k*thickness*.38', 'k*thickness*.38*sin(u)'))
# A pink glow in front of the chest recoloured the robe while charging.
swap('aura.js', ('if(front)halo(0,-101,81,p[2],.80)', 'if(front)halo(0,-101,81,p[2],heal?.80:.16)'))
swap('legend.js',
     # Keep the phoenix and dragon heads on screen on wide windows too.
     ('k===1?center:Math.min', 'Math.min'),
     # The dragon slid backwards while still facing forward.
     ('*(1-(1-run)**1.45)-.44*back)', '*(1-(1-run)**1.45))'),
     # The old frames show their own arrow ahead of the new one before the hit.
     ('echo(x*.72,-120,1270*size,1240,.47)', 'echo(x*.72,-120,1270*size,1240,.47*ramp(.36,.46,t))'))
print('OK')
