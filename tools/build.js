// Builds a self-contained, view-only menu page from menu.json
const fs = require('fs');
const [menuPath, out] = process.argv.slice(2);
const m = JSON.parse(fs.readFileSync(menuPath, 'utf8'));
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const eur = n => new Intl.NumberFormat('hr-HR', { style: 'currency', currency: 'EUR' }).format(n);
const html = `<!DOCTYPE html>
<html lang="hr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tao of Chef – Jelovnik</title>
<style>
:root{--red:#b3261e;--ink:#1d1b1a;--muted:#6b6560;--bg:#faf7f2;--line:#e8e2d9}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
header{background:var(--ink);color:#fff;text-align:center;padding:22px 16px}header h1{margin:0;font-size:1.6rem;letter-spacing:1px}header p{margin:4px 0 0;opacity:.7;font-size:.9rem}
nav{position:sticky;top:0;background:var(--bg);display:flex;gap:8px;overflow-x:auto;padding:10px 14px;border-bottom:1px solid var(--line)}
nav a{white-space:nowrap;text-decoration:none;color:var(--ink);border:1px solid var(--line);background:#fff;padding:6px 12px;border-radius:999px;font-size:.9rem}
main{max-width:680px;margin:0 auto;padding:6px 16px 40px}
.banner{background:#fff4d6;border:1px solid #f0d58a;padding:8px 12px;border-radius:8px;font-size:.85rem;margin-top:12px}
h2{color:var(--red);margin:26px 0 6px;font-size:1.15rem;scroll-margin-top:60px}
.item{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px dashed var(--line)}
.name{font-weight:600}.desc{color:var(--muted);font-size:.85rem;margin-top:2px}.price{font-weight:600;white-space:nowrap}
.tags span{font-size:.7rem;background:#f2ece3;border-radius:4px;padding:1px 6px;margin-right:4px}
.note{color:var(--muted);font-size:.85rem;font-style:italic;margin-bottom:4px}
footer{text-align:center;color:var(--muted);font-size:.85rem;padding:20px}
</style></head><body>
<header><h1>Tao of Chef</h1><p>Jelovnik</p></header>
<nav>${m.categories.map((c,i)=>`<a href="#c${i}">${esc(c.name)}</a>`).join('')}</nav>
<main>
${m.placeholder ? '<div class="banner">Sample menu: the real dishes and prices are coming soon.</div>' : ''}
${m.categories.map((c,i)=>`<h2 id="c${i}">${esc(c.name)}</h2>${c.note?`<div class="note">${esc(c.note)}</div>`:""}
${c.items.filter(it=>it.available!==false).map(it=>`<div class="item"><div><div class="name">${esc(it.name)}</div>${it.description?`<div class="desc">${esc(it.description)}</div>`:''}${(it.tags||[]).length?`<div class="tags">${it.tags.map(t=>`<span>${esc(t)}</span>`).join('')}</div>`:''}</div><div class="price">${eur(it.price)}</div></div>`).join('\n')}`).join('\n')}
</main>
<footer>Za narudžbu pozovite konobara. Hvala!</footer>
</body></html>`;
fs.writeFileSync(out, html);
console.log('wrote', out);
