import { readFile, writeFile } from 'node:fs/promises';
const manifest = JSON.parse(await readFile(new URL('../manifest.json',import.meta.url)));
const html = `<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ForgeMoji · TheCryptoDonkey</title>
<style>
:root{color-scheme:dark;--bg:#111a20;--panel:#1b2b34;--ink:#f0f7fa;--muted:#b4cbd5;--line:#354f5e;--size:64px}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}body.light{color-scheme:light;--bg:#f5f8fa;--panel:white;--ink:#16303e;--muted:#526d7d;--line:#c6d8e2}main{max-width:1150px;margin:auto;padding:36px 24px}.brand{font-weight:750;letter-spacing:.12em;color:#7fdee4;font-size:13px}h1{font-size:clamp(30px,5vw,52px);line-height:1.1;margin:12px 0}p{color:var(--muted);max-width:800px}.controls{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0}label{display:grid;gap:5px;font-size:13px;color:var(--muted)}input,select,button{font:inherit;background:var(--panel);color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:10px;cursor:pointer}input{cursor:text;max-width:100%;min-width:180px}button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #7fdee4;outline-offset:2px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,max(112px,calc(var(--size) + 24px))),1fr));gap:9px}.tile{display:flex;flex-direction:column;align-items:center;gap:8px;min-height:120px;padding:12px 5px}.tile:hover{border-color:#7fdee4}.tile img{width:var(--size);height:var(--size);max-width:100%;object-fit:contain}.tile span{font-size:12px;color:var(--muted);line-height:1.2}.sample{display:flex;align-items:center;gap:14px;flex-wrap:wrap;border:1px solid var(--line);background:var(--panel);padding:16px;border-radius:16px;margin:20px 0}.sample img{width:32px;height:32px}code{user-select:all;font-size:20px}.count{font-size:14px}footer{margin-top:28px;color:var(--muted);font-size:13px}a{color:#70cdd7}@media(max-width:500px){main{padding:24px 14px}.grid{grid-template-columns:repeat(auto-fit,minmax(min(100%,calc(var(--size) + 18px)),1fr))}.tile{min-height:108px}}
body.light{--accent:#205f70;--focus:#246c7b}
body.light a,body.light .brand{color:var(--accent)}
body.light :focus-visible{outline-color:var(--focus)}
.sample-actions{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.sample-actions a{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px}
.sample-actions a:focus-visible{outline:3px solid var(--focus,#7fdee4);outline-offset:2px}
#copy-status{color:var(--muted);font-size:14px}
#copy-status:not(:empty){flex-basis:100%}
</style><main><div class="brand">FORGESWORN · BY THECRYPTODONKEY</div><h1>Familiar emoji.<br>Our own artwork.</h1><p>Recognisable everyday emoji, illustrated in our own style. Images are bundled locally. Everyday emoji stays ordinary Unicode; project marks use explicit shortcodes. MIT licensed artwork and code, with no graphics service or tracking.</p>
<div class="controls"><label>Find an emoji<input id="search" type="search" placeholder="Happy, thumbs, coffee…"></label><label>Category<select id="category"><option value="">All categories</option></select></label><label>Human skin tone<select id="tone"><option value="0">Yellow / default</option><option value="1">Light</option><option value="2">Medium-light</option><option value="3">Medium</option><option value="4">Medium-dark</option><option value="5">Dark</option></select></label><label>Format<select id="format"><option value="svg" selected>SVG · scalable</option><option value="png">PNG · original</option></select></label><label>Artwork size<select id="size"><option value="32">32 px · chat</option><option value="48">48 px · picker</option><option value="64" selected>64 px · review</option><option value="96">96 px · detail</option><option value="256">256 px · large</option><option value="512">512 px · inspect</option></select></label><button id="theme" type="button">Light background</button></div>
<div class="sample">
  <span>Chat preview</span><img id="selected" alt=""><code id="unicode">👍</code><span id="meaning" aria-live="polite">Thumbs up</span>
  <div class="sample-actions"><button id="copy" type="button">Copy emoji</button><a id="download" download>Download artwork</a></div>
  <span id="copy-status" role="status"></span>
</div>
<p id="count" class="count" role="status"></p><div id="grid" class="grid"></div><section id="brands"><h2>ForgeSworn collection</h2><p>Our project marks, sent as explicit :fs_*: shortcodes. Other clients keep the text when they do not recognise the artwork.</p><div id="brand-grid" class="grid"></div></section><footer>124 Unicode emoji/symbols + 9 ForgeSworn brand shortcodes + 30 human skin-tone variants. Scalable vector reconstructions, original PNG artwork and preserved ForgeSworn marks, released by TheCryptoDonkey / ForgeSworn under MIT. <a href="vector-review.html">Compare SVGs and PNGs</a> · <a href="LICENSE">Licence</a> · <a href="README.md">README</a> · <a href="manifest.json">Manifest</a></footer></main>
<script>
const pack=${JSON.stringify(manifest).replaceAll('<','\\u003c')};
const q = selector => document.querySelector(selector);
const tone = q('#tone'), category = q('#category'), search = q('#search'), format = q('#format');
const unicode = q('#unicode'), copyStatus = q('#copy-status'), download = q('#download');
const grid = q('#grid'), brandGrid = q('#brand-grid');
const localFile = location.protocol === 'file:';
const definitions = new Map(pack.definitions.map(def => [def.emoji, def]));
const normalise = value => value.replace(/[\\uFE0E\\uFE0F]/g, '').toLowerCase();
const bySequence = new Map(pack.artwork.map(art => [normalise(art.emoji), art]));
let selected = definitions.get('👍');

if (localFile) {
  download.removeAttribute('download');
  download.target = '_blank';
  download.rel = 'noopener';
  download.textContent = 'Open artwork';
}

for (const name of new Set(pack.definitions.map(def => def.category))) {
  const option = document.createElement('option');
  option.value = name;
  option.textContent = name === 'forgesworn' ? 'ForgeSworn collection' : name;
  category.append(option);
}

function imageFor(def) {
  const artwork = format.value === 'svg' ? pack.vectorArtwork : pack.artwork;
  const skinTone = def.toneable ? Number(tone.value) : 0;
  return artwork.find(art => art.baseEmoji === def.emoji && art.tone === skinTone);
}

function assetUrl(art) {
  return art.file + '?v=' + art.sha256.slice(0, 12);
}

function select(def) {
  selected = def;
  const art = imageFor(def);
  q('#selected').src = assetUrl(art);
  unicode.textContent = art.emoji;
  q('#meaning').textContent = def.title;
  q('#copy').textContent = def.kind === 'custom' ? 'Copy shortcode' : 'Copy emoji';
  copyStatus.textContent = '';
  download.href = assetUrl(art);
  if (!localFile) download.download = art.file.split('/').at(-1);
}

function render() {
  const needle = normalise(search.value.trim());
  const exact = bySequence.get(needle);
  const list = pack.definitions.filter(def => {
    if (category.value && def.category !== category.value) return false;
    if (exact) return def.emoji === exact.baseEmoji;
    return normalise([def.title, def.emoji, ...def.keywords].join(' ')).includes(needle);
  });
  grid.replaceChildren();
  brandGrid.replaceChildren();
  q('#brands').hidden = !list.some(def => def.kind === 'custom');
  for (const def of list) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'tile';
    const img = document.createElement('img');
    img.src = assetUrl(imageFor(def));
    img.alt = '';
    img.loading = 'lazy';
    const label = document.createElement('span');
    label.textContent = def.title;
    button.append(img, label);
    button.addEventListener('click', () => select(def));
    (def.kind === 'custom' ? brandGrid : grid).append(button);
  }
  q('#count').textContent = list.length === 0 ? 'No matching emoji' : list.length + (list.length === 1 ? ' choice' : ' choices');
  select(selected);
}

for (const element of [tone, category, format]) element.addEventListener('change', render);
search.addEventListener('input', () => {
  const exact = bySequence.get(normalise(search.value.trim()));
  if (exact) {
    const def = definitions.get(exact.baseEmoji);
    if (!category.value || def.category === category.value) {
      selected = def;
      if (exact.tone) tone.value = String(exact.tone);
    }
  }
  render();
});
q('#copy').addEventListener('click', async () => {
  const text = unicode.textContent;
  try {
    await navigator.clipboard.writeText(text);
    copyStatus.textContent = 'Copied ' + text;
  } catch {
    if (unicode.textContent !== text) return;
    const range = document.createRange();
    range.selectNodeContents(unicode);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    copyStatus.textContent = 'Text selected. Use your device’s copy command.';
  }
});
q('#size').addEventListener('change', event => document.documentElement.style.setProperty('--size', event.target.value + 'px'));
q('#theme').addEventListener('click', event => {
  document.body.classList.toggle('light');
  event.target.textContent = document.body.classList.contains('light') ? 'Dark background' : 'Light background';
});
render();
</script></html>`;
await writeFile(new URL('../index.html',import.meta.url),html);
console.log('Built standalone local gallery.');
