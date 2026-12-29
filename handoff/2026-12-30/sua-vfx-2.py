"""Patch a copy of the 30-vfx-tang trial: python3 sua-vfx-2.py <copied folder>"""
import sys
from pathlib import Path

root = Path(sys.argv[1])
assert root.name != '30-vfx-tang', 'patch a copy, not the original'


def swap(name, *pairs):
    path = root / name
    text = path.read_text()
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old[:60])
        text = text.replace(old, new)
    path.write_text(text)


swap('style.js',
     # Keep the phoenix below the minimap and the zone picker on wide windows.
     (',-530-220*air-110*after,wing',
      ',min(-430,max(-530-220*air-110*after,(265*min(2,devicePixelRatio)-m.f)/m.d)),wing'),
     # Short ribbons with full bend crossed into a bow tie beside the hand.
     ('-38,160*j*sin(t*5+.36),25,', '-38,160*j*sin(t*5+.36)*clamp((head-165)/900),25,'),
     ("j%2?'#63ceff':'#edfaff',power*.84)",
      "j%2?'#63ceff':'#edfaff',power*.84*(1-p(.46,.58))*clamp((head-400)/400))"),
     # The return ribbons knotted at the far end and faded before reaching the blade.
     ("if(back>0)for(let j=0;j<4;j++)silk(end,y,window.deep?(220-end)*back:head-end,70,240+j*118,32,j%2?'#f4fdff':'#3dbaff',sin(PI*back))",
      """if(back>0&&after<1){
     const at=q=>[end+(tip.x-end)*q,y+(tip.y-y)*q-210*sin(PI*q)],[hx,hy]=at(back),[ax,ay]=at(p(.6,.93)),a=1-p(.86,.96)
     for(let j=0;j<4;j++)silk(hx,hy,ax-hx,ay-hy,(j-1.5)*40*sin(PI*back),30,j%2?'#f4fdff':'#3dbaff',a)
     glow(hx,hy,190,hue,a);glint(hx,hy,105,a)
    }"""))
swap('depth.js',
     # A solid disc under a directional strike read as an area warning.
     ('light(0,-90,r*1.18,r*.38,dark,.85*active)', 'light(0,-90,r*1.18,r*.38,dark,(field?.7:.4)*active)'),
     ('light(0,-35,r,r*.24,base,.74*active)', 'light(0,-35,r,r*.24,base,(field?.5:.26)*active)'),
     # Rays behind the caster crossed the HUD and pointed away from the target.
     ('length=(.55+.45*rand(j))*extent', 'length=(.55+.45*rand(j))*extent*.46'),
     ('const z=active*(1-p(hit,hit+.24))', 'const z=active*(1-p(cast,hit))'),
     # Upright bars looked like a fence, worst inside the sand ring.
     ('leaf(x,y,-PI*.5+s*.28,height,22,white,active*.65)',
      'if(!sand)leaf(x,y,-PI*.5+s*.28,height,22,white,active*.3)'),
     # The last ground wave was still bright when the skill ended.
     ('const a=sin(PI*q),rad=extent*(.37', 'const a=sin(PI*q)*(1-p(.76,.96)),rad=extent*(.37'),
     # Thin loops tangled into twigs once squeezed onto a portrait screen.
     ('1.85,10,white,z*.76,23)', '1.85,10,white,z*.76*unit((k-.55)/.3),23)'),
     ('i%2?rim:white,.65*a,24)', 'i%2?rim:white,.65*a*unit((k-.55)/.3),24)'),
     # Flat bands kept their full width on portrait screens and covered the phoenix.
     ('2.04*rise,42-j*11,', '2.04*rise,(42-j*11)*k,'))
# The bow at rest was 0.78 of the body height, but 0.90 in the drawing poses.
swap('light.js', ("load('gear/cung.png'),143,425,.61,.54]", "load('gear/cung.png'),143,425,.71,.63]"))
print('OK')
