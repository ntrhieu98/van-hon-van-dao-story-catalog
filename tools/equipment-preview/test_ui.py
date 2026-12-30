"""Offline UI smoke test and review images."""
import sys
from base64 import b64decode
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path(__file__).resolve().parents[2]/'assets/imagegen/sheets/characters/ban-thu'/('b6-trang-bi-29' if '--b6' in sys.argv else 'b5-vien-29')
with sync_playwright() as pl:
    b = pl.chromium.launch(channel='chrome')
    p = b.new_page(viewport={'width':1160,'height':800},reduced_motion='reduce')
    errors = []
    p.on('pageerror',lambda e:errors.append(str(e)[:140]))
    p.set_default_timeout(5000)
    p.goto((out/'index.html').as_uri())
    p.wait_for_function('window.ready===true')
    assert p.locator('.slot').count()==12
    p.screenshot(path=out/'preview.jpg',quality=94)
    p.set_viewport_size({'width':390,'height':840})
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    p.set_viewport_size({'width':390,'height':p.evaluate('document.documentElement.scrollHeight')})
    p.screenshot(path=out/'mobile.jpg')
    p.click('#slot-ring1')
    assert p.locator('.option:disabled').count()==1
    p.set_viewport_size({'width':1160,'height':800})
    p.click('#vfx')
    def frame():
        return p.evaluate('C.canvas.toDataURL()')
    original = frame()
    for slot in p.evaluate('statSlots'):
        p.click('#slot-'+slot)
        p.click('#remove')
        assert original == frame()
    assert p.inner_text('#count')=='4 / 12'
    p.click('#light')
    assert original != frame()
    p.click('#slot-weapon')
    p.locator('.option').last.click()
    assert 'thiếu' in p.inner_text('#notice')
    p.click('#remove')
    p.click('#slot-robe')
    p.locator('.option').last.click()
    assert 'mặc định' in p.inner_text('#notice')
    p.click('#reset')
    for mode in ['cultivation','combat','idle']:
        p.click('[data-mode='+mode+']')
        assert p.evaluate('layers.at(-1).path')=='vfx/'+mode
    data = p.evaluate("""()=>{
      const grid=document.createElement('canvas')
      grid.width=1080;grid.height=860
      const g=grid.getContext('2d')
      worn.back=null;worn.headwear=null
      document.querySelector('#vfx').checked=false
      const items=[...stock.filter(i=>i.slot==='weapon'&&i.itemId!=='unknown'),null]
      items.forEach((it,j)=>{
        worn=equip(worn,'weapon',it)
        const x=j%4*270,y=Math.floor(j/4)*430
        g.drawImage(images['scene.webp'],x,y,270,430)
        g.fillStyle='#051924a8';g.fillRect(x,y,270,430)
        g.fillStyle='#f2dfbf';g.font='17px serif';g.textAlign='center'
        g.fillText(it?.name??'Tay không',x+135,y+24)
        for(const on of [false,true]){
          document.querySelector('#light').checked=on
          refresh();draw(0)
          if(on)g.drawImage(C.canvas,x,y+26,270,292)
          g.drawImage(C.canvas,x+(on?150:23),y+318,97,105)
        }
      })
      return grid.toDataURL('image/jpeg',.94).split(',')[1]
    }""")
    (out/'anh-vien.jpg').write_bytes(b64decode(data))
    assert not errors,errors
    print('UI OK')
