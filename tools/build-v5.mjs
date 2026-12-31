// Build only in the private review directory. Usage: node tools/build-v5.mjs <directory> [--check]
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { inventory } from './v5-inventory.mjs';

const [out, flag] = process.argv.slice(2);
assert(out && (!flag || flag === '--check'), 'Usage: node tools/build-v5.mjs <directory> [--check]');
const dir = fs.realpathSync(out);
const root = fileURLToPath(new URL('../', import.meta.url));
assert(!dir.startsWith(root) && dir + path.sep !== root, 'Choose a directory outside the public repository');
const input = file => JSON.parse(fs.readFileSync(path.join(dir, file), 'utf8'));
const data = inventory();
const { clips, classes, buttons, legacy } = input('sprites.json');
const prompts = input('prompts.json');
const promptIndex = new Map();
for (const {sheet, ids, prompt} of prompts) {
  assert(sheet && prompt.trim(), 'Missing prompt');
  for (const id of ids) {
    if (!promptIndex.has(id)) promptIndex.set(id, []);
    promptIndex.get(id).push(sheet);
  }
}
const assets = new Set();
function requireArt(key) {
  assert(/^[\w-]+(?:\/[\w-]+)?$/.test(key), key);
  const file = path.join(dir, 'art', key + '.webp');
  assert(fs.statSync(file).size > 0, file);
  assets.add(key);
}
const variants = ['player-f-sheet','player-m-sheet','sample-huyet-minh-sheet','CHR-001-sheet','CHR-603-sheet',
  'bac-da-thap-nhat','CHR-001-spear','soul-card','v4/player-m','v4/khung','v4/chieu','v4/boss'];
variants.forEach(requireArt);
for (const entry of data.entries) {
  const id = entry.reuse || entry.id;
  requireArt(entry.asset || id);
  entry.status = entry.group === 'Mẫu VFX' ? 'reference' : 'draft';
  entry.sheets = promptIndex.get(id) || [];
  assert(entry.sheets.length, 'Missing prompt for ' + id);
  if (clips[id]) entry.atlas = 'atlas/' + id;
  if (['Nhân vật','Đạo Ảnh','Mặc định','NPC','Dân làng','Quái và boss','Tọa kỵ','Mẫu riêng'].includes(entry.group)) {
    assert(clips[id]?.actions.attack.length, id);
    requireArt('portrait/' + id);
  }
}
for (const [key, clip] of Object.entries(clips)) {
  requireArt('atlas/' + key);
  assert(Number.isInteger(clip.cell) && clip.cell > 0 && Number.isInteger(clip.cols) && clip.cols > 0, key);
  assert(clip.ms.length && clip.ms.every(ms => Number.isInteger(ms) && ms > 0), key);
  const sequence = Object.values(clip.actions).flat();
  assert(sequence.every(i => Number.isInteger(i) && clip.ms[i]) && new Set(sequence).size === clip.ms.length, key);
}
for (const targets of Object.values(legacy)) {
  for (const [id, index] of targets) assert(clips[id]?.ms[index], id);
}
const spells = data.entries.filter(e => e.group === 'Chiêu thức');
assert.equal(spells.length, 40);
assert.deepEqual(Object.keys(classes), ['Kiếm','Đao','Thương','Trượng','Quyền','Cung','Quạt','Bút']);
assert.equal(new Set(spells.map(s => s.family)).size, 7);
assert.equal(buttons.length, 45);
buttons.forEach(requireArt);
for (const [row, weapon] of Object.keys(classes).entries()) {
  const csv = new URL('../assets/imagegen/mau/khung-xuong/don-' + classes[weapon] + '.csv', import.meta.url);
  const times = fs.readFileSync(csv, 'utf8').split(/\r?\n/).filter(line => line.startsWith('phai '))
    .map(line => Number(line.split(',')[1]));
  for (const gender of ['m','f']) {
    const actor = clips['player-' + gender + '-' + classes[weapon]];
    assert.deepEqual(actor.actions.attack.map(i => actor.ms[i]), times, weapon);
  }
  for (const [col, key] of ['Thường','Q','W','E','R'].entries()) {
    const found = spells.find(e => e.weapon === weapon && e.key === key);
    assert.equal(found.id, buttons[row * 5 + col]);
    const clip = clips[found.id];
    assert.equal(clip.contact, 4);
    assert.equal(clip.heal, key === 'E' || found.id === 'bach-mach-quy-nguyen');
    assert(clip.contact === found.contact && clip.ms.length === 8 && clip.ms.every(ms => ms === found.frameMs), found.id);
  }
}
const template = fs.readFileSync(new URL('v5.html', import.meta.url), 'utf8');
const payload = JSON.stringify({...data, clips, classes, buttons}).replaceAll('<', '\\u003c');
const files = {
  'index.html': template.replace('/*DATA*/', () => payload),
  'catalog.json': JSON.stringify({...data, assets:[...assets]}, null, 2) + '\n'
};
for (const [file, content] of Object.entries(files)) {
  const target = path.join(dir, file);
  if (flag) assert(fs.readFileSync(target, 'utf8') === content, 'Out of date: ' + file);
  else fs.writeFileSync(target, content);
}
console.log(data.entries.length, 'entries,', assets.size, 'assets,', Object.keys(clips).length, 'atlases');
