#!/usr/bin/env python3
"""Patch a copy of 30-hud-tuyet: skill layers, blade trail, stele depth, ?24 size.

Usage: python3 handoff/2026-12-30/sua-du-canh-3.py COPIED_DEMO_DIR
"""
import sys
from pathlib import Path

EDITS = {
    "index.html": [
        # Open index.html?24 for the larger character.
        ("unit=Math.min(innerHeight*.364,innerWidth*.715)/1120;",
         "big=location.search==='?24',unit=Math.min(innerHeight*(big?.48:.364),innerWidth*(big?1.04:.715))/1120;$('hero').style.width=1120*unit+'px';"),
        ("v=Math.max(-183,gy-660)}", "v=Math.max(-250,gy-660)}"),
        # Sa Bao Tram: flat ring around the hips, far half behind the body.
        ("(id==='b'||spell<4)", "(id==='b'||spell!==4)"),
        ("$(id).style.width=size+'px'\n",
         "$(id).style.width=size+'px'\n$(id).style.clipPath=spell===5?(id==='a'?'inset(0 0 50% 0)':'inset(50% 0 0 0)'):''\n"),
        ("z+(id==='a'||spell===2?-1:1))\n",
         "z+(id==='a'||spell===2?-1:1))\nif(spell===5)$(id).style.scale=dir+' .6'\n"),
        # Vong Nguyet: overlap the two halves by 1 px to hide the seam.
        ("y+v*unit*100/innerHeight", "y+(v*unit+(spell===3&&id==='a'?1:0))*100/innerHeight"),
    ],
    "light.js": [
        # Draw the blade trail only once the blade has come down (chem-3).
        ("![1,3].includes(spell)&&time>=149&&time<405", "spell>3&&time>=270&&time<450"),
        ("(time-149)/256", "(time-270)/180"),
        # Someone at the foot of the stele stands in front of it.
        ("[277,'36,254", "[262,'36,254"),
        # Half as much rust colour on the path.
        ("'#9c724010':'#edc58914'", "'#9c724008':'#edc5890a'"),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1])
    if root.name in {"30-hud", "30-hud-2", "30-hud-tuyet", "kiem-48"}:
        sys.exit(f"refusing to edit {root}: copy it first")
    out = {}
    for name, edits in EDITS.items():
        text = (root / name).read_text()
        for old, new in edits:
            if text.count(old) != 1:
                sys.exit(f"{name}: expected one match for {old!r}, found {text.count(old)}")
            text = text.replace(old, new)
        out[name] = text
    for name, text in out.items():
        (root / name).write_text(text)
    print("OK")
