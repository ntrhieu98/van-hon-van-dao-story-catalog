"""Patch a copy of the 30-hud-rong trial: python3 sua-du-canh-rong.py <copied folder>"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

root = Path(sys.argv[1])
assert root.name != '30-hud-rong', 'patch a copy, not the original'

TREE = ('878,480 905,452 930,425 970,408 1020,393 1090,402 1145,430 1148,455 1174,470 1172,488 '
        '1145,503 1095,508 1104,549 1040,557 1028,520 950,520 925,508 885,497')


def swap(name, *pairs):
    path = root / name
    text = path.read_text()
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old[:60])
        text = text.replace(old, new)
    path.write_text(text)


swap('village.js',
     # The forge polygon covered the open floor, so people standing there vanished.
     ("[610,'460,511 522,458 549,462 558,504 608,484 646,521 627,588 563,608 465,589']",
      "[578,'460,511 522,458 549,462 558,504 608,484 646,521 627,575 565,577 465,572'],"
      "[642,'623,603 648,586 704,561 731,593 724,638 668,644 632,630']"),
     ('878,489 930,441 1026,404 1138,433 1168,481 1083,510 1104,549 1040,557 1028,512 951,512', TREE),
     (" map.append(el);layers.push([el,base])",
      " map.append(el);layers.push([el,base,new Path2D('M'+poly.replaceAll(' ','L')+'Z')])\n"
      "  if(base===563)el.style.backgroundImage='url(scene/dao.webp)'"),
     # Stop beside each resident instead of on top of them.
     ("['Khâu Bá',933,401]", "['Khâu Bá',896,402]"),
     ("['Chợ',476,417]", "['Chợ',444,417]"),
     ("['Ruộng',661,769]", "['Ruộng',636,767]"),
     ("['Bãi cáo',1488,246]", "['Bãi cáo',1452,232]"),
     ("['Lò rèn',611,607]", "['Lò rèn',563,621]"),
     # Fade whatever stands between the camera and the player.
     ("  mark.hidden=!route.length\n",
      "  for(let [el,v,shape] of layers){\n"
      "   const behind=z(py/sy)<z(v)&&[4,22,42].some(up=>ctx.isPointInPath(shape,px/sx,py/sy-up))\n"
      "   el.style.opacity=behind?.4:1\n"
      "  }\n"
      "  mark.hidden=!route.length\n"))
swap('scene.css',
     ("background:url(scene/3.webp) 0 0/100% 100%}",
      "background:url(scene/3.webp) 0 0/100% 100%;transition:opacity .2s}\n"
      "#mini.large{background-image:url(scene/mini.webp)!important}"))
# Lift the moon off the hair and use the pale colour of its icon.
swap('aura.js',
     ("c.translate(0,-310-166*crest-42*end)", "c.translate(0,-370-166*crest-42*end)"),
     ("g.addColorStop(0,'#fff3dd');g.addColorStop(.48,'#ff91c5');g.addColorStop(1,'#f94b9b')",
      "g.addColorStop(0,'#fffdf0');g.addColorStop(.55,'#e6fff6');g.addColorStop(1,'#8fe6dc')"),
     ("paint('#8b366a',9)", "paint('#1c6f7c',9)"))
# The returning sword trail closed into a solid leaf shape.
swap('bolt.js',
     ("x+182,y+93,x,y,84,blue,k)", "x+182,y+93,x,y,38,blue,k*.8)"),
     ("x+72,y-116,x,y,39,blue,k)", "x+72,y-116,x,y,20,blue,k*.8)"))
# A streak behind the blade reads as an attack while running.
text = (root / 'light.js').read_text()
start, end = text.index("    if(run){\n     const trail"), text.index("     g.lineWidth=5;g.strokeStyle=trail;g.stroke()\n    }\n")
(root / 'light.js').write_text(text[:start] + text[end:].split("    }\n", 1)[1])
# The full painting turns to noise when the browser shrinks it to 246 px.
Image.open(root / 'lang.png').convert('RGB').resize((492, 279), Image.LANCZOS).save(root / 'scene/mini.webp', quality=88)
# Keep only the branches, so the ground between them never hides a person or a skill.
land = Image.open(root / 'lang.png').convert('RGB')
shape = Image.new('L', land.size)
ImageDraw.Draw(shape).polygon([tuple(map(int, p.split(','))) for p in TREE.split()], fill=255)
wood = Image.new('L', land.size)
wood.putdata([255 if .3 * r + .59 * g + .11 * b < 92 or r - g > 62 else 0 for r, g, b in land.getdata()])
wood = wood.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6))
land.putalpha(Image.composite(wood, Image.new('L', land.size), shape))
land.save(root / 'scene/dao.webp', quality=90)
print('OK')
