// kullanim: node ciz.cjs onizleme KLASOR [w h]  |  node ciz.cjs kareler KLASOR parca toplam
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , mod, out, a, b] = process.argv, FPS = 24;
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(__dirname, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(__dirname) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': { '.html': 'text/html', '.js': 'text/javascript' }[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await br.newPage({ viewport: { width: 400, height: 400 } });
  pg.on('pageerror', e => console.log('HATA', e.message)); pg.on('console', m => { if (m.type() === 'error') console.log('KONSOL', m.text().slice(0, 600)); });
  const oni = mod === 'onizleme', w = oni ? +(a || 360) : 1080, h = Math.round(w * 16 / 9); await pg.goto(`http://localhost:${srv.address().port}/sayfa.html?w=${w}&h=${h}&aa=${oni ? 2 : 4}`); await pg.waitForFunction('window.hazir', null, { timeout: 90000 });
  const Z = JSON.parse(fs.readFileSync(path.join(__dirname, 'zaman.json'))); await pg.evaluate(z => kur(z), Z.satirlar); fs.mkdirSync(out, { recursive: true });
  const al = async (t, f) => fs.writeFileSync(f, Buffer.from((await pg.evaluate(t => kare(t), t)).split(',')[1], 'base64')), t0 = Date.now();
  if (oni) { const c = await pg.evaluate('cekimler()'), sec = b ? b.split(',').map(Number) : c.map(x => x.i); for (const x of c.filter(x => sec.includes(x.i))) for (const [n, k] of [['a', .3], ['b', .85]]) await al(x.bas + (x.bit - x.bas) * k, path.join(out, String(x.i).padStart(2, '0') + n + '.jpg')); }
  else { const N = Math.ceil(Z.sure * FPS); for (let i = +a; i < N; i += +b) { const f = path.join(out, String(i).padStart(5, '0') + '.jpg'); if (!fs.existsSync(f)) await al(i / FPS, f); if (i % 100 === 0) console.log(i, N, ((Date.now() - t0) / 1000).toFixed(0)); } }
  console.log('bitti', ((Date.now() - t0) / 1000).toFixed(1)); await br.close(); srv.close();
})();
