export const visualSlots = ['weapon', 'robe', 'headwear', 'back'] as const
export const statSlots = ['offhand', 'belt', 'bracer', 'boots', 'ring1', 'ring2', 'necklace', 'pendant'] as const
export const slots = [...visualSlots, ...statSlots] as const
export type VisualSlot = typeof visualSlots[number]
export type Slot = typeof slots[number]
export type Kind<S extends Slot = Slot> = S extends 'ring1' | 'ring2' ? 'ring' : S
export type State = 'idle' | 'cultivation' | 'combat'
export type Stats = { atk: number; hp: number }
export type Item<K extends Kind = Kind> = K extends Kind ? Readonly<{
  itemId: string
  instanceId: string
  name: string
  slot: K
  stats: Readonly<Partial<Stats>>
  visual?: K extends VisualSlot ? boolean : never
}> : never
export type EquippedSlots = { [S in Slot]: Item<Kind<S>> | null }
export function emptySlots(): EquippedSlots {
  return { weapon:null, robe:null, headwear:null, back:null, offhand:null, belt:null,
    bracer:null, boots:null, ring1:null, ring2:null, necklace:null, pendant:null }
}
export function kind(s: Slot): Kind {
  return s === 'ring1' || s === 'ring2' ? 'ring' : s
}
export function equip<S extends Slot>(current: EquippedSlots, s:S, item: EquippedSlots[NoInfer<S>]): EquippedSlots {
  if (!slots.includes(s) || (item && item.slot !== kind(s))) throw Error('Sai ô trang bị')
  if (item && slots.some(k=> k!==s && current[k]?.instanceId===item.instanceId)) throw Error('Vật phẩm đang được đeo')
  return {...current,[s]:item}
}
export function totals(current: EquippedSlots): Stats {
  return slots.reduce((sum,s)=>{
    const stats=current[s]?.stats
    return {atk:sum.atk+(stats?.atk??0),hp:sum.hp+(stats?.hp??0)}
  },{atk:0,hp:0})
}
export type Pose = 'a-3q' | 'ready-3q'
export const anchor = {width: 800, height: 1080, foot: [400,1000]} as const
export const order=['back','body','robe','headwear','weapon','vfx'] as const
export type Layer = {slot:typeof order[number]; path:string|null; fallback:boolean}
function id(s:string) {
  if(!/^[a-z0-9][a-z0-9_-]*$/i.test(s)) throw Error('Mã vật phẩm không hợp lệ')
  return s
}
export const iconPath=(i:Item)=>`icons/${i.slot}/${id(i.itemId)}.webp`
export const partPath=(s:VisualSlot|'body',itemId:string,pose:Pose)=>`parts/${s}/${id(itemId)}/${pose}.webp`
type Options={ state?:State; effects?:boolean; pose?:Pose; available?:ReadonlySet<string> }
export function resolveRenderLayers(equipped: EquippedSlots, options: Options={}): Layer[] {
  const {state='idle',effects=true,available}=options
  const has=(path:string)=>!available||available.has(path)
  const w=equipped.weapon
  const pose=options.pose??(w?.visual && has(partPath('weapon',w.itemId,'ready-3q'))?'ready-3q':'a-3q')
  return order.map((slot): Layer=>{
    if(slot==='vfx') return {slot,path:effects?'vfx/'+state:null,fallback:false}
    if(slot==='body') return {slot,path:partPath(slot,'default',pose),fallback:false}
    const item=equipped[slot]
    const path=item?.visual?partPath(slot,item.itemId,pose):null
    if(path && has(path)) return {slot,path,fallback:false}
    return {slot,path:slot==='robe'?partPath('robe','default',pose):null,fallback:!!item}
  })
}
