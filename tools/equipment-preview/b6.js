// Assemble the four transparent source sheets in a shared foot coordinate system.
async function split(src){
 const [robes,relics,arms,tokens,grip]=await Promise.all(['robes','relics','arms','tokens','grip'].map(async k=>{
  const i=new Image();i.src=src[k];await i.decode();return i
 }))
 const out={}
 function ctx(w=800,h=1080){
  const c=document.createElement('canvas');c.width=w;c.height=h
  const g=c.getContext('2d');g.imageSmoothingQuality='high';return g
 }
 function save(k,g){out[k+'.webp']=g.canvas.toDataURL('image/webp',.97).split(',')[1]}
 function crop(img,x,y,w,h){
  const g=ctx(w,h);g.drawImage(img,x,y,w,h,0,0,w,h);return g.canvas
 }
 function icon(k,a,deg=0){
  const g=ctx(240,240),r=deg*Math.PI/180
  const s=235/Math.max(a.width*Math.abs(Math.cos(r))+a.height*Math.abs(Math.sin(r)),a.height*Math.abs(Math.cos(r))+a.width*Math.abs(Math.sin(r)))
  g.translate(120,120);g.rotate(r);g.scale(s,s);g.drawImage(a,-a.width/2,-a.height/2);save('icons/'+k,g)
 }
 const parts=(k,g)=>{for(const pose of ['a-3q','ready-3q'])save('parts/'+k+'/'+pose,g)}
 const list='offhand/compass belt/jade bracer/bamboo boots/night ring/spring ring/dusk necklace/ruby pendant/peace'.split(' ')
 list.forEach((k,i)=>icon(k,crop(tokens,[0,446,890,1330][i%4],i<4?0:444,[446,444,440,444][i%4],443)))
 const unit=930/997
 function aligned(){
  const g=ctx();g.translate(400,1000);g.scale(unit,unit);g.translate(-231,-1006);return g
 }
 function polygon(g,p){
  g.beginPath();for(const [x,y] of p)g.lineTo(x,y);g.closePath()
 }
 // Keep the entire training outfit as the base, hide the covered region at render time.
 const base=aligned();base.drawImage(robes,0,0,500,1024,0,0,500,1024);parts('body/default',base)
 const mask=aligned()
 polygon(mask,[[0,208],[185,208],[215,188],[263,161],[285,182],[320,194],[510,194],[510,1009],[0,1009]])
 mask.fill()
 base.resetTransform();base.globalCompositeOperation='destination-out';base.drawImage(mask.canvas,0,0)
 parts('body/covered',base)
 parts('robe/default',ctx())
 for(const [k,x,w] of [['snow',501,499],['mist',1010,508]]){
  const g=aligned();g.drawImage(robes,x,0,w,1024,x-(k==='snow'?495:991),0,w,1024)
  g.clearRect(0,0,165,218);g.resetTransform();g.globalCompositeOperation='destination-in';g.drawImage(mask.canvas,0,0)
  parts('robe/'+k,g);icon('robe/'+k,crop(robes,x+110,218,253,233))
 }
 icon('robe/plain',crop(robes,110,218,253,233))
 for(const [k,img,x,y,w,h,deg] of [
  ['headwear/lotus',crop(relics,35,866,600,285),253,26,187,88,0],
  ['headwear/flame',crop(relics,685,778,530,367),253,10,163,112,0],
  ['back/crane',crop(relics,0,45,1254,480),252,320,823,350,0],
  ['back/jian',crop(relics,15,535,1225,230),323,400,739,112,122]
 ]){
  const g=aligned();g.translate(x,y);g.rotate(deg*Math.PI/180)
  if(k==='back/crane')g.filter='brightness(.77) saturate(1.24)'
  g.drawImage(img,-w/2,-h/2,w,h);parts(k,g);icon(k,img,deg? -45:0)
 }
 // x, y, width, height, grip x/y in atlas, angle, target length at 90px.
 const specs={
  but:[980,219,113,699,1043,645,-39,30],
  kiem:[10,240,178,679,100,794,205,56],
  dao:[203,170,173,749,269,788,205,55],
  thuong:[388,4,133,981,453,509,5,88],
  truong:[540,57,193,895,639,506,3.8,86],
  cung:[747,76,196,880,810,510,-66,58],
  quat:[1094,346,442,562,1317,699,-26,34]
 }
 for(const [k,[x,y,w,h,hx,hy,angle,length]] of Object.entries(specs)){
  const a=crop(arms,x,y,w,h),g=aligned()
  const z=length*997/90/(k==='but'?685:h)
  g.save();g.translate(['kiem','dao','thuong','truong'].includes(k)?85:94,524);g.rotate(angle*Math.PI/180);g.scale(['truong','kiem','dao'].includes(k)?z*.77:z,z);g.drawImage(a,x-hx,y-hy);g.restore()
  save('parts/weapon/'+k+'/ready-3q',g)
  const fingers=aligned()
  fingers.translate(['kiem','dao','thuong','truong'].includes(k)?87:91,523)
  fingers.rotate(({but:-16,quat:-12,cung:-36,dao:16,kiem:16,thuong:4,truong:4})[k]*Math.PI/180)
  fingers.scale(1.13,1.01)
  polygon(fingers,[[-25,-18],[2,-17],[8,-23],[15,-22],[22,-12],[23,23],[-24,31]])
  fingers.clip()
  fingers.drawImage(grip,-138,-412)
  save('parts/grip/'+k+'/ready-3q',fingers)
  icon('weapon/'+k,a,k==='quat'?0:43)
 }
 return out
}
