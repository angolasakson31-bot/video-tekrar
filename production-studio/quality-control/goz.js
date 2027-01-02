// Denetcinin gozu: sahneyi motorun icinden geometrik olarak olcer (cizim yapmaz, hizlidir).
window.denetle = (id, n = 9, kam = null) => {
  const { T, S, cam, KS, NS, FILM } = __ic, s = FILM.sahneler.find(x => x.id === id), eski = s.camera; if (kam) s.camera = kam;
  const rc = new T.Raycaster(), out = [], v = new T.Vector3(), kim = o => { while (o) { if (o.userData.kimlik) return o.userData.kimlik; o = o.parent; } return null; };
  window.__savurYok = true; try { for (let i = 0; i < n + 4; i++) {
    const u = i < n ? (i + .5) / n : [.01, .25, .75, .99][i - n], D = durum(s.bas + (s.bit - s.bas) * u), mk = __ic.mekan, L = [], katı = []; const gez = (o) => { if (!o.visible) return; if (o.isMesh && o.material.side !== T.BackSide && !o.material.uniforms && !(o.material.transparent)) { window.__bvh?.(o.geometry); L.push(o); } o.children.forEach(gez); }; S.children.forEach(o => { if (o === mk || Object.values(KS).some(k => k.g === o) || Object.values(NS).includes(o)) gez(o); });
    const c = cam.position.clone(), oz = D.ozne, hedefK = kim(oz), takili = new Set([hedefK, ...(s.props || []).filter(p => p.basta && p.basta === hedefK).map(p => p.id)]), r = { u: +u.toFixed(3), kam: c.toArray().map(x => +x.toFixed(2)) };
    // kamera bir cismin icinde mi / zeminin altinda mi
    r.icinde = null; for (const o of L) { const g = o.geometry; if (!g.boundingBox) g.computeBoundingBox(); v.copy(c); o.worldToLocal(v); const b = g.boundingBox, z = b.getSize(new T.Vector3()); if (Math.min(z.x, z.y, z.z) > .25 && b.containsPoint(v)) { r.icinde = kim(o) + ':' + o.geometry.type; break; } }
    const zem = FILM.varlik[s.location].params.zemin || 0; r.zeminAlti = c.y < zem + .12 && c.z > 0;
    // ozne kadrajda mi, yuzu acik mi
    if (oz) { const nok = []; if (D.kafa) { for (const q of [[0, .68, 0], [-.5, .9, .3], [.5, .9, .3], [-.5, .3, .3], [.5, .3, .3]]) nok.push(D.kafa.localToWorld(new T.Vector3(...q))); } else nok.push(oz.userData.odak ? oz.userData.odak.localToWorld(new T.Vector3(0, 0, 9)) : oz.getWorldPosition(new T.Vector3()));
      let ic = 0, acik = 0; const ek = []; for (const p of nok) { const q = p.clone().project(cam); ek.push([q.x, q.y]); if (Math.abs(q.x) < .97 && Math.abs(q.y) < .97 && q.z < 1) ic++; const y = p.clone().sub(c), m = y.length(); rc.set(c, y.normalize()); rc.far = m - .05; const h = rc.intersectObjects(L, false).find(h => !takili.has(kim(h.object))); if (!h) acik++; else r.engel = kim(h.object); }
      r.kadraj = ic / nok.length; r.acik = acik / nok.length; r.ekran = [(ek[0][0] + 1) / 2, (1 - ek[0][1]) / 2].map(x => +x.toFixed(3)); r.kafaBoy = nok.length > 1 ? +(Math.abs(ek[1][1] - ek[3][1]) / 2).toFixed(3) : 0; }
    if (D.kafa && s.camera.shot !== 'CU' && s.camera.shot !== 'ECU') { const gv = D.kafa.parent; let kp = 0; for (const q of [[-.6, 1.3, 0], [0, 1.3, 0], [.6, 1.3, 0]]) { const p = gv.localToWorld(new T.Vector3(...q)), y = p.sub(c), m = y.length(); rc.set(c, y.normalize()); rc.far = m - .05; const h = rc.intersectObjects(L, false).find(h => !takili.has(kim(h.object))); if (h) { kp++; r.govdeEngel = kim(h.object); } } r.govdeKapali = kp / 3; }
    // isin izgarasi: kadrajda ne var, onu kapatan nesne var mi
    let on = 0, top = 0; const gor = {}, renk = []; rc.far = 800; const md = oz ? c.distanceTo((D.kafa || oz.userData.odak || oz).getWorldPosition(v)) : s.camera.point ? c.distanceTo(v.set(...s.camera.point)) : 1e9;
    for (let y = 0; y < 16; y++) for (let x = 0; x < 9; x++) { rc.setFromCamera({ x: (x + .5) / 4.5 - 1, y: 1 - (y + .5) / 8 }, cam); const h = rc.intersectObjects(L, false)[0]; top++; if (!h) continue; const k = kim(h.object); gor[k] = (gor[k] || 0) + 1; if (k !== hedefK && h.distance < md * .5 && h.point.y > zem + .15) on++; /* zemin engel degildir */ if (k && k.startsWith('CHAR') && h.object.material.color) renk.push([(x + .5) / 9, (y + .5) / 16, h.object.material.color.getHex(), k]); }
    r.on = +(on / top).toFixed(3); r.gor = gor; r.renk = renk; out.push(r);
  } } finally { s.camera = eski; window.__savurYok = false; } return out;
};
