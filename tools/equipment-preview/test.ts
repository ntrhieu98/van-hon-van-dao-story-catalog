import test from 'node:test'
import assert from 'node:assert/strict'
import {emptySlots, equip, totals, resolveRenderLayers, slots, iconPath, partPath, type Item} from './equipment.ts'
const empty=emptySlots()
const ring:Item<'ring'>={slot:'ring',itemId:'jade',instanceId:'1',name:'Ngọc',stats:{hp:40}}
const sword:Item<'weapon'>={...ring,slot:'weapon',visual:true,itemId:'jian'}
test('12 slots and six ordered layers',()=>{
 assert.equal(slots.length,12)
 assert.deepEqual(resolveRenderLayers(empty).map(x=>x.slot),['back','body','robe','headwear','weapon','vfx'])
 assert.deepEqual(resolveRenderLayers(empty).map(x=>x.path),[null,'parts/body/default/a-3q.webp','parts/robe/default/a-3q.webp',null,null,'vfx/idle'])
})
test('two copies, one icon, no duplicate instance or wrong slot',()=>{
 const a=equip(empty,'ring1',ring)
 assert.throws(()=>equip(a,'ring2',ring))
 // @ts-expect-error A ring cannot fill the weapon slot.
 assert.throws(()=>equip(a,'weapon',ring))
 const b=equip(a,'ring2',{...ring,instanceId:'2'})
 assert.equal(iconPath(b.ring2!),iconPath(ring))
 assert.deepEqual(totals(b),{atk:0,hp:80})
 assert.deepEqual(resolveRenderLayers(b),resolveRenderLayers(empty))
 assert.equal(totals(equip(b,'ring1',null)).hp,40)
 assert.equal(empty.ring1,null)
})
test('absent visual, missing files, reset pose and independent effects',()=>{
 const a=equip(equip(empty,'weapon',sword),'robe',{...ring,instanceId:'3',slot:'robe'})
 const missing=resolveRenderLayers(a,{available:new Set(),effects:false})
 assert.equal(missing[4].path,null)
 assert.ok(missing[4].fallback && missing[2].fallback)
 assert.equal(missing[2].path,partPath('robe','default','a-3q'))
 assert.equal(missing[5].path,null)
 for(const state of ['cultivation','combat','idle'] as const){
   const l=resolveRenderLayers(a,{state})
   assert.equal(l[4].path,'parts/weapon/jian/ready-3q.webp')
   assert.equal(l[5].path,'vfx/'+state)
 }
 assert.throws(()=>iconPath({...ring,itemId:'../bad'}))
})
