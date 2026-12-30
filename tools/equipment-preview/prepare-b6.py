"""Pack the B6 sheets locally using Chrome's canvas encoder."""
from pathlib import Path
from base64 import b64encode,b64decode
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
trial=here.parents[1]/'assets/imagegen/sheets/characters/ban-thu'
out=trial/'b6-trang-bi-29'
with sync_playwright() as pl:
    page=pl.chromium.launch(channel='chrome').new_page()
    page.add_script_tag(path=str(here/'b6.js'))
    assets=page.evaluate('split',{k:'data:image/png;base64,'+b64encode((out/(k+'.png')).read_bytes()).decode() for k in ('robes','relics','arms','tokens','grip')})
    for name,data in assets.items():
        f=out/name
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_bytes(b64decode(data))
    (out/'scene.webp').write_bytes((trial/'b5-vien-29/scene.webp').read_bytes())
