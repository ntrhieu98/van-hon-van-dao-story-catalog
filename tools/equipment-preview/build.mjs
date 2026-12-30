import {readFileSync as read,writeFileSync as write,readdirSync} from 'node:fs'
import {stripTypeScriptTypes} from 'node:module'
import {fileURLToPath} from 'node:url'
import {join} from 'node:path'
const dir=fileURLToPath(new URL('.',import.meta.url))
const b6=process.argv.includes('--b6')
const out=join(dir,'../../assets/imagegen/sheets/characters/ban-thu',b6?'b6-trang-bi-29':'b5-vien-29')
const source=n=>read(join(dir,n),'utf8')
const bundle={}
for(const k of readdirSync(out,{recursive:true})){
 if(k.endsWith('.webp')&&/^(scene\.webp|icons\/|parts\/)/.test(k))bundle[k]=read(join(out,k)).toString('base64')
}
if(!bundle['scene.webp'])throw Error('Run prepare.py before building the preview')
const js=stripTypeScriptTypes(source('equipment.ts')).replace(/^export /gm,'')
const app='const b6='+b6+';const bundle='+JSON.stringify(bundle)+';\n'+js+'\n'+source('app.js')
write(join(out,'index.html'),source('preview.html').replaceAll('B5',b6?'B6':'B5').replace('/*PAYLOAD*/',()=>app))
