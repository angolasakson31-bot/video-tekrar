// Ortak: yerel sunucu + basliksiz tarayici + motoru film.json ile acar
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), KOK = path.join(__dirname, '..');
exports.ac = async (film, w = 1080, h = 1920, ek = []) => {
  const srv = http.createServer((q, r) => { const f = path.join(KOK, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(KOK) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': { '.html': 'text/html', '.js': 'text/javascript' }[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await br.newPage({ viewport: { width: 300, height: 300 } }), hata = [];
  pg.on('pageerror', e => hata.push(e.message)); pg.on('console', m => { if (m.type() === 'error') hata.push(m.text().slice(0, 900)); });
  await pg.goto(`http://localhost:${srv.address().port}/engine/sayfa.html?w=${w}&h=${h}`); await pg.waitForFunction('window.hazir', null, { timeout: 60000 }).catch(e => { throw Error('motor acilmadi: ' + hata.join(' | ')); });
  for (const f of ek) await pg.addScriptTag({ path: f }); if (film) await pg.evaluate(f => kur(f), film);
  return { pg, hata, kapat: async () => { await br.close(); srv.close(); } };
};
