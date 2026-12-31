// Kamera yonetmeni: "MCU, alt aci, push_in" gibi kisa bir tarifi gercek kamera konumlarina cevirir.
import * as T from 'three';
export const OLCEK = { EWS: 30, WS: 13, FS: 7.6, MWS: 5.8, MS: 4.3, MCU: 3.1, CU: 2.35, ECU: 1.5, DETAIL: 1.6, OTS: 6, POV: 0 }; // kadrajin dunya birimiyle yuksekligi
export const ACI = { eye: 3, low: -16, high: 26, birds: 52, top: 84, dutch: 3, side: 3, threequarter: 5 };
const HAREKET = { // her hareket: baslangic (u=0) ve bitis (u=1) farki
  static: {}, push_in: { d: [1.28, 1] }, dolly_in: { d: [1.7, 1] }, pull_back: { d: [1, 1.4] }, dolly_out: { d: [1, 1.9] }, slow_zoom: { f: [1, .8] },
  orbit: { a: [-24, 24] }, pan: { pan: 1 }, tilt_up: { ty: [-2.2, 0] }, tilt_down: { ty: [2.2, 0] }, crane_up: { y: [0, 6], d: [1, 1.18], izle: 1 }, crane_down: { y: [7, 0], d: [1.25, 1], izle: 1 }, track: { izle: 1 }, follow: { izle: 1 }
};
export const HAREKETLER = Object.keys(HAREKET);
const EGRI = { linear: x => x, smooth: x => x * x * (3 - 2 * x), soft: x => .5 * x + .5 * x * x * (3 - 2 * x), out: x => 1 - (1 - x) ** 2 };
const lerp = (a, b, k) => a + (b - a) * k, rad = Math.PI / 180;
// ozne(u) -> { p: odak noktasi Vector3, yon: baktigi aci (rad) }
export function kamera(k, u, ozne) {
  if (!HAREKET[k.move]) throw Error('bilinmeyen kamera hareketi: ' + k.move); if (!(k.shot in OLCEK)) throw Error('bilinmeyen cekim olcegi: ' + k.shot); if (k.angle && !(k.angle in ACI)) throw Error('bilinmeyen kamera acisi: ' + k.angle);
  const h = HAREKET[k.move], g = k.guc ?? 1, e = EGRI[k.ease || 'soft'](u), c = (q, n) => q ? lerp(n + (q[0] - n) * g, n + (q[1] - n) * g, e) : n;
  const o0 = ozne(0), o1 = ozne(u), sabit = !h.izle && !h.pan, od = (h.izle ? o1 : o0), fov = (k.fov || 34) * c(h.f, 1);
  const yuk = k.height || OLCEK[k.shot], az = (k.azimuth ?? (k.angle === 'side' ? 90 : k.angle === 'threequarter' ? 38 : k.move === 'follow' ? 180 : 0)) + c(h.a, 0), el = (k.elevation ?? ACI[k.angle || 'eye']) * rad, a = o0.yon + az * rad;
  const p = od.p.clone().add(new T.Vector3(...(k.offset || [0, 0, 0]))), d = yuk / 2 / Math.tan((k.fov || 34) * rad / 2) * c(h.d, 1);
  const hedef = (h.pan ? o1.p.clone().add(new T.Vector3(...(k.offset || [0, 0, 0]))) : p.clone()); hedef.y += c(h.ty, 0) - yuk * (k.headroom ?? .1); // yuz ust ucte birde, altyazi altta kalsin
  const pos = p.clone().add(new T.Vector3(Math.sin(a) * Math.cos(el), Math.sin(el), Math.cos(a) * Math.cos(el)).multiplyScalar(d)); pos.y += c(h.y, 0) - yuk * (k.headroom ?? .1) * (k.angle === 'low' ? 0 : 1);
  if (k.zemin !== undefined) pos.y = Math.max(pos.y, k.zemin);
  return { pos, hedef, fov, roll: (k.roll ?? (k.angle === 'dutch' ? 7 : 0)) * rad, odak: pos.distanceTo(od.p), flu: k.dof ?? { CU: 1, ECU: 1, MCU: .8, MS: .55, DETAIL: 1 }[k.shot] ?? .2 };
}
