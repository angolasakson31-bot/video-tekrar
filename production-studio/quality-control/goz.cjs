// node goz.cjs FILM.json SORGU.json  -> stdout JSON.  SORGU: [{id, camera?}]
const { ac } = require('../engine/tarayici.cjs'), fs = require('fs'), path = require('path');
(async () => { const F = JSON.parse(fs.readFileSync(process.argv[2])), Q = JSON.parse(fs.readFileSync(process.argv[3])), m = await ac(F, 90, 160, [path.join(__dirname, 'goz.js')]), o = []; for (const q of Q) o.push(await m.pg.evaluate(q => denetle(q.id, 9, q.camera || null), q)); console.log(JSON.stringify(o)); await m.kapat(); })().catch(e => { console.error('GOZ HATASI', e.message.split('\n')[0]); process.exit(1); });
