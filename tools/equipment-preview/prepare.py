"""Slice project-owned art into an ignored trial directory."""
from pathlib import Path
from base64 import b64encode,b64decode
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
root=here.parents[1]/'assets/imagegen'
trial=root/'sheets/characters/ban-thu'
out=trial/'b5-vien-29'
weapons=trial/'b5-thanh-phong-29/binh-khi'
sources=dict(icons=out/'icons.png',terrain=root/'world-v3/raw/backdrop.png',free=trial/'b5-thanh-phong-29/tay-khong/chech.webp',stand=trial/'b5-but-trung-29/gen.png')
sources.update({k:weapons/(k+'.png') for k in 'but kiem dao thuong truong cung quat'.split()})
with sync_playwright() as pl:
 b=pl.chromium.launch(channel='chrome')
 page=b.new_page()
 page.add_script_tag(path=str(here/'assets.js'))
 assets=page.evaluate('split',{k:'data:image/'+p.suffix[1:]+';base64,'+b64encode(p.read_bytes()).decode() for k,p in sources.items()})
 for name,data in assets.items():
  f=out/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b64decode(data))
