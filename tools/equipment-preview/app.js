const $=s=>document.querySelector(s)
const names={weapon:'Vũ khí',robe:'Y phục',headwear:'Mão',back:'Sau lưng',offhand:'Phụ khí',belt:'Yêu đới',bracer:'Hộ uyển',boots:'Hài',ring1:'Nhẫn 1',ring2:'Nhẫn 2',necklace:'Hạng liên',pendant:'Ngọc bội'}
const stock=[]
function add(slot,itemId,name,atk,hp,visual=false){
 const item={slot,itemId,name,stats:{atk,hp},instanceId:'test-'+stock.length}
 if(visualSlots.includes(slot))item.visual=visual
 stock.push(item);return item
}
const start=emptySlots()
for(const [slot,itemId,name,atk,hp] of [
 ['weapon','but','Bút Thanh Phong',84,0],['robe','snow','Bạch Vân Bào',0,380],
 ['headwear','lotus','Liên Hoa Quan',12,70],['back','crane','Hạc Vũ',18,90],
 ['offhand','compass','Lưỡng Nghi Bàn',26,0],['belt','jade','Đai Thanh Ngọc',0,85],
 ['bracer','bamboo','Trúc Ảnh',14,40],['boots','night','Dạ Hành',0,65],
 ['ring1','spring','Bích Thủy',17,0],['ring2','dusk','Tử Vân',11,33],
 ['necklace','ruby','Hồng Liên',10,50],['pendant','peace','Bình An',0,95]
])start[slot]=add(kind(slot),itemId,name,atk,hp,true)
for(const [id,name,atk] of [['kiem','Kiếm Thanh Sương',88],['dao','Đao Vân Thiết',94],['thuong','Thương Hồng Anh',92],['truong','Trượng Nguyệt Ảnh',79],['cung','Cung Trúc Ngọc',80],['quat','Quạt Sơn Hà',76]])add('weapon',id,name,atk,0,true)
if(b6){add('back','jian','Phi Kiếm',25,42,true);add('headwear','flame','Tử Kim Quan',21,35,true)}
add('robe','mist','Tử Vân Bào',8,300,true)
add('robe','plain','Áo vải',0,30)
add('weapon','unknown','Bút tập viết',4,0,true)
const images={},available=new Set()
const C=$('canvas').getContext('2d')
const slotsLeft=['weapon','headwear','offhand','bracer','ring1','necklace']
let state='idle',sel='weapon',worn={...start},layers=[]
const norm=i=>[i.stats.atk?'+'+i.stats.atk+' công':'',i.stats.hp?'+'+i.stats.hp+' sinh lực':''].filter(Boolean).join(' · ')
const isVisual=s=>visualSlots.includes(s)
function tile(s,i){
 const fallback=stock.find(x=>x.slot===kind(s))
 const path=i&&available.has(iconPath(i))?iconPath(i):iconPath(fallback)
 return '<i><img alt="" class="'+(i?'':'empty')+'" src="'+(images[path]?.src??'')+'"></i>'
}
function choose(s){
 sel=s;refresh();$('#items').scrollTop=0
 if(innerWidth<=760)$('aside').scrollIntoView({block:'nearest'})
}
function refresh(){
 const item=worn[sel],stats=totals(worn)
 $('#count').textContent=slots.filter(s=>worn[s]).length+' / 12'
 $('#atk').textContent='+'+stats.atk;$('#hp').textContent='+'+stats.hp
 $('#type').textContent=isVisual(sel)?'◆ Ngoại hình':'Chỉ số'
 $('#title').textContent=names[sel];$('#current').textContent=item?.name??'Ô trống'
 $('#desc').textContent=sel==='belt'?'Đai trên nhân vật thuộc y phục. Ô này chỉ tăng chỉ số.':
  sel==='robe'?'Áo, quần và đai được thay cùng nhau.':kind(sel)==='ring'?'Hai nhẫn phải là hai vật phẩm riêng.':
  isVisual(sel)?'Chọn vật phẩm để thử trên nhân vật.':'Chỉ cộng chỉ số, giữ nguyên hình nhân vật.'
 for(const s of slots){
  const el=$('#slot-'+s)
  el.setAttribute('aria-pressed',s===sel)
  el.setAttribute('aria-label',names[s]+' · '+(worn[s]?.name??'Trống'))
  el.innerHTML=tile(s,worn[s])+'<span>'+names[s]+'</span>'
 }
 const list=$('#items')
 list.replaceChildren()
 for(const i of stock.filter(x=>x.slot===kind(sel))){
  const btn=document.createElement('button'),active=i===item,other=slots.find(s=>s!==sel&&worn[s]?.instanceId===i.instanceId)
  btn.className='option';btn.setAttribute('aria-pressed',active)
  btn.disabled=!!other
  btn.innerHTML=tile(sel,i)+'<span>'+i.name+'<small>'+norm(i)+'</small></span><em>'+(active?'Đang đeo':other?names[other]:'Trang bị')+'</em>'
  btn.onclick=()=>{
   const y=list.scrollTop,index=[...list.children].indexOf(btn)
   worn=equip(worn,sel,i);refresh();list.scrollTop=y
   list.children[index].focus({preventScroll:true})
  }
  list.append(btn)
 }
 $('#remove').disabled=!item
 layers=resolveRenderLayers(worn,{state,effects:$('#vfx').checked,available})
 $('#notice').textContent=layers.filter(l=>l.fallback).map(l=>names[l.slot]+(l.slot==='robe'?' dùng mẫu mặc định.':' thiếu hình, đã ẩn lớp.')).join(' ')
 document.querySelectorAll('[data-mode]').forEach(btn=>btn.setAttribute('aria-pressed',btn.dataset.mode===state))
 draw(performance.now())
}
function aura(t){
 const combat=state==='combat',power=state==='cultivation'
 C.save();C.translate(500,965);C.scale(1,.265)
 C.strokeStyle=combat?'#ffbb76':'#91ffeb';C.lineWidth=3
 C.shadowBlur=13;C.shadowColor=C.strokeStyle
 C.globalAlpha=state==='idle'?.33:.85
 for(let k=0;k<(power?3:2);k++){
  C.rotate(t*.00024+k*2);C.beginPath();C.arc(0,0,230+k*23,0,6.06);C.stroke()
 }
 C.restore()
 C.save()
 C.fillStyle=combat?'#ffd092':'#bafff8'
 C.shadowColor=C.fillStyle;C.shadowBlur=9
 for(let i=0;i<(state==='idle'?9:41);i++){
  const q=(t*(combat?.00048:.00022)+i*.618)%1
  C.globalAlpha=Math.sin(Math.PI*q)*.78
  C.fillRect(500+(i%2?-1:1)*(165+90*Math.sin(i*5.8+q*2)),954-610*q,3,combat?18:6)
 }
 C.restore()
}
function draw(t){
 C.clearRect(0,0,1000,1080)
 C.save();C.translate(500,963);C.scale(1,.2)
 const sh=C.createRadialGradient(0,0,0,0,0,270);sh.addColorStop(0,'#001118eb');sh.addColorStop(1,'#00111800')
 C.fillStyle=sh;C.fillRect(-270,-270,540,540);C.restore()
 for(const l of layers){
  if(!l.path)continue
  if(l.slot==='vfx'){aura(t);continue}
  const covered=b6&&l.slot==='body'&&!layers[2].path.includes('/default/')
  const img=images[covered?l.path.replace('/default/','/covered/'):l.path];if(!img)continue
  C.save()
  if(l.slot==='weapon' && $('#light').checked){
   const warm=['dao','thuong'].includes(worn.weapon.itemId)
   C.shadowColor=warm?'#ffc88ec4':'#81f8ffe0'
   C.shadowBlur=state==='combat'?20:12
   C.filter=b6?(warm?'brightness(1.11)':'saturate(1.17) brightness(1.035)'):'brightness(1.16) contrast(1.06)'
  }
  C.drawImage(img,100,0);C.restore()
  if(b6&&l.slot==='weapon')C.drawImage(images[l.path.replace('/weapon/','/grip/')],100,0)

 }
}
async function init(){
 await Promise.all(Object.entries(bundle).map(async ([k,v])=>{
   const im=new Image();im.src='data:image/webp;base64,'+v
   try{await im.decode();images[k]=im;available.add(k)}catch{}
 }))
 $('.art').style.backgroundImage='url('+images['scene.webp'].src+')'
 for(const s of [...slotsLeft,'robe','back','belt','boots','ring2','pendant']){
  const b=document.createElement('button')
  b.id='slot-'+s;b.className='slot'+(isVisual(s)?' visual':'');b.onclick=()=>choose(s)
  $(slotsLeft.includes(s)?'#left':'#right').append(b)
 }
 $('#remove').onclick=()=>{worn=equip(worn,sel,null);refresh()}
 $('#reset').onclick=()=>{state='idle';sel='weapon';worn={...start};$('#vfx').checked=true;$('#light').checked=true;refresh()}
 document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{state=b.dataset.mode;refresh()})
 $('#vfx').onchange=$('#light').onchange=refresh
 refresh();window.ready=true
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
   let last=0
   requestAnimationFrame(function loop(t){
     if(t-last>33&&$('#vfx').checked){draw(t);last=t}
     requestAnimationFrame(loop)
   })
 }
}
init()
