import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseFrontmatter } from '../docs/story/tools/lib/frontmatter.mjs';

const root = fileURLToPath(new URL('../', import.meta.url));
const read = file => fs.readFileSync(path.join(root, file), 'utf8').replaceAll('\r', '');
const json = file => JSON.parse(read('data/' + file + '.json'));
const story = file => read('docs/story/' + file + '.md');
const clean = s => s.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/[*\x60]/g, '').trim();
const slug = s => s.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replaceAll('đ', 'd')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const rows = text => text.split('\n').filter(line => line.startsWith('| ')).map(line => line.slice(1, -1).split('|').map(clean));
const section = (body, n) => clean(body.split(new RegExp('^## ' + n + '\\..*$', 'm'))[1].split(/^## /m)[0]);

function doc(file) {
  const result = parseFrontmatter(read('docs/story/' + file));
  if (!result || result.errors.length) throw Error('Invalid source ' + file);
  return { ...result.data, body: result.body, file };
}

function docs(folder, prefix) {
  return fs.readdirSync(path.join(root, 'docs/story', folder), { recursive: true })
    .filter(file => path.basename(file).startsWith(prefix) && file.endsWith('.md'))
    .map(file => doc(folder + '/' + file)).sort((a, b) => a.id.localeCompare(b.id));
}

export function inventory() {
  const game = json('v5/game');
  const cast = json('characters').sprites;
  const entries = [];
  const ids = new Set();
  function add(group, id, name, detail, extra = {}) {
    if (!/^[\w.-]+$/.test(id) || ids.has(id) || !name || !detail) throw Error('Invalid or duplicate entry ' + id);
    ids.add(id);
    const item = {group, id, name, detail, ...extra};
    entries.push(item);
    return item;
  }
  add('Mặc định', 'player-m', 'Nam mặc định', 'B7 · áo trắng xanh, kiếm ngọc, tóc buộc cao.');
  add('Mặc định', 'player-f', 'Nữ mặc định', 'B7 · hồng đào, trâm mẫu đơn, dải lụa, hài trắng.');
  add('Mẫu riêng', 'sample-huyet-minh', 'Huyết Minh', 'Ma tu trong prompt mẫu, hắc bào viền đỏ, hỏa long trên tay.');
  const characters = docs('characters','CHR-');
  const names = new Map(characters.map(c => [c.name, c.id]));
  for (const c of characters) {
    add('Nhân vật', c.id, c.name, [c.gender, c.age && c.age + ' tuổi', c.species, section(c.body, 5)].filter(Boolean).join(' · '),
      {source:c.file, chapters:c.chapters, sprite:cast[c.id], weapons:c.weapons});
    const powers = section(c.body, 12);
    const power = (key, name, text) => add('Hồn kỹ', c.id + '-' + key, name, c.name + ' · ' + text, {source:c.file, owner:c.id});
    for (const [ring, name, ...effect] of rows(powers)) {
      if (/^\d/.test(ring)) power(slug(ring), name, effect.join(' · '));
    }
    for (const match of powers.matchAll(/^- Vòng ([\d –-]+) · ([^·\n]+) · (.+)$/gm)) {
      if (!match[2].includes('→')) power(slug(match[1]), match[2], match[3]);
    }
    if (c.id === 'CHR-106' || c.id === 'CHR-801') {
      for (const m of powers.matchAll(/^- (.+?)(?: · |: )(.+)$/gm)) power(slug(m[1]),m[1],m[2]);
    }
  }
  for (const [chapter, crowd] of Object.entries(json('crowds'))) {
    for (const {name, sprite} of crowd) {
      const role = name.replace(/ \d+$/, '');
      const id = 'crowd-' + slug(role);
      const entry = entries.find(e => e.id === id) || add('Dân làng', id, role, 'Quần chúng theo nghề, trang phục bình dân và đạo cụ cầm tay.', {variants:[]});
      entry.variants.push({chapter, sprite, name});
    }
  }
  for (const [key, name, role, map] of game.npcs) add('NPC', key, name, role + ' · ' + map, {key, reuse:names.get(name)});
  for (const [key, name] of game.shadows) {
    if (!names.has(name)) throw Error('Unknown Đạo Ảnh ' + name);
    add('Đạo Ảnh','shadow-' + slug(key),name,'Mã lưu · ' + key,{key, reuse:names.get(name)});
  }
  const locations = doc('world/world-map.md').locations;
  for (const loc of locations) {
    const map = game.maps.find(([,name]) => name === loc.name);
    add('Địa điểm',loc.id,loc.name,[loc.region, loc.kind, loc.controller, 'Nguy hiểm ' + loc.danger + '/5'].join(' · '),{key:map?.[0]});
  }
  for (const [key, name] of game.maps) {
    if (!locations.some(loc => loc.name === name)) add('Địa điểm','map-' + key,name,'Khu vực game · ' + key,{key});
  }
  for (const [name, {boss, spawns, texture}] of Object.entries(game.mobs)) {
    add('Quái và boss','mob-' + slug(name),name,boss ? 'Thủ lĩnh' : 'Quái thường',{spawns, texture});
  }
  const bestiary = read('data/sections/06-hon-thu.html').split('</table>')[0];
  for (const m of bestiary.matchAll(/<tr><td><b>([^<]+)<\/b>(.*?)<\/tr>/g)) {
    const detail = m[2].split('<img')[0].replace(/<[^>]+>/g, ' ').trim();
    const mob = entries.find(e => e.id === 'mob-' + slug(m[1]));
    if (mob) mob.detail += ' · ' + detail;
    else add('Quái và boss','mob-' + slug(m[1]),m[1],detail);
  }
  for (const name of game.mounts) add('Tọa kỵ','mount-' + slug(name),name,'Tọa kỵ · để trống chỗ ngồi và điểm đặt chân.');
  for (const [key, name, slot] of game.items) add('Vật phẩm','item-' + slug(key),name,slot,{key});
  for (const [id, name, tier, element, note] of rows(story('systems/weapons').split('### 3.2')[0])) {
    if (id.startsWith('WPN-')) add('Binh khí',id,name,[tier,element,note].join(' · '));
  }
  for (const w of docs('weapons','WPN-')) {
    add('Thần binh',w.id,w.name,[w.form,w.element,w.style].join(' · '),{source:w.file});
    for (const skill of w.kit) {
      add('Kỹ năng thần binh',w.id + '-' + slug(skill.name),skill.name,w.name + ' · ' + skill.text,{owner:w.id,source:w.file,fx:skill.fx});
    }
  }
  for (const [id,name,slot,detail] of rows(story('systems/artifacts'))) {
    if (/^(SEC|FAC)-/.test(id)) add('Pháp bảo','relic-' + id,name,[id,slot,detail].join(' · '));
  }
  const souls = story('systems/martial-souls');
  for (const m of souls.matchAll(/^- \*\*(MS-\d+) · (.+?)\*\* (.+)$/gm)) add('Võ hồn',m[1],m[2],clean(m[3]).slice(0,220));
  for (const [id,name,...traits] of rows(souls)) {
    if (id.startsWith('MS-G')) add('Võ hồn',id,name,traits.join(' · '));
  }
  for (const [core,...variants] of rows(story('systems/soul-skills'))) {
    if (!/^C\d\d /.test(core)) continue;
    variants.forEach((effect,i) => {
      const beast = ['Tuyết Lang','Sa Hạt','Băng Giáp Tê'][i];
      add('Hồn kỹ mẫu',core.slice(0,3) + '-' + slug(beast),core.slice(4) + ' · ' + beast,effect);
    });
  }
  const spells = read('data/sections/05-skills.html').split('id="spell-stills"')[1].split('</section>')[0];
  const motifs = json('v5/skills');
  for (const group of spells.split('<h5>').slice(1)) {
    const [weapon,element] = group.split('</h5>')[0].split(' · ');
    for (const m of group.matchAll(/data-img="([^"]+)-4".*?<b>(.*?)<\/b> · ([^<]+)/g)) {
      const [,id,key,name] = m;
      const [family, design] = motifs[id] || [];
      if (!design) throw Error('Missing VFX ' + id);
      const frameMs = key === 'Thường' ? 50 : key === 'R' ? 125 : 75;
      add('Chiêu thức',id,name,[weapon,element,key,design].join(' · '),{weapon,key,family,frameMs,contact:4});
    }
  }
  const refs = json('v5/references');
  for (const [id, [name,prompt]] of Object.entries(refs)) add('Mẫu VFX',id,name,prompt);
  for (const skill of entries.filter(e => e.group === 'Chiêu thức')) {
    if (!refs[skill.family]) throw Error('Missing family ' + skill.family);
  }
  for (const [file,prefix,group] of [['factions','SEC-','Tông môn'],['factions','FAC-','Thế lực'],['side-stories/world-events','WE-','Sự kiện'],['main-story','chapter-','Chương']]) {
    for (const d of docs(file,prefix)) add(group,d.id,d.name || d.title,d.summary || d.trigger || d.title || d.name,{source:d.file});
  }
  for (const [id, name, ...stats] of rows(story('systems/cultivation-realms'))) {
    if (/^RLM-\d+$/.test(id)) add('Cảnh giới', id, name, stats.at(-1), {source:'systems/cultivation-realms.md'});
  }
  for (const [name, years, color, place] of rows(story('systems/soul-rings')).slice(1,7)) {
    add('Hồn hoàn', 'ring-' + slug(name), name, [color,years,place].join(' · '), {source:'systems/soul-rings.md'});
  }
  const techniques = story('systems/cultivation-techniques');
  for (const [id, name, effect, moves] of rows(section(techniques, 3)).slice(1)) {
    if (name !== '–') add('Công pháp', 'manual-' + id, name, [id,effect,moves].join(' · '), {source:'systems/cultivation-techniques.md'});
  }
  for (const [name, ...info] of rows(section(techniques, 4)).slice(1)) {
    add('Công pháp', 'manual-' + slug(name), name, info.join(' · '), {source:'systems/cultivation-techniques.md'});
  }
  const classes = ['Kiếm','Đao','Thương','Trượng','Quyền','Cung','Quạt','Bút'];
  for (const [key, name, grade] of game.items) {
    if (!key.endsWith(' Binh')) continue;
    for (const weapon of classes) {
      add('Vũ khí rơi', 'drop-' + slug(key + '-' + weapon), name.replace(/ Binh$/, ' ' + weapon), grade, {key,weapon});
    }
  }
  const menu = ['Chợ','Cửa hàng','Đạo Ảnh','Động phủ','Hằng ngày','Nông trại','Phím tắt','Tài khoản','Thời trang','Thú bạn','Thú cưỡi','Tông bang','Treo máy','Xếp hạng','Túi đồ','Kỹ năng'];
  for (const name of menu) {
    const key = name === 'Hằng ngày' ? 'hang-ngay' : slug(name);
    add('Giao diện', 'menu-' + key, name, 'Biểu tượng menu', {asset:'menu/' + key});
  }
  for (const [key,name] of [['khung','Khung ngọc'],['boss','Thanh máu boss'],['chieu','Thanh chiêu']]) {
    add('Giao diện', 'hud-' + key, name, 'HUD', {asset:'giao-dien/' + key});
  }
  const novella = characters.find(c => c.id === 'CHR-603').body.split('### Ngoại truyện · ')[1].split('\n## ')[0].trim();
  return {gameRevision:game.revision,entries,novella};
}
