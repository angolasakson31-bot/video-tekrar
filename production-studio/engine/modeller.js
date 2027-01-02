// Karakterler, kasaba, deniz, dev ve yavru: hepsi kodla modellenir, hazir varlik yoktur.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';

let _s = 7; export const rnd = (a = 1, b) => { _s = (_s * 16807) % 2147483647; const r = _s / 2147483647; return b === undefined ? r * a : a + r * (b - a); };
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const seg = (x, a, b) => ease((x - a) / (b - a));
const C = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return c; };
const tex = (c, rx = 1, ry = 1, srgb = true) => { const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 4; if (srgb) t.colorSpace = T.SRGBColorSpace; return t; };
export const mat = (color, o = {}) => new T.MeshStandardMaterial({ color, roughness: .75, ...o });
export const rbox = (w, h, d, r = .12, s = 3) => new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
export const mesh = (g, m, x = 0, y = 0, z = 0, p) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; if (p) p.add(o); return o; };

// ---------- dokular ----------
const noiseC = C(256, 256, (g, w, h) => { const d = g.createImageData(w, h); for (let i = 0; i < w * h; i++) { const v = 200 + rnd(55); d.data.set([v, v, v, 255], i * 4); } g.putImageData(d, 0, 0); });
export const kumasBump = tex(noiseC, 2, 2, false);
const plank = C(512, 512, (g, w, h) => { for (let i = 0; i < 6; i++) { const l = rnd(30, 40); g.fillStyle = `hsl(24,38%,${l}%)`; g.fillRect(0, i * h / 6, w, h / 6); g.strokeStyle = `hsla(22,45%,${l - 12}%,.55)`; for (let k = 0; k < 9; k++) { g.lineWidth = rnd(1, 3); g.beginPath(); const y = i * h / 6 + rnd(h / 6); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + rnd(-9, 9), w * .6, y + rnd(-9, 9), w, y); g.stroke(); } g.fillStyle = 'rgba(15,8,4,.85)'; g.fillRect(0, i * h / 6, w, 5); g.fillStyle = 'rgba(20,14,12,.8)'; for (const x of [20, w - 20]) for (const q of [.3, .7]) { g.beginPath(); g.arc(x, (i + q) * h / 6, 5, 0, 7); g.fill(); } } });
const cobble = C(512, 512, (g, w, h) => { g.fillStyle = '#4d4a55'; g.fillRect(0, 0, w, h); for (let r = 0; r < 10; r++) for (let c = -1; c < 9; c++) { const x = c * 60 + (r % 2) * 30 + rnd(-4, 4), y = r * 51.2 + rnd(-3, 3), l = rnd(52, 70); g.fillStyle = `hsl(${rnd(25, 45)},9%,${l}%)`; g.beginPath(); g.roundRect(x + 4, y + 4, 51 + rnd(-6, 3), 43, 14); g.fill(); g.fillStyle = 'rgba(255,255,255,.12)'; g.beginPath(); g.roundRect(x + 9, y + 8, 38, 12, 6); g.fill(); } });
const tiles = C(512, 512, (g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); for (let r = 9; r >= 0; r--) for (let c = -1; c < 9; c++) { const l = rnd(68, 94); g.fillStyle = `hsl(0,0%,${l}%)`; g.strokeStyle = 'rgba(0,0,0,.5)'; g.lineWidth = 4; const x = c * 64 + (r % 2) * 32, y = r * 51.2; g.beginPath(); g.moveTo(x, y - 6); g.lineTo(x + 64, y - 6); g.lineTo(x + 64, y + 28); g.arc(x + 32, y + 28, 32, 0, Math.PI); g.closePath(); g.fill(); g.stroke(); } });
const netC = C(256, 256, (g, w) => { g.strokeStyle = '#e8d3a2'; g.lineWidth = 6; for (let i = -8; i < 17; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32 + w, w); g.moveTo(i * 32 + w, 0); g.lineTo(i * 32, w); g.stroke(); } });
const glowC = C(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.25, 'rgba(255,255,255,.35)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
export const glowT = tex(glowC); export const cobbleTex = (x, y, s = true) => tex(cobble, x, y, s);
const orguC = C(256, 256, (g, w, h) => { g.fillStyle = '#d2d2d2'; g.fillRect(0, 0, w, h); for (let r = 0; r < 12; r++) for (let c = 0; c < 8; c++) { const x = c * 32, y = r * 21.33; for (const s of [-1, 1]) { g.save(); g.translate(x + 16 + s * 7, y + 11); g.rotate(-s * .55); g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(0, 0, 6.5, 13, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(120,120,130,.35)'; g.beginPath(); g.ellipse(s * 4, 2, 2, 10, 0, 0, 7); g.fill(); g.restore(); } } }), orgu = tex(orguC, 2, 2), orguB = tex(orguC, 2, 2, false);

// ---------- yuz ifadeleri ----------
const eye = (g, x, y, rx, ry, px = 0, py = 0, white = true) => { if (white) { g.fillStyle = '#fff'; g.strokeStyle = '#1a1210'; g.lineWidth = 9; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); g.stroke(); } g.fillStyle = '#1a1210'; g.beginPath(); g.ellipse(x + px, y + py, rx * (white ? .55 : 1), ry * (white ? .6 : 1), 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + px + rx * .16, y + py - ry * .28, rx * .2 + 3, 0, 7); g.fill(); };
const line = (g, p, w = 15) => { g.strokeStyle = '#1a1210'; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(p[0], p[1]); if (p.length === 6) g.quadraticCurveTo(...p.slice(2)); else for (let i = 2; i < p.length; i += 2) g.lineTo(p[i], p[i + 1]); g.stroke(); };
const mouth = (g, x, y, rx, ry) => { g.fillStyle = '#571520'; g.strokeStyle = '#1a1210'; g.lineWidth = 9; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); g.stroke(); g.save(); g.clip(); g.fillStyle = '#e8687a'; g.beginPath(); g.ellipse(x, y + ry * .75, rx * .8, ry * .6, 0, 0, 7); g.fill(); g.restore(); };
const F = {
  sabit: g => { for (const x of [162, 350]) { g.fillStyle = '#fff'; g.strokeStyle = '#1a1210'; g.lineWidth = 8; g.beginPath(); g.ellipse(x, 228, 52, 62, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#0a0606'; g.beginPath(); g.arc(x, 232, 13, 0, 7); g.fill(); g.strokeStyle = 'rgba(90,40,60,.55)'; g.lineWidth = 6; g.beginPath(); g.arc(x, 246, 62, .5, 2.64); g.stroke(); } g.fillStyle = '#fbf6ea'; g.strokeStyle = '#1a1210'; g.lineWidth = 9; g.beginPath(); g.moveTo(118, 330); g.quadraticCurveTo(256, 400, 394, 330); g.quadraticCurveTo(372, 440, 256, 444); g.quadraticCurveTo(140, 440, 118, 330); g.fill(); g.stroke(); g.lineWidth = 5; for (let i = 1; i < 9; i++) { const x = 118 + i * 30.6, u = (x - 118) / 276, a = 330 + 140 * u * (1 - u), b = 330 + 448 * u * (1 - u); g.beginPath(); g.moveTo(x, a); g.lineTo(x, Math.min(441, b)); g.stroke(); } line(g, [150, 390, 256, 428, 362, 390], 5); },
  normal: g => { eye(g, 165, 235, 25, 40, 0, 0, false); eye(g, 347, 235, 25, 40, 0, 0, false); line(g, [130, 165, 165, 148, 200, 162]); line(g, [312, 162, 347, 148, 382, 165]); line(g, [205, 345, 256, 368, 307, 345]); },
  mutlu: g => { line(g, [130, 240, 165, 190, 200, 240], 18); line(g, [312, 240, 347, 190, 382, 240], 18); line(g, [128, 158, 165, 132, 200, 150]); line(g, [312, 150, 347, 132, 384, 158]); g.fillStyle = '#571520'; g.strokeStyle = '#1a1210'; g.lineWidth = 9; g.beginPath(); g.moveTo(185, 315); g.quadraticCurveTo(256, 335, 327, 315); g.quadraticCurveTo(315, 415, 256, 415); g.quadraticCurveTo(197, 415, 185, 315); g.fill(); g.stroke(); g.fillStyle = 'rgba(240,110,100,.35)'; for (const x of [105, 407]) { g.beginPath(); g.arc(x, 300, 34, 0, 7); g.fill(); } },
  kizgin: g => { eye(g, 165, 245, 25, 34, 0, 0, false); eye(g, 347, 245, 25, 34, 0, 0, false); line(g, [115, 160, 210, 205], 24); line(g, [397, 160, 302, 205], 24); line(g, [200, 372, 256, 332, 312, 372]); },
  bagiran: g => { eye(g, 165, 240, 25, 34, 0, 0, false); eye(g, 347, 240, 25, 34, 0, 0, false); line(g, [115, 155, 210, 200], 24); line(g, [397, 155, 302, 200], 24); mouth(g, 256, 362, 58, 48); },
  korku: g => { eye(g, 160, 235, 48, 56, 0, 4); eye(g, 352, 235, 48, 56, 0, 4); line(g, [105, 150, 150, 118, 205, 125]); line(g, [307, 125, 362, 118, 407, 150]); mouth(g, 256, 375, 34, 46); g.fillStyle = '#7fd0f5'; g.beginPath(); g.moveTo(432, 170); g.quadraticCurveTo(462, 228, 432, 234); g.quadraticCurveTo(402, 228, 432, 170); g.fill(); },
  uzgun: g => { eye(g, 165, 245, 38, 46, 0, 8); eye(g, 347, 245, 38, 46, 0, 8); line(g, [110, 185, 150, 150, 205, 135]); line(g, [307, 135, 362, 150, 402, 185]); line(g, [205, 378, 256, 340, 307, 378]); },
  hayran: g => { eye(g, 160, 235, 46, 56, 0, -4); eye(g, 352, 235, 46, 56, 0, -4); line(g, [112, 145, 155, 112, 205, 128]); line(g, [307, 128, 357, 112, 400, 145]); mouth(g, 256, 360, 26, 24); },
  aglayan: g => { eye(g, 165, 245, 40, 46, 0, 8); eye(g, 347, 245, 40, 46, 0, 8); line(g, [110, 180, 150, 142, 208, 128]); line(g, [304, 128, 362, 142, 402, 180]); line(g, [208, 372, 256, 340, 304, 372]); g.fillStyle = '#7fd0f5'; g.strokeStyle = '#3f9fd0'; g.lineWidth = 4; for (const x of [148, 364]) { g.beginPath(); g.roundRect(x - 13, 296, 26, 104, 13); g.fill(); g.stroke(); } g.fillStyle = '#fff'; for (const x of [150, 330]) { g.beginPath(); g.arc(x, 272, 11, 0, 7); g.fill(); } },
  hapsu: g => { line(g, [125, 215, 195, 245, 125, 275].slice(0, 4), 18); line(g, [195, 245, 125, 275], 18); line(g, [387, 215, 317, 245], 18); line(g, [317, 245, 387, 275], 18); line(g, [115, 165, 160, 158, 205, 190], 18); line(g, [397, 165, 352, 158, 307, 190], 18); mouth(g, 256, 370, 66, 56); g.fillStyle = 'rgba(240,90,90,.45)'; g.beginPath(); g.arc(256, 300, 34, 0, 7); g.fill(); },
  gidik: g => { eye(g, 165, 245, 36, 44, 14, 12); eye(g, 347, 245, 36, 44, -14, 12); line(g, [112, 160, 155, 130, 205, 170]); line(g, [307, 170, 357, 130, 400, 160]); line(g, [205, 362, 230, 348, 256, 362]); line(g, [256, 362, 282, 376, 307, 362]); g.fillStyle = 'rgba(240,90,90,.5)'; g.beginPath(); g.arc(256, 300, 36, 0, 7); g.fill(); g.fillStyle = '#7fd0f5'; g.beginPath(); g.moveTo(432, 150); g.quadraticCurveTo(462, 208, 432, 214); g.quadraticCurveTo(402, 208, 432, 150); g.fill(); },
  donuk: g => { for (const x of [165, 347]) { g.fillStyle = '#dfe7ee'; g.strokeStyle = '#3a4250'; g.lineWidth = 8; g.beginPath(); g.ellipse(x, 235, 44, 50, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#7d8b9b'; g.beginPath(); g.arc(x, 235, 17, 0, 7); g.fill(); } line(g, [120, 160, 165, 150, 205, 158]); line(g, [307, 158, 347, 150, 392, 160]); line(g, [215, 360, 297, 360]); },
  uyku: g => { line(g, [128, 232, 165, 268, 202, 232], 17); line(g, [310, 232, 347, 268, 384, 232], 17); line(g, [122, 172, 160, 158, 205, 168]); line(g, [307, 168, 352, 158, 390, 172]); mouth(g, 256, 362, 17, 13); },
  siki: g => { line(g, [122, 218, 196, 244], 18); line(g, [196, 244, 122, 270], 18); line(g, [390, 218, 316, 244], 18); line(g, [316, 244, 390, 270], 18); line(g, [112, 178, 160, 172, 206, 204], 18); line(g, [400, 178, 352, 172, 306, 204], 18); line(g, [200, 362, 219, 350, 238, 362]); line(g, [238, 362, 257, 374, 276, 362]); line(g, [276, 362, 295, 350, 314, 362]); },
  esner: g => { line(g, [128, 236, 165, 262, 202, 236], 17); line(g, [310, 236, 347, 262, 384, 236], 17); line(g, [118, 168, 160, 138, 205, 158]); line(g, [307, 158, 352, 138, 394, 168]); mouth(g, 256, 366, 54, 66); },
  sus: g => { eye(g, 165, 235, 42, 50, 0, 0); eye(g, 347, 235, 42, 50, 0, 0); line(g, [115, 158, 155, 132, 205, 140]); line(g, [307, 140, 357, 132, 397, 158]); mouth(g, 256, 358, 17, 17); },
  sinsi: g => { eye(g, 165, 245, 25, 30, 6, 0, false); eye(g, 347, 245, 25, 30, 6, 0, false); line(g, [120, 188, 165, 178, 210, 200], 20); line(g, [302, 180, 347, 138, 395, 152], 20); line(g, [205, 350, 262, 382, 325, 325]); },
  kirp: g => { line(g, [130, 240, 165, 258, 200, 240], 15); line(g, [312, 240, 347, 258, 382, 240], 15); line(g, [130, 165, 165, 148, 200, 162]); line(g, [312, 162, 347, 148, 382, 165]); line(g, [215, 350, 256, 360, 297, 350]); }
};
const yuzC = {}; export function yuzMat(ifade, agiz, kirp, gz) { // agiz: 0 ifadenin kendi agzi, 1-3 aciklik
  const k = [ifade, agiz, kirp, gz].join(); if (yuzC[k]) return yuzC[k];
  const par = (fn, y0, y1) => C(512, 512, g => { g.beginPath(); g.rect(0, y0, 512, y1 - y0); g.clip(); fn(g); });
  const c = C(512, 512, g => { g.drawImage(par(F[kirp && ifade !== 'mutlu' && ifade !== 'sabit' ? 'kirp' : ifade], 0, 302), 0, 0); g.drawImage(agiz ? par(q => mouth(q, 256, 356, [0, 34, 44, 40][agiz], [0, 14, 30, 46][agiz]), 296, 512) : par(F[ifade], 302, 512), 0, 0); if (gz) { g.strokeStyle = '#7a5b25'; g.lineWidth = 14; for (const x of [160, 352]) { g.beginPath(); g.arc(x, 235, 78, 0, 7); g.stroke(); } line(g, [238, 230, 274, 230], 14); } });
  return yuzC[k] = new T.MeshStandardMaterial({ map: tex(c), transparent: true, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2 });
}
export const ifadeler = Object.keys(F);
const yuzler = {}; for (const k in F) for (const gz of [0, 1]) { const t = tex(C(512, 512, g => { F[k](g); if (gz) { g.strokeStyle = '#7a5b25'; g.lineWidth = 14; for (const x of [160, 352]) { g.beginPath(); g.arc(x, 235, 78, 0, 7); g.stroke(); } line(g, [238, 230, 274, 230], 14); } })); yuzler[k + gz] = new T.MeshStandardMaterial({ map: t, transparent: true, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2 }); }

// ---------- blok karakter ----------
const G = { torso: rbox(2, 2, 1, .13), limb: rbox(.96, 2, .96, .13), arm: rbox(.96, 1.25, .97, .13), hand: rbox(.94, .8, .94, .13), head: rbox(1.36, 1.3, 1.3, .3, 5), face: new T.PlaneGeometry(1.12, 1.12), shoe: rbox(1, .45, 1.12, .12) };
export function karakter(o) {
  const g = new T.Group(), kumas = c => mat(c, { bumpMap: kumasBump, bumpScale: 1.2, roughness: .9 }), ten = mat(o.ten || '#f0c49a', { roughness: .6 }), ust = mat(o.ust, { map: orgu, bumpMap: orguB, bumpScale: 3, roughness: .95 }), alt = kumas(o.alt || '#31415e'), ayk = mat(o.ayk || '#4a2f22');
  const govde = new T.Group(); govde.position.y = 2; g.add(govde); mesh(G.torso, ust, 0, 1, 0, govde);
  const bas = new T.Group(); bas.position.y = 2; govde.add(bas); mesh(G.head, ten, 0, .68, 0, bas);
  const yuz = new T.Mesh(G.face, yuzler['normal' + (o.gozluk ? 1 : 0)]); yuz.position.set(0, .57, .662); bas.add(yuz);
  const kol = (s) => { const p = new T.Group(); p.position.set(1.14 * s, 1.62, 0); govde.add(p); const u = .34 * s; mesh(G.arm, ust, u, -.28, 0, p); mesh(G.hand, ten, u, -1.2, 0, p); mesh(rbox(1.02, .2, 1.02, .06), kumas(o.manset || o.ust), u, -.86, 0, p); return p; };
  const bacak = s => { const p = new T.Group(); p.position.set(.5 * s, 2, 0); g.add(p); mesh(G.limb, alt, 0, -1, 0, p); mesh(G.shoe, ayk, 0, -1.78, .07, p); return p; };
  const r = { g, govde, bas, yuz, solK: kol(1), sagK: kol(-1), solB: bacak(1), sagB: bacak(-1), gz: o.gozluk ? 1 : 0, faz: rnd(6.28) };
  // giysi ayrintilari
  const D = mat(o.detay || '#f4d9a0'), E = kumas(o.detay2 || '#ffffff');
  if (o.tip === 'mont') { mesh(rbox(.62, 1.96, .1, .04), E, 0, 1, .5, govde); for (const s of [-1, 1]) { mesh(rbox(.16, 1.98, .12, .05), D, .36 * s, 1, .52, govde); mesh(rbox(.5, .42, .1, .05), ust, .66 * s, .48, .53, govde); } mesh(rbox(1.5, .42, 1.24, .18), D, 0, 1.96, 0, govde); mesh(rbox(1.3, .9, .5, .22), ust, 0, 1.75, -.55, govde); }
  if (o.tip === 'yelek') { for (const s of [-1, 1]) mesh(rbox(.72, 1.96, 1.08, .08), D, .66 * s, 1, 0, govde); mesh(rbox(2.06, .24, 1.08, .05), mat('#3a2619'), 0, .16, 0, govde); mesh(rbox(.34, .3, .1, .04), mat('#e2b340', { metalness: .6, roughness: .35 }), 0, .16, .55, govde); }
  if (o.tip === 'onluk') { mesh(rbox(1.5, 2.5, .1, .06), E, 0, .35, .53, govde); for (const s of [-1, 1]) mesh(rbox(.2, .9, 1.12, .05), E, .55 * s, 1.66, 0, govde); }
  if (o.tip === 'hirka') { mesh(rbox(2.14, 1.5, 1.14, .14), kumas(o.detay), 0, 1.26, 0, govde); mesh(rbox(.5, 1.4, .08, .04), E, 0, 1.2, .57, govde); for (let i = 0; i < 3; i++) mesh(new T.SphereGeometry(.08, 10, 8), D, .3, .8 + i * .42, .6, govde); mesh(rbox(2.2, 1.7, 1.25, .2), alt, 0, -.75, 0, govde); }
  if (o.tip === 'cizgili') for (let i = 0; i < 4; i++) mesh(rbox(2.03, .2, 1.03, .05), E, 0, .3 + i * .46, 0, govde);
  // sac ve sapka
  const S = mat(o.sac || '#3a241a', { roughness: .55 }), h = o.stil;
  if (h === 'dagin') { mesh(rbox(1.56, .62, 1.52, .28), S, 0, 1.28, -.05, bas); mesh(rbox(1.52, .95, .5, .22), S, 0, .85, -.56, bas); for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; const m = mesh(rbox(.5, .62, .42, .18), S, Math.sin(a) * .5, 1.5 + rnd(.16), Math.cos(a) * .48, bas); m.rotation.set(Math.cos(a) * .7, rnd(-.4, .4), -Math.sin(a) * .7); } for (let i = 0; i < 4; i++) { const m = mesh(rbox(.42, .46, .24, .11), S, -.5 + i * .33, 1.12 - (i % 2) * .07, .68, bas); m.position.y += .05; m.rotation.z = -.35 + i * .2; } for (const s of [-1, 1]) mesh(rbox(.2, .66, .75, .09), S, .72 * s, .93, -.1, bas); }
  if (h === 'topuz') { mesh(rbox(1.56, .6, 1.5, .3), S, 0, 1.25, -.06, bas); mesh(rbox(1.54, 1.1, .5, .22), S, 0, .8, -.55, bas); mesh(new T.SphereGeometry(.5, 18, 14), S, 0, 1.78, -.3, bas); for (const s of [-1, 1]) { mesh(rbox(.24, .75, .9, .1), S, .73 * s, .9, 0, bas); const m = mesh(rbox(.72, .3, .24, .12), S, .33 * s, 1.24, .66, bas); m.rotation.z = -.28 * s; } }
  if (h === 'uzun') { mesh(rbox(1.58, .6, 1.52, .28), S, 0, 1.27, -.04, bas); mesh(rbox(1.62, 2, .55, .24), S, 0, .4, -.55, bas); for (const s of [-1, 1]) mesh(rbox(.3, 1.45, .95, .13), S, .77 * s, .66, -.05, bas); for (let i = 0; i < 3; i++) mesh(rbox(.5, .36, .2, .09), S, -.42 + i * .42, 1.14, .68, bas); }
  if (h === 'kisa') { mesh(rbox(1.5, .46, 1.44, .2), S, 0, 1.24, -.03, bas); mesh(rbox(1.5, .6, .42, .18), S, 0, .95, -.55, bas); for (const s of [-1, 1]) mesh(rbox(.16, .4, .75, .07), S, .7 * s, 1, -.1, bas); }
  if (o.sapka === 'bere') { const b = kumas(o.sapkaR || '#c4473a'); mesh(rbox(1.6, .62, 1.56, .28), b, 0, 1.42, 0, bas); mesh(rbox(1.66, .3, 1.62, .13), E, 0, 1.14, 0, bas); mesh(new T.SphereGeometry(.24, 14, 12), E, 0, 1.84, 0, bas); }
  if (o.sapka === 'kaptan') { const b = kumas(o.sapkaR || '#26365f'); mesh(new T.CylinderGeometry(.92, .78, .5, 24), b, 0, 1.52, 0, bas); mesh(new T.CylinderGeometry(.79, .79, .24, 24), mat('#e6b94d'), 0, 1.24, 0, bas); mesh(rbox(1.2, .09, .55, .04), mat('#141821', { roughness: .3 }), 0, 1.16, .82, bas); }
  if (o.sapka === 'asci') { const w = mat('#fbf7ee'); mesh(new T.CylinderGeometry(.72, .72, .5, 20), w, 0, 1.45, 0, bas); for (let i = 0; i < 6; i++) mesh(new T.SphereGeometry(.42, 14, 10), w, Math.sin(i * 1.05) * .45, 1.88, Math.cos(i * 1.05) * .45, bas); }
  if (o.sapka === 'hasir') { const b = mat('#dcb35c', { bumpMap: kumasBump, bumpScale: 3 }); mesh(new T.CylinderGeometry(1.35, 1.42, .1, 28), b, 0, 1.24, 0, bas); mesh(new T.CylinderGeometry(.66, .8, .52, 24), b, 0, 1.52, 0, bas); mesh(new T.CylinderGeometry(.81, .82, .16, 24), mat('#b03a32'), 0, 1.35, 0, bas); }
  if (o.atki) { const b = kumas(o.atki); mesh(rbox(1.62, .5, 1.42, .2), b, 0, 1.98, .02, govde); const u = mesh(rbox(.44, 1.35, .2, .07), b, -.42, 1.3, .66, govde); u.rotation.z = -.06; }
  if (o.biyik) { for (const s of [-1, 1]) { const m = mesh(rbox(.46, .2, .16, .08), S, .19 * s, .355, .7, bas); m.rotation.z = -.25 * s; } }
  r.ifade = k => { yuz.material = yuzler[k + r.gz]; };
  r.sifirla = () => { g.position.set(0, 0, 0); g.rotation.set(0, 0, 0); g.scale.setScalar(o.boy || 1); g.visible = false; for (const p of [govde, bas, r.solK, r.sagK, r.solB, r.sagB]) p.rotation.set(0, 0, 0); govde.position.y = 2; r.ifade('normal'); };
  r.koy = (x, y, z, ry = 0) => { g.position.set(x, y, z); g.rotation.y = ry; g.visible = true; return r; };
  r.dur = t => { const b = Math.sin(t * 2.2 + r.faz); govde.position.y = 2 + b * .025; r.solK.rotation.z = .07 + b * .025; r.sagK.rotation.z = -.07 - b * .025; bas.rotation.z = Math.sin(t * 1.3 + r.faz) * .03; return r; };
  r.kos = (t, h = 11, a = 1) => { const s = Math.sin(t * h + r.faz) * a; r.solB.rotation.x = s; r.sagB.rotation.x = -s; r.solK.rotation.x = -s * 1.1; r.sagK.rotation.x = s * 1.1; g.position.y += Math.abs(Math.cos(t * h + r.faz)) * .22 * a; govde.rotation.x = .16 * a; return r; };
  // p: 0 geri cekme -> .45 atis -> 1 donus
  r.at = (p, k = 'sagK') => { const s = k === 'sagK' ? -1 : 1, a = p < .35 ? lerp(-.3, -3.5, seg(p, 0, .35)) : p < .52 ? lerp(-3.5, -1.1, seg(p, .35, .52)) : lerp(-1.1, -.1, seg(p, .52, 1)); r[k].rotation.x = a; r[k].rotation.z = .12 * s; govde.rotation.x = p < .35 ? -.2 * seg(p, 0, .35) : p < .55 ? lerp(-.2, .3, seg(p, .35, .52)) : lerp(.3, 0, seg(p, .55, 1)); govde.rotation.y = -s * .3 * Math.sin(Math.min(1, p * 1.6) * 6.28); return r; };
  g.traverse(m => { if (m.isMesh && m !== yuz) m.castShadow = m.receiveShadow = true; }); yuz.receiveShadow = true;
  return r;
}

// ---------- fener ----------
const fcam = new T.MeshStandardMaterial({ color: '#ffb052', emissive: '#ff8a1f', emissiveIntensity: 1.65, roughness: .6 }), fdem = mat('#3b2a20', { roughness: .5 }), isik = new T.SpriteMaterial({ map: glowT, color: '#ff9a3c', transparent: true, opacity: .2, depthWrite: false, fog: false, blending: T.AdditiveBlending });
const fg = { a: rbox(.62, .74, .62, .14), b: rbox(.78, .13, .78, .05), c: rbox(.09, .78, .09, .03), t: new T.TorusGeometry(.2, .04, 6, 14) };
export function fener() { const g = new T.Group(); const c = new T.Mesh(fg.a, fcam); g.add(c); mesh(fg.b, fdem, 0, .42, 0, g); mesh(fg.b, fdem, 0, -.42, 0, g); for (const x of [-1, 1]) for (const z of [-1, 1]) mesh(fg.c, fdem, .3 * x, 0, .3 * z, g); mesh(fg.t, fdem, 0, .62, 0, g); const s = new T.Sprite(isik); s.scale.setScalar(2.9); g.add(s); g.traverse(m => m.castShadow = false); return g; }

// ---------- kasaba ----------
export function ev(o) {
  const g = new T.Group(), { w = 9, h = 8, d = 8, duvar, cati } = o, W = mat(duvar, { bumpMap: kumasBump, bumpScale: 2, roughness: .95 }), K = mat('#4b3021', { bumpMap: kumasBump, bumpScale: 2 }), P = o.pencere;
  mesh(rbox(w, h, d, .15), W, 0, h / 2, 0, g); mesh(rbox(w + .3, 1.2, d + .3, .15), new T.MeshStandardMaterial({ map: tex(cobble, 2, .3), roughness: .95 }), 0, .6, 0, g);
  for (const y of [h * .5, h - .2]) mesh(rbox(w + .2, .38, d + .2, .08), K, 0, y, 0, g);
  for (const x of [-1, 1]) for (const z of [-1, 1]) mesh(rbox(.45, h, .45, .08), K, x * w / 2, h / 2, z * d / 2, g);
  for (const s of [-1, 1]) { const m = mesh(rbox(.3, h * .55, .2, .05), K, s * w * .36, h * .75, d / 2 + .06, g); m.rotation.z = s * .6; }
  const e = d * .5 + 1, H = d * .62, L = Math.hypot(e, H), rm = new T.MeshStandardMaterial({ map: tex(tiles, w / 4, L / 4), color: cati, roughness: .85 });
  for (const s of [-1, 1]) { const m = mesh(rbox(w + 1.4, .4, L + .3, .1), rm, 0, h + H / 2 - .1, s * e / 2, g); m.rotation.x = s * Math.atan2(H, e); }
  const sh = new T.Shape(); sh.moveTo(-d / 2, 0); sh.lineTo(d / 2, 0); sh.lineTo(0, H * .86); sh.closePath(); for (const s of [-1, 1]) { const m = mesh(new T.ExtrudeGeometry(sh, { depth: .3, bevelEnabled: false }), W, s * (w / 2 - .2), h, 0, g); m.rotation.y = Math.PI / 2; }
  mesh(rbox(1.2, 3.4, 1.2, .1), mat('#8b5a4a', { bumpMap: kumasBump, bumpScale: 3 }), w * .28, h + H * .9, -d * .2, g);
  const pencere = (x, y, pw = 1.5, ph = 1.7) => { mesh(rbox(pw + .4, ph + .4, .3, .07), mat('#f3e6cc'), x, y, d / 2 + .05, g); const c = new T.Mesh(rbox(pw, ph, .3, .04), P); c.position.set(x, y, d / 2 + .1); g.add(c); mesh(rbox(.12, ph, .1, .02), mat('#f3e6cc'), x, y, d / 2 + .27, g); mesh(rbox(pw, .12, .1, .02), mat('#f3e6cc'), x, y, d / 2 + .27, g); for (const s of [-1, 1]) mesh(rbox(.62, ph + .3, .14, .05), mat(o.panjur), x + s * (pw / 2 + .58), y, d / 2 + .12, g); mesh(rbox(pw + .4, .4, .6, .08), K, x, y - ph / 2 - .4, d / 2 + .35, g); for (let i = 0; i < 5; i++) mesh(new T.IcosahedronGeometry(.24, 1), mat(['#e8566b', '#f2c14e', '#4f9a57'][i % 3]), x - .7 + i * .35, y - ph / 2 - .12, d / 2 + .4, g); };
  pencere(-w * .24, h * .74); pencere(w * .24, h * .74); pencere(w * .25, h * .28, 1.6, 1.5);
  mesh(rbox(1.9, 3.3, .3, .1), mat(o.panjur), -w * .2, 1.65, d / 2 + .15, g); mesh(new T.SphereGeometry(.12, 10, 8), mat('#e2b340', { metalness: .7, roughness: .3 }), -w * .2 + .6, 1.6, d / 2 + .36, g);
  return g;
}
export function kasaba() {
  const g = new T.Group(), P = new T.MeshStandardMaterial({ color: '#ffd27a', emissive: '#ff9d3a', emissiveIntensity: 1.5 }), K = mat('#4b3021', { bumpMap: kumasBump, bumpScale: 2 });
  const yer = mesh(new T.PlaneGeometry(120, 70), new T.MeshStandardMaterial({ map: tex(cobble, 17, 10), bumpMap: tex(cobble, 17, 10, false), bumpScale: 3, roughness: .85 }), 0, 2, 35, g); yer.rotation.x = -Math.PI / 2;
  mesh(rbox(120, 5, 1.6, .2), new T.MeshStandardMaterial({ map: tex(cobble, 22, 1), roughness: .9 }), 0, -.3, .6, g);
  // iskele: tahtalar tek tek
  for (let i = 0; i < 27; i++) { const m = mesh(rbox(11 + rnd(-.25, .25), .32, 1.12, .06), new T.MeshStandardMaterial({ color: new T.Color().setHSL(.07, .42, rnd(.24, .33)), bumpMap: tex(plank, .7, .17, false), bumpScale: 3, roughness: .85 }), rnd(-.1, .1), 1.86, -.6 - i * 1.17, g); m.rotation.y = rnd(-.008, .008); }
  for (const s of [-1, 1]) for (let i = 0; i < 6; i++) { const z = -2 - i * 5.8; mesh(new T.CylinderGeometry(.42, .5, 9, 14), K, 5.1 * s, -.7, z, g); mesh(new T.CylinderGeometry(.5, .5, .22, 14), mat('#d9c7a0'), 5.1 * s, 3.8, z, g); mesh(new T.TorusGeometry(.5, .11, 8, 18), mat('#d9b777'), 5.1 * s, 3, z, g).rotation.x = Math.PI / 2; }
  for (const x of [-2.2, 2.2]) mesh(rbox(.5, .5, 31, .08), K, x, 1.4, -16, g);
  const renk = [['#e9d8b4', '#b6503f', '#3f7d78'], ['#d98f74', '#4c5f86', '#efe2c4'], ['#a9c6c4', '#a8573c', '#c25a45'], ['#e6b96b', '#5a6f58', '#3d5a80'], ['#e6c9c0', '#7a4a63', '#4f7d5a'], ['#c9d3a8', '#b6503f', '#6b4a7a'], ['#e9d8b4', '#4c5f86', '#b8503f']];
  renk.forEach((c, i) => { const m = ev({ duvar: c[0], cati: c[1], panjur: c[2], pencere: P, w: rnd(8.5, 10.5), h: rnd(7.5, 10.5), d: 8 }); m.position.set((i - 3) * 12.2 + rnd(-.6, .6), 2, 21 + rnd(-1, 1.5) + Math.abs(i - 3) * -.7); m.rotation.y = Math.PI + (i - 3) * .07; g.add(m); });
  renk.forEach((c, i) => { const m = ev({ duvar: renk[(i + 3) % 7][0], cati: renk[(i + 2) % 7][1], panjur: c[2], pencere: P, w: 11, h: rnd(11, 15), d: 8 }); m.position.set((i - 3) * 14 + 6, 5, 36); m.rotation.y = Math.PI; g.add(m); });
  // deniz feneri
  const L = new T.Group(); L.position.set(38, 2, 3); for (let i = 0; i < 6; i++) mesh(new T.CylinderGeometry(2.7 - i * .24, 2.94 - i * .24, 3.2, 28), mat(i % 2 ? '#c8433a' : '#f3ead8'), 0, 1.6 + i * 3.2, 0, L); const ls = new T.Mesh(new T.CylinderGeometry(1.1, 1.1, 1.9, 20), new T.MeshStandardMaterial({ color: '#ffe9b0', emissive: '#ffc65c', emissiveIntensity: 3 })); ls.position.y = 20.4; L.add(ls); mesh(new T.CylinderGeometry(1.9, 1.9, .35, 24), K, 0, 19.3, 0, L); mesh(new T.ConeGeometry(1.8, 1.8, 24), mat('#c8433a'), 0, 22.2, 0, L); g.add(L);
  // ip ustunde kucuk isiklar
  const am = new T.MeshStandardMaterial({ color: '#ffd79a', emissive: '#ff9b35', emissiveIntensity: 3 });
  for (const [x0, x1, z] of [[-19, -6.5, 8], [-6.5, 6.5, 8], [6.5, 19, 8]]) { const n = 13, pts = []; for (let i = 0; i <= n; i++) { const k = i / n; const p = new T.Vector3(lerp(x0, x1, k), 9.2 - Math.sin(k * Math.PI) * 1.6, z); pts.push(p); if (i && i < n) { const b = new T.Mesh(new T.SphereGeometry(.17, 10, 8), am); b.position.copy(p); b.position.y -= .2; g.add(b); } } g.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 24, .035, 5), K)); }
  for (const x of [-19, -6.5, 6.5, 19]) mesh(new T.CylinderGeometry(.17, .22, 7.4, 10), K, x, 5.7, 8, g);
  // variller, sepetler, kayik
  const varil = (x, z, s = 1) => { const v = new T.Group(); mesh(new T.CylinderGeometry(.75, .68, 1.9, 18), mat('#8a5a34', { bumpMap: tex(plank, 3, 1, false), bumpScale: 3 }), 0, .95, 0, v); for (const y of [.4, 1.5]) mesh(new T.TorusGeometry(.77, .06, 6, 22), mat('#4a4d55', { metalness: .5, roughness: .5 }), 0, y, 0, v).rotation.x = Math.PI / 2; v.position.set(x, 2, z); v.scale.setScalar(s); g.add(v); };
  varil(-8.2, 3); varil(-9.7, 3.6, 1.15); varil(-8.9, 5, .9); varil(9, 2.7, 1.1); varil(14, 3.4); varil(15.4, 4.4, 1.2); varil(-17, 3, 1.1);
  const kayik = (x, z, ry, c) => { const k = new T.Group(); const s = new T.Shape(); s.moveTo(-3.4, 0); s.quadraticCurveTo(0, 2.3, 3.4, 0); s.quadraticCurveTo(0, -2.3, -3.4, 0); const m = mesh(new T.ExtrudeGeometry(s, { depth: 1.1, bevelSize: .15, bevelThickness: .15 }), mat(c), 0, -.4, 0, k); m.rotation.x = -Math.PI / 2; const i = mesh(new T.ShapeGeometry(s), mat('#6b4529'), 0, .87, 0, k); i.rotation.x = -Math.PI / 2; i.scale.setScalar(.86); mesh(rbox(.7, .16, 2, .05), K, .6, .95, 0, k); k.position.set(x, .1, z); k.rotation.y = ry; g.add(k); return k; };
  g.userData = { pencere: P, kayiklar: [kayik(13, -6, .5, '#3f7d78'), kayik(-15, -8, -.7, '#c8513f'), kayik(24, -11, 1.1, '#e0b04c')], yer };
  return g;
}

// ---------- gok ----------
export function gok() {
  const u = { ust: { value: new T.Color() }, alt: { value: new T.Color() }, yildiz: { value: 1 }, ay: { value: new T.Vector3(0, .3, -1) }, ayR: { value: new T.Color() }, z: { value: 0 } };
  const m = new T.Mesh(new T.SphereGeometry(420, 48, 32), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, fog: false, uniforms: u, vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 d;uniform vec3 ust,alt,ay,ayR;uniform float yildiz,z;float h(vec3 p){return fract(sin(dot(p,vec3(12.99,78.23,37.7)))*43758.5);}
  void main(){vec3 n=normalize(d);float k=pow(clamp(n.y*1.35+.02,0.,1.),.55);vec3 c=mix(alt,ust,k);vec3 q=n*95.;vec3 i=floor(q);float r=h(i);vec3 f=fract(q)-.5;float s=step(.985,r)*smoothstep(.32,.0,length(f))*(.6+.4*sin(z*2.+r*400.));c+=yildiz*s*smoothstep(.03,.3,n.y)*vec3(.9,.95,1.3);float a=dot(n,normalize(ay));c+=ayR*(smoothstep(.9982,.9986,a)*1.05+pow(max(a,0.),420.)*.28+pow(max(a,0.),22.)*.07);gl_FragColor=vec4(c,1.);}` }));
  m.userData = u; return m;
}
export function bulutlar() { const g = new T.Group(), m = new T.MeshStandardMaterial({ color: '#8f9fd8', roughness: 1, emissive: '#2b3670', emissiveIntensity: .5 }); for (let i = 0; i < 13; i++) { const b = new T.Group(), n = 4 + Math.floor(rnd(4)); for (let k = 0; k < n; k++) { const s = new T.Mesh(new T.IcosahedronGeometry(rnd(5, 9), 3), m); s.position.set((k - n / 2) * 7, rnd(-1, 2.5), rnd(-3, 3)); s.scale.y = .55; b.add(s); } b.position.set(-190 + i * 32 + rnd(-8, 8), rnd(48, 105), -230 + rnd(-40, 40)); b.scale.setScalar(rnd(.6, 1.15)); g.add(b); } g.userData = m; return g; }

// ---------- deniz ----------
const DW = [[.9, .35, .16, 1.0, .5], [-.5, .85, .24, 1.3, .32], [.3, -.95, .42, 1.8, .16], [-.8, -.4, .7, 2.4, .08]];
export const dalga = (x, z, t, k = 1) => { let y = 0; for (const [a, b, f, s, h] of DW) y += Math.sin((x * a + z * b) * f + t * s) * h; return y * k * .62; };
export function deniz() {
  const N = 24, u = { t: { value: 0 }, k: { value: 1 }, derin: { value: new T.Color('#04123a') }, sig: { value: new T.Color('#1c57a8') }, ufuk: { value: new T.Color() }, ay: { value: new T.Vector3(0, .3, -1) }, ayR: { value: new T.Color('#cfe0ff') }, L: { value: Array.from({ length: N }, () => new T.Vector4(0, -999, 0, 0)) }, LR: { value: new T.Color('#ff9a3c') }, kab: { value: new T.Vector4(0, 0, 0, 0) } };
  const w = DW.map(([a, b, f, s, h]) => `y+=sin(dot(p,vec2(${a.toFixed(3)},${b.toFixed(3)}))*${f.toFixed(3)}+t*${s.toFixed(3)})*${h.toFixed(3)};`).join('');
  const geo = new T.PlaneGeometry(520, 420, 300, 260); geo.rotateX(-Math.PI / 2); geo.translate(0, 0, -200);
  const m = new T.Mesh(geo, new T.ShaderMaterial({ uniforms: u, vertexShader: `varying vec3 w;uniform float t,k;uniform vec4 kab;float D(vec2 p){float y=0.;${w}return y*k*.62;}void main(){vec4 q=modelMatrix*vec4(position,1.);q.y+=D(q.xz);float r=distance(q.xz,kab.xy);q.y+=kab.z*exp(-r*r/(kab.w*kab.w+.01));w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,
    fragmentShader: `varying vec3 w;uniform float t;uniform vec3 derin,sig,ufuk,ay,ayR,LR;uniform vec4 L[${N}],kab;
    float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
    float H(vec2 p){return n(p*.55+t*.25)*1.1+n(p*1.3-t*.4)*.5+n(p*2.9+vec2(t*.7,-t*.5))*.2;}
    void main(){vec3 g=cross(dFdx(w),dFdy(w));g=dot(g,g)<1e-20?vec3(0.,1.,0.):normalize(g);if(g.y<0.)g=-g;float ds=length(cameraPosition-w);float e=.12;float a=H(w.xz);float fa=1./(1.+ds*.012);vec3 N=normalize(g+vec3(a-H(w.xz+vec2(e,0)),0.,a-H(w.xz+vec2(0,e)))*2.6*fa);
    vec3 V=normalize(cameraPosition-w);float F=pow(1.-max(dot(N,V),0.),3.);vec3 c=mix(derin,sig,clamp(.25+w.y*.35+(a-.9)*.35,0.,1.));c=mix(c,ufuk,F*.62);
    vec3 R=reflect(-V,N);float s=pow(max(dot(R,normalize(ay)),0.),140.);c+=ayR*s*1.3*smoothstep(4.,45.,ds);float sp=smoothstep(1.34,1.4,a+N.x*.25);c+=ayR*sp*.05*smoothstep(15.,70.,ds);
    for(int i=0;i<${N};i++){vec3 l=L[i].xyz-w;float d2=dot(l,l);if(L[i].w<=0.||d2>900.)continue;vec3 ln=normalize(l);c+=LR*L[i].w*(pow(max(dot(R,ln),0.),30.)*1.1/(1.+d2*.012)+.35*max(dot(N,ln),0.)/(1.+d2*.35));}
    float r=distance(w.xz,kab.xy)/max(kab.w,.01);c+=vec3(.55,.75,1.)*smoothstep(.55,.0,abs(r-1.05+(a-.9)*.25))*step(.05,kab.w)*clamp(kab.z*.12,0.,.55);
    c=mix(c,ufuk,smoothstep(90.,330.,ds));gl_FragColor=vec4(clamp(c,0.,6.),1.);}` }));
  m.userData = u; return m;
}

// ---------- dev ve yavru ----------
const vn = (() => { const h = (x, y, z) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5; return s - Math.floor(s); }; return (x, y, z) => { const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), f = x - i, g = y - j, e = z - k, s = q => q * q * (3 - 2 * q); let r = 0; for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) for (let c = 0; c < 2; c++) r += h(i + a, j + b, k + c) * (a ? s(f) : 1 - s(f)) * (b ? s(g) : 1 - s(g)) * (c ? s(e) : 1 - s(e)); return r; }; })();
export function tas(geo, amp, fr, yosun, renkler, karin) { // gurultulu tas/yosun yuzeyi
  geo.deleteAttribute('uv'); geo.deleteAttribute('normal'); geo = mergeVertices(geo, .001); geo.computeVertexNormals(); const p = geo.attributes.position, n = geo.attributes.normal, c = new Float32Array(p.count * 3), q = renkler.map(x => new T.Color(x)), col = new T.Color();
  for (let i = 0; i < p.count; i++) { const v = vn(p.getX(i) * fr + 9, p.getY(i) * fr + 5, p.getZ(i) * fr + 2), v2 = vn(p.getX(i) * fr * 3.1 + 40, p.getY(i) * fr * 3.1, p.getZ(i) * fr * 3.1), d = (v - .5) * amp + (v2 - .5) * amp * .35; col.copy(q[0]).lerp(q[1], clamp(v * 1.5 - .25)); if (karin && n.getZ(i) > .1) col.lerp(new T.Color(karin), clamp((n.getZ(i) - .1) * 1.2) * clamp((-p.getY(i) + 1) / 6 + .1) * .8); const y = clamp((n.getY(i) - yosun + (v2 - .5) * .8) * 3); col.lerp(v2 > .5 ? q[2] : q[3], y); col.multiplyScalar(.82 + v2 * .36); c.set([col.r, col.g, col.b], i * 3); p.setXYZ(i, p.getX(i) + n.getX(i) * d, p.getY(i) + n.getY(i) * d + y * amp * .12, p.getZ(i) + n.getZ(i) * d); }
  geo.setAttribute('color', new T.BufferAttribute(c, 3)); geo.computeVertexNormals(); return geo;
}
export const tasM = new T.MeshStandardMaterial({ vertexColors: true, roughness: .82 });
export function goz(r, renk) { // buyuk parlak goz + goz kapagi
  const g = new T.Group(), ir = new T.CanvasTexture(C(512, 512, (x) => { x.fillStyle = '#fffdf2'; x.fillRect(0, 0, 512, 512); const a = x.createRadialGradient(256, 256, 40, 256, 256, 178); a.addColorStop(0, renk[0]); a.addColorStop(.6, renk[1]); a.addColorStop(1, renk[2]); x.fillStyle = a; x.beginPath(); x.arc(256, 256, 180, 0, 7); x.fill(); x.fillStyle = '#071018'; x.beginPath(); x.arc(256, 256, 104, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(312, 192, 46, 0, 7); x.fill(); x.beginPath(); x.arc(196, 318, 20, 0, 7); x.fill(); })); ir.colorSpace = T.SRGBColorSpace;
  const top = new T.Group(); g.add(top); mesh(new T.SphereGeometry(r, 36, 28), mat('#fffdf2', { roughness: .12, emissive: '#bfe8ff', emissiveIntensity: .12 }), 0, 0, 0, top);
  const im = new T.MeshStandardMaterial({ map: ir, emissiveMap: ir, emissive: '#ffffff', emissiveIntensity: .45, roughness: .1 }); const cap = new T.SphereGeometry(r * 1.012, 36, 20, 0, 6.2832, 0, 1.02), uv = cap.attributes.uv, p = cap.attributes.position; for (let i = 0; i < p.count; i++) uv.setXY(i, .5 + p.getX(i) / (r * 1.74), .5 - p.getZ(i) / (r * 1.74)); const c = new T.Mesh(cap, im); c.rotation.x = Math.PI / 2; top.add(c);
  const km = mat(renk[3], { roughness: .8 }), kap = new T.Mesh(new T.SphereGeometry(r * 1.09, 36, 18, 0, 6.2832, 0, Math.PI / 2), km), alt = kap.clone(); g.add(kap, alt); alt.rotation.x = Math.PI; g.userData = { top, kap, alt, im }; 
  // a: 0 kapali 1 acik ; e: ic/dis egim (huzun) ; bak: bakis yonu
  g.goz = (a, e = 0, bx = 0, by = 0) => { top.rotation.set(-by, bx, 0); kap.rotation.set(lerp(1.3, -.85, a), 0, 0); kap.rotation.z = e; alt.rotation.set(Math.PI - lerp(.3, -.8, a), 0, 0); }; g.goz(1); return g;
}
export function dev() {
  const g = new T.Group(), R = ['#2c5563', '#4d8a8c', '#6fae5a', '#3f8a4e'];
  const gov = tas(new T.IcosahedronGeometry(13, 40), 2.2, .28, .62, R, '#a9cfc0'); { const p = gov.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i); p.setXYZ(i, p.getX(i) * (y < 0 ? 1 - y * .022 : 1 - y * .006), y * 1.18, p.getZ(i) * .82); } gov.computeVertexNormals(); } mesh(gov, tasM, 0, 0, 0, g);
  const g1 = goz(3.15, ['#8ff5ff', '#25b6d8', '#0c5f8f', '#386d74']), g2 = goz(3.15, ['#8ff5ff', '#25b6d8', '#0c5f8f', '#386d74']); g1.position.set(-4, 3.9, 8.9); g2.position.set(4, 3.9, 8.9); g1.rotation.y = -.16; g2.rotation.y = .16; g.add(g1, g2);
  const agizM = mat('#12242e', { roughness: .9 }), agiz = new T.Mesh(new T.TorusGeometry(1.7, .24, 10, 30, Math.PI), agizM); agiz.position.set(0, -.6, 11.35); g.add(agiz); for (const s of [-1, 1]) { const y = new T.Mesh(new T.CircleGeometry(1.35, 24), new T.MeshStandardMaterial({ color: '#f08a86', transparent: true, opacity: .4, map: glowT, depthWrite: false })); y.position.set(s * 6.6, -.2, 9.75); y.rotation.y = s * .55; y.scale.setScalar(1.7); g.add(y); }
  // basinda minik bir ada: camlar, cicekler, eski kayik
  for (let i = 0; i < 9; i++) { const a = rnd(6.28), d = rnd(1, 6.5), x = Math.sin(a) * d, z = Math.cos(a) * d * .7, y = Math.sqrt(Math.max(1, 1 - (x * x + z * z * 1.6) / 175)) * 14.2 - (x * x + z * z) * .042; const c = new T.Group(); mesh(new T.CylinderGeometry(.16, .22, 1.2, 8), mat('#5a3b28'), 0, .4, 0, c); for (let k = 0; k < 3; k++) mesh(new T.ConeGeometry(1.05 - k * .25, 1.3, 9), mat(k % 2 ? '#3c8a54' : '#2f7549'), 0, 1.3 + k * .75, 0, c); c.position.set(x, y, z); c.scale.setScalar(rnd(.7, 1.35)); c.rotation.z = -x * .05; g.add(c); }
  for (let i = 0; i < 34; i++) { const a = rnd(6.28), d = rnd(2, 8.5), x = Math.sin(a) * d, z = Math.cos(a) * d * .75; mesh(new T.IcosahedronGeometry(rnd(.16, .34), 1), mat(['#ff8fa8', '#ffd45e', '#ffffff'][i % 3], { emissive: ['#ff8fa8', '#ffd45e', '#ffffff'][i % 3], emissiveIntensity: .15 }), x, 15.35 - (x * x + z * z) * .066, z, g); }
  // sarkan deniz yosunlari
  const yos = []; for (let i = 0; i < 26; i++) { const a = -1.75 + i / 25 * 3.5 + rnd(-.05, .05), front = Math.abs(a) < .95; const L = front ? rnd(1.6, 3) : rnd(5, 10), pts = []; for (let k = 0; k < 6; k++) pts.push(new T.Vector3(0, -k / 5 * L, Math.sin(k / 5 * 1.6) * .8)); const m = mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 10, rnd(.18, .32), 6), mat(i % 2 ? '#3d8b4f' : '#5aa556')); m.position.set(Math.sin(a) * 11, 9.8 - Math.abs(a) * .8, Math.cos(a) * 9); m.rotation.y = a; g.add(m); yos.push(m); }
  const el = (s) => { // avuc + parmaklar + kol
    const h = new T.Group(), k = new T.Group(); mesh(tas(new RoundedBoxGeometry(8.4, 2.5, 8, 9, 1.2), .5, .5, 1.3, R), tasM, 0, 0, 0, h); const ic = mesh(tas(new RoundedBoxGeometry(6.8, .8, 6.3, 12, .39), .3, .55, 9, ['#3b7f86', '#5fa39c', '#4f9a7a', '#3f8a6e']), tasM, 0, .98, 0, h); ic.receiveShadow = true; const pr = [];
    for (let i = 0; i < 4; i++) { const p = new T.Group(); p.position.set(-3.1 + i * 2.07, .1, 3.9); mesh(tas(new RoundedBoxGeometry(1.85, 1.9, 3.4, 5, .8), .25, .7, 1.2, R), tasM, 0, 0, 1.5, p); const q = new T.Group(); q.position.z = 3; mesh(tas(new RoundedBoxGeometry(1.7, 1.75, 3, 5, .8), .25, .7, 1.2, R), tasM, 0, 0, 1.2, q); p.add(q); h.add(p); pr.push([p, q]); }
    const b = new T.Group(); b.position.set(4.2 * s, .2, -.6); b.rotation.y = s * .95; mesh(tas(new RoundedBoxGeometry(2, 2, 4.2, 5, .9), .25, .7, 1.2, R), tasM, 0, 0, 1.7, b); h.add(b);
    const bilek = new T.Group(); bilek.position.z = -2.6; bilek.rotation.order = 'YXZ'; bilek.rotation.set(-.32, .85, 0); h.add(bilek); const kol = mesh(tas(new T.CylinderGeometry(4.2, 2.1, 46, 26, 34), .9, .3, 1.4, R), tasM, 0, 0, -21.5, bilek); kol.rotation.x = -Math.PI / 2;
    h.kivir = c => { pr.forEach(([p, q], i) => { p.rotation.x = -c * (1.1 + i * .05); q.rotation.x = -c * 1.25; }); b.rotation.x = -c * .6; }; h.kol = kol; return h;
  };
  const sag = el(1), r = { g, g1, g2, agiz, sag, yos };
  r.yuz = (a, e = 0, bx = 0, by = 0, gul = 0) => { g1.goz(a, e, bx, by); g2.goz(a, -e, bx, by); agiz.rotation.z = gul > 0 ? Math.PI : 0; const m = Math.abs(gul); agiz.scale.set(.85 + m * .3, .12 + m * .5, 1); agiz.position.y = -.9 + (gul > 0 ? m * .6 : -m * .9); };
  r.salla = t => yos.forEach((m, i) => { m.rotation.z = Math.sin(t * 1.1 + i) * .06; });
  r.sifirla = () => { g.visible = sag.visible = false; g.position.set(0, 0, 0); g.rotation.set(0, 0, 0); g.scale.setScalar(1); sag.position.set(0, 0, 0); sag.rotation.set(0, 0, 0); sag.scale.setScalar(1); sag.kivir(0); r.yuz(1); }; return r;
}
export function yavru() {
  const g = new T.Group(), R = ['#3f8791', '#68b3ad', '#8fd070', '#62b566'], ic = new T.Group(); g.add(ic); const b = tas(new T.IcosahedronGeometry(1.25, 16), .14, 1.6, .72, R, '#d6efdc'); { const p = b.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, p.getY(i) * .95); } mesh(b, tasM, 0, 0, 0, ic);
  const g1 = goz(.4, ['#a8fbff', '#2fc3e0', '#0c6f9f', '#4d959a']), g2 = goz(.4, ['#a8fbff', '#2fc3e0', '#0c6f9f', '#4d959a']); g1.position.set(-.5, .22, .98); g2.position.set(.5, .22, .98); g1.rotation.y = -.3; g2.rotation.y = .3; ic.add(g1, g2);
  const ag = new T.Mesh(new T.TorusGeometry(.17, .035, 8, 18, Math.PI), mat('#12242e')); ag.position.set(0, -.22, 1.27); ic.add(ag); for (const s of [-1, 1]) { const y = new T.Mesh(new T.CircleGeometry(.3, 18), new T.MeshStandardMaterial({ color: '#ff8f8a', transparent: true, opacity: .6, map: glowT, depthWrite: false })); y.position.set(s * .84, -.16, 1.02); y.rotation.y = s * .65; ic.add(y); }
  const yz = s => { const p = new T.Group(); p.position.set(1.1 * s, -.2, .1); mesh(tas(new RoundedBoxGeometry(1, .34, .72, 5, .16), .06, 2, 1.2, R), tasM, .42 * s, 0, 0, p); ic.add(p); return p; }, l = yz(1), r2 = yz(-1);
  const f = new T.Group(); f.position.y = 1.15; mesh(new T.CylinderGeometry(.04, .06, .5, 6), mat('#4f9a57'), 0, .2, 0, f); for (const s of [-1, 1]) { const y = mesh(new T.SphereGeometry(.24, 12, 8), mat('#7ccf62'), .2 * s, .46, 0, f); y.scale.set(1, .35, .6); y.rotation.z = .5 * s; } ic.add(f);
  // anneannenin ordugu bere (finalde)
  const bere = new T.Group(), bm = mat('#f08a3c', { bumpMap: kumasBump, bumpScale: 4, roughness: 1 }), bw = mat('#fff1d6', { roughness: 1 }); mesh(new T.SphereGeometry(1.02, 26, 14, 0, 6.283, 0, 1.5), bm, 0, 0, 0, bere); mesh(new T.TorusGeometry(1, .17, 10, 30), bw, 0, .05, 0, bere).rotation.x = Math.PI / 2; mesh(new T.IcosahedronGeometry(.32, 2), bw, 0, 1.12, 0, bere); bere.position.set(0, .66, -.12); bere.rotation.x = -.16; ic.add(bere);
  const nm = new T.MeshStandardMaterial({ map: tex(netC, 2.6, 1.5), transparent: true, alphaTest: .4, side: T.DoubleSide, roughness: 1 }), ag2 = new T.Mesh(tas2(), nm); g.add(ag2); function tas2() { const q = new T.SphereGeometry(1.72, 36, 22), p = q.attributes.position; for (let i = 0; i < p.count; i++) { const k = 1 + (vn(p.getX(i) * 1.6 + 7, p.getY(i) * 1.6 + 7, p.getZ(i) * 1.6 + 7) - .5) * .28; p.setXYZ(i, p.getX(i) * k * 1.12, p.getY(i) * k, p.getZ(i) * k); } q.computeVertexNormals(); return q; }
  const r = { g, ic, g1, g2, l, r: r2, bere, f, net: ag2 }; r.yuz = (a, e = 0, gul = 0, bx = 0, by = 0) => { g1.goz(a, e, bx, by); g2.goz(a, -e, bx, by); ag.rotation.z = gul > 0 ? Math.PI : 0; ag.scale.y = .3 + Math.abs(gul); }; r.sifirla = () => { g.visible = false; g.position.set(0, 0, 0); g.rotation.set(0, 0, 0); ic.rotation.set(0, 0, 0); ic.position.set(0, 0, 0); ag2.scale.setScalar(1); g.scale.setScalar(1); bere.visible = false; f.visible = true; ag2.visible = false; l.rotation.set(0, 0, -.3); r2.rotation.set(0, 0, .3); r.yuz(1); }; return r;
}
