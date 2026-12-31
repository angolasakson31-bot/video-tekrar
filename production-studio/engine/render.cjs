// node render.cjs onizleme FILM.json KLASOR [genislik] | kareler FILM.json KLASOR parca toplam SAHNE,SAHNE | kamera FILM.json CIKTI.json | anlar FILM.json - genislik
const { ac } = require('./tarayici.cjs'), fs = require('fs'), path = require('path'); const [, , mod, fj, out, a, b, sec] = process.argv;
(async () => {
  const F = JSON.parse(fs.readFileSync(fj)), w = mod === 'kareler' ? 1080 : +(a || 360), m = await ac(F, w, Math.round(w * 16 / 9)), { pg } = m;
  const al = async (t, f) => { const d = await pg.evaluate(t => kare(t), t); fs.writeFileSync(f + '.tmp', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(f + '.tmp', f); };
  if (mod === 'kamera') fs.writeFileSync(out, JSON.stringify(await pg.evaluate('kameraDokum()'), null, 1));
  else if (mod === 'onizleme') { fs.mkdirSync(out, { recursive: true }); for (const s of F.sahneler) for (const [n, k] of [['a', .05], ['b', .5], ['c', .95]]) await al(s.bas + (s.bit - s.bas) * k, path.join(out, s.id + n + '.jpg')); }
  else if (mod === 'anlar') for (const [t, f] of F.anlar) await al(t, f);
  else { const S = new Set(sec.split(',')), L = []; for (const s of F.sahneler) if (S.has(s.id)) { const k = path.join(out, s.id); fs.mkdirSync(k, { recursive: true }); for (let i = s.k0; i < s.k1; i++) L.push([(i + .5) / F.fps, path.join(k, String(i - s.k0).padStart(5, '0') + '.jpg')]); } for (let i = +a; i < L.length; i += +b) if (!fs.existsSync(L[i][1])) await al(...L[i]); }
  if (m.hata.length) { console.error('MOTOR HATASI', m.hata.slice(0, 3)); process.exitCode = 1; } await m.kapat();
})().catch(e => { console.error('HATA', e.message.split('\n')[0]); process.exit(1); });
