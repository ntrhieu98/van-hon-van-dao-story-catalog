import { readdirSync, readFileSync, writeFileSync } from 'node:fs'
const root = new URL('../assets/imagegen/sheets/characters/ban-thu/', import.meta.url)
const files = {}
for (const dir of readdirSync(root).filter(d => /^v4-nam-\d+(-kiem)?$/.test(d)).sort()) {
  for (const file of readdirSync(new URL(dir+'/', root)).sort()) {
    if (!/\.(png|gif)$/i.test(file)) continue
    const key = dir.slice(7)+'/'+file
    files[key] = 'data:image/'+file.split('.').pop()+';base64,'+readFileSync(new URL(dir+'/'+file,root)).toString('base64')
  }
}
const trials = new URL('../assets/imagegen/hieu-ung/', import.meta.url)
for (const dir of ['nong-san-1','quai-v4-5/mob4-desert-2','quai-v4-5/mob4-desert-0','quai-v4-5/boss4-11']) {
  const folder = new URL(dir+'/', trials)
  for (const file of readdirSync(folder).sort()) {
    if (file === 'sheet.png' || !/\.(png|gif)$/.test(file)) continue
    if (dir.startsWith('quai-') && !/^(?:(?:idle|run|windup|attack|hurt|down|so-sanh)\.png|(?:move|attack|down)\.gif)$/.test(file)) continue
    files[dir.split('/').at(-1)+'/'+file] = 'data:image/'+file.split('.').pop()+';base64,'+readFileSync(new URL(file,folder)).toString('base64')
  }
}
const page = readFileSync(new URL('v4.html',import.meta.url),'utf8')
writeFileSync(new URL('../catalog/duyet-v4.html',import.meta.url),page.replace('/*FILES*/',()=>JSON.stringify(files)))
console.log(Object.keys(files).length, 'images')
