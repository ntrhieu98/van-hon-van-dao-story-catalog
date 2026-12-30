// Run this in the offline build page. All visual parts share the same foot origin.
async function split(sources) {
  const images = {}
  await Promise.all(Object.entries(sources).map(async ([key,src])=>{
    const image=new Image()
    image.src=src
    await image.decode()
    images[key]=image
  }))
  function surface(w=800,h=1080){
    const el=document.createElement('canvas')
    el.width=w;el.height=h
    return el.getContext('2d')
  }
  const result={}
  const save=(key,g)=>result[key+'.webp']=g.canvas.toDataURL('image/webp',.97).split(',')[1]
  const atlas=images.icons
  const icons='weapon/jian robe/snow headwear/lotus back/crane offhand/compass belt/jade bracer/bamboo boots/night ring/spring ring/dusk necklace/ruby pendant/peace'.split(' ')
  const tiles=icons.map((key,i)=>{
    const g=surface(240,240)
    g.drawImage(atlas,(i%4)*362,Math.floor(i/4)*362,362,362,4,4,232,232)
    save('icons/'+key,g);return g.canvas
  })
  const m=surface(900,900)
  m.drawImage(images.terrain,images.terrain.width/2,0,images.terrain.width/2,images.terrain.height/2,0,0,900,900);save('scene',m)
  function clip(g,points){
    g.beginPath()
    for(const [x,y] of points)g.lineTo(x,y)
    g.closePath();g.clip()
  }
  const alt=surface(180,180)
  alt.filter='hue-rotate(100deg)';alt.drawImage(tiles[1],0,0,180,180);save('icons/robe/mist',alt)
  const models=[
    {pose:'a-3q',a:images.free,x:163,y:992,s:930/992,crown:[148,66],
     cut:[[0,230],[115,246],[143,228],[194,207],[222,239],[257,259],[276,297],[281,355],[318,414],[431,580],[433,830],[0,830]]},
    {pose:'ready-3q',a:images.stand,x:722,y:993,s:1,crown:[730,123],
     cut:[[532,340],[620,354],[697,290],[720,277],[772,248],[811,285],[842,300],[885,392],[920,445],[999,630],[999,840],[530,840]]}
  ]
  for(const {pose,a,x,y,s,crown,cut} of models){
    const ready=pose==='ready-3q'
    const part=(slot,key,g)=>save('parts/'+slot+'/'+key+'/'+pose,g)
    function aligned(){
      const g=surface()
      g.translate(400,1000);g.scale(s,s);g.translate(-x,-y)
      if(ready)clip(g,[[517,0],[1002,0],[1002,1024],[517,1024]])
      return g
    }
    const robe=aligned()
    clip(robe,cut)
    robe.drawImage(a,0,0)
    const rgba=robe.getImageData(0,0,800,1080)
    const pixels=rgba.data
    for(let i=0;i<pixels.length;i+=4){
      const u=(i/4%800-400)/s+x,v=(Math.floor(i/3200)-1000)/s+y
      const [r,g,b]=[pixels[i],pixels[i+1],pixels[i+2]]
      const onHand=ready?((u<660&&v>380&&v<448)||(u>822&&v>470&&v<575)):
        (v>483&&v<590&&(u<70||u>242))
      if(onHand&&r>g+14&&g>b+6)pixels[i+3]=0
    }
    robe.putImageData(rgba,0,0)
    const body=aligned();body.drawImage(a,0,0);body.resetTransform()
    body.globalCompositeOperation='destination-out';body.drawImage(robe.canvas,0,0)
    part('body','default',body);part('robe','default',robe)
    for(const variant of ['snow','mist']){
      const g=surface()
      g.filter=variant==='snow'?'contrast(1.03) saturate(1.1)':'hue-rotate(107deg) saturate(.77)'
      g.drawImage(robe.canvas,0,0)
      part('robe',variant,g)
    }
    const hat=aligned();hat.drawImage(tiles[2],crown[0]-108,crown[1]-112,216,175)
    part('headwear','lotus',hat)
    const wings=surface();wings.drawImage(tiles[3],0,100,800,660)
    part('back','crane',wings)
  }
  const hand=[[601,394],[614,395],[624,396],[631,398],[633,388],[641,387],[651,400],[647,421],[637,434],[623,441],[603,425]]
  // Source anchor, angle (degrees), height of the rigid part, source height without tassel.
  const gear={
    but:[36.5,190*598/310,-34,310,598],kiem:[77,570,202,610,674],
    dao:[77,598,204,615,731],thuong:[48,400,-8,968,977],
    truong:[104,385,-14,931,948],cung:[37,386,-77,490,773],quat:[237,249,8,305,434]
  }
  for(const [k,[x,y,angle,height,h]] of Object.entries(gear)){
    const g=surface(),t=angle*Math.PI/180,scale=height/h,img=images[k]
    g.translate(304,419);g.rotate(t);g.scale(scale,scale)
    g.drawImage(img,0,0,img.width,h,-x,-y,img.width,h)
    if(h<img.height){
      g.translate(0,h-y-2);g.rotate(-t)
      g.drawImage(img,0,h,img.width,img.height-h,-x,0,img.width,img.height-h)
    }
    g.resetTransform()
    g.globalCompositeOperation='destination-out'
    clip(g,hand.map(([u,v])=>[u-322,v+7]));g.fillRect(0,0,800,1080)
    save('parts/weapon/'+k+'/ready-3q',g)
    const icon=surface(164,164)
    icon.translate(82,82);icon.rotate(.71)
    const z=(img.width/img.height>.35?148:186)/img.height
    icon.drawImage(img,-img.width*z/2,-img.height*z/2,img.width*z,img.height*z)
    save('icons/weapon/'+k,icon)
  }
  return result
}
