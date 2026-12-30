"""Exercise all visual combinations and export the review board."""
from playwright.sync_api import sync_playwright
from base64 import b64decode
from pathlib import Path
out=Path(__file__).resolve().parents[2]/'assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29'
with sync_playwright() as pl:
    p=pl.chromium.launch(channel='chrome').new_page(reduced_motion='reduce')
    p.goto((out/'index.html').as_uri())
    p.wait_for_function('window.ready===true',timeout=6000)
    p.evaluate("""()=>{
      const options=s=>[null,...stock.filter(i=>i.slot===s&&i.visual&&i.itemId!=='unknown')]
      let cases=0
      for(const weapon of options('weapon'))for(const robe of options('robe'))for(const headwear of options('headwear'))for(const back of options('back')){
        worn={...start,weapon,robe,headwear,back}
        layers=resolveRenderLayers(worn,{available})
        if(layers.some(l=>l.fallback||l.slot!=='vfx'&&l.path&&!images[l.path]))throw Error('Missing layer')
        draw(0);cases++
      }
      if(cases!==216)throw Error('Missing combinations')
    }""")
    for label in ['variants','hands']:
        data=p.evaluate("""label=>{
          const hands=label==='hands',c=document.createElement('canvas')
          c.width=hands?1200:1440;c.height=hands?600:590
          const g=c.getContext('2d')
          const find=id=>stock.find(i=>i.itemId===id)??null
          const combos=hands?['kiem','dao','thuong','truong','cung','but','quat',null].map(x=>[x,'snow',null,null]):
          [[null,null,null,null],['but','snow','lotus','crane'],['kiem','mist','flame','jian']]
          combos.forEach(([a,b,d,e],j)=>{
            worn={...start,weapon:find(a),robe:find(b),headwear:find(d),back:find(e)}
            layers=resolveRenderLayers(worn,{available,effects:false});draw(0)
            const x=hands?j%4*300:j*480,y=hands?Math.floor(j/4)*300:0
            g.fillStyle='#213943';g.fillRect(x,y,480,590)
            if(hands)g.drawImage(C.canvas,298,475,150,150,x,y,300,300)
            else g.drawImage(C.canvas,60,0,880,1080,x,0,480,590)
          })
          return c.toDataURL('image/jpeg',.96).split(',')[1]
        }""",label)
        (out/(label+'.jpg')).write_bytes(b64decode(data))
    print('216 combinations')
    from tempfile import TemporaryDirectory
    import subprocess
    with TemporaryDirectory() as tmp:
        for frame in range(32):
            payload=p.evaluate("""t=>{
              const strip=document.createElement('canvas')
              strip.width=720;strip.height=124
              const g=strip.getContext('2d')
              g.drawImage(images['scene.webp'],0,240,900,155,0,0,720,124)
              g.fillStyle='#0a192862';g.fillRect(0,0,720,124)
              const set=['but','kiem','dao','thuong','truong','cung','quat',null]
              set.forEach((id,j)=>{
                state=['idle','cultivation','combat'][j%3]
                worn={...start,weapon:stock.find(i=>i.itemId===id)??null,back:j===0?start.back:null}
                layers=resolveRenderLayers(worn,{available,state})
                draw(t)
                g.drawImage(C.canvas,j*90-3,8,96.77,104.51)
              })
              return strip.toDataURL().split(',')[1]
            }""",frame*80)
            (Path(tmp)/f'{frame}.png').write_bytes(b64decode(payload))
        subprocess.run(['swift',str(Path(__file__).with_name('encode-b6.swift')),tmp,str(out)],check=True)
