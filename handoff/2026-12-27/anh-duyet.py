"""Build the images the owner approves from: a walk GIF of 13 characters and old/new action frames.
Uses the newest buoc-chan-N and hanh-dong-N of each character. Run from the repo root:
uv run --no-project --with pillow python handoff/2026-12-27/anh-duyet.py"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
B=Path('assets/imagegen/sheets/characters'); T=B/'ban-thu/13-nhan-vat'; O=B/'ban-thu/kiem-13-nhan-vat'; G=(96,120,96)
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Unicode.ttf',16)
L=lambda p: Image.open(p).convert('RGBA')
R=json.loads((B/'roster.json').read_text())
sets=[]
for c,w in R.items():
    if c=='lamnghich': continue
    code=w.get('walk',c); d=T/code
    if not d.is_dir(): d=T/c
    v=sorted(d.glob('buoc-chan-*'))[-1]; sets.append((w['name'],v)); print(c,v.name,len(list((v/'frames').glob('*.png'))))
CW,RH=126,132
gif=[]
for i in range(4):
    s=Image.new('RGB',(CW*7,2*(RH*4+28)),G); d=ImageDraw.Draw(s)
    for n,(name,v) in enumerate(sets):
        x,y=n%7*CW,n//7*(RH*4+28); l=d.textlength(name,F); d.text((x+(CW-l)/2,y+4),name,'white',F)
        for r,k in enumerate(('down','left','right','up')):
            im=L(next((v/'frames').glob(f'*-{k}-{i}.png'))); im=im.resize((im.width//2,im.height//2),Image.LANCZOS)
            s.paste(im,(x+(CW-im.width)//2,y+28+RH*(r+1)-im.height),im)
    gif.append(s)
gif[0].save(O/'duyet-buoc-chan.gif',save_all=True,append_images=gif[1:],duration=140,loop=0)
# action rows: before | after for the three characters
rows=[]
for c,ps in (('donthien',('cast','meditate','attack')),('thienco',('attack','cast','meditate')),('liumy',('attack','cast','life'))):
    ims=[]
    for p in ps:
        f=f'cast-{c}-{p}-{2 if p=="life" else 0}.png'; ims.append((L(B/'review/frames'/f),L(sorted((T/c).glob('hanh-dong-*'))[-1]/'frames'/f)))
    rows.append((R[c]['name'],ims))
h=290; s=Image.new('RGB',(1500,3*(h+26)),G); d=ImageDraw.Draw(s)
for n,(name,ims) in enumerate(rows):
    y=n*(h+26); d.text((8,y+4),f'{name}: cũ bên trái, mới bên phải trong mỗi cặp',(255,255,255),F); x=0
    for a,b in ims:
        for im in (a,b):
            bb=im.getbbox(); q=im.crop(bb); s.paste(q,(x+(250-q.width)//2,y+26+h-q.height),q); x+=250
s.save(O/'duyet-dot-3.png')
