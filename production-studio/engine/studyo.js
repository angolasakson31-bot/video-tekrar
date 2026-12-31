// Veri gudumlu sahne oynatici. Girdi: film.json (zamanlari cozulmus sahneler + kullanilan varliklar).
import * as T from 'three';
import * as M from './modeller.js';
import { kamera } from './kamera.js';
const { clamp, lerp, ease, rnd, dalga } = M, Q = new URLSearchParams(location.search), W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920);
const R = new T.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); R.setSize(W, H, false); document.body.append(R.domElement);
R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.autoClear = true;
const S = new T.Scene(), cam = new T.PerspectiveCamera(34, W / H, .3, 900); S.fog = new T.Fog('#fff', 60, 300);
const hemi = new T.HemisphereLight(), ana = new T.DirectionalLight(), dolgu = new T.DirectionalLight(); S.add(hemi, ana, ana.target, dolgu, dolgu.target);
ana.castShadow = true; ana.shadow.mapSize.set(2048, 2048); ana.shadow.bias = -.0005; ana.shadow.normalBias = .05; ana.shadow.radius = 5; Object.assign(ana.shadow.camera, { left: -20, right: 20, top: 20, bottom: -20, near: 5, far: 130 });
const PL = Array.from({ length: 4 }, () => { const l = new T.PointLight('#ff9a3c', 0, 24, 1.7); S.add(l); return l; });

// ---------- varlik kuruculari: katalogdaki "builder" adlari ----------
const gok = M.gok(), blt = M.bulutlar(); S.add(gok, blt);
const MEKAN = { kasaba: () => { const g = new T.Group(), k = M.kasaba(), d = M.deniz(); g.add(k); /* deniz parcali: gorunmeyen parca cizilmez */ for (let i = 0; i < 8; i++) for (let j = 0; j < 7; j++) { const e = new T.PlaneGeometry(65, 58.6, 38, 36); e.rotateX(-Math.PI / 2); e.translate(-227.5 + i * 65, 0, .6 - 29.3 - j * 58.6); g.add(new T.Mesh(e, d.material)); } g.userData = { deniz: d.userData, pencere: k.userData.pencere, kayiklar: k.userData.kayiklar }; return g; }, stuyo: () => { const g = new T.Group(); const z = M.mesh(new T.CircleGeometry(40, 48), M.mat('#c9cfe0'), 0, 0, 0, g); z.rotation.x = -Math.PI / 2; return g; } };
const NESNE = {
  fener: () => { const g = new T.Group(); g.add(M.fener()); g.userData.isik = 1; return g; },
  dev_el: () => { const d = M.dev(), g = new T.Group(); d.sag.visible = true; d.sag.kivir(.12); g.add(d.sag); return g; },
  top: o => { const g = new T.Group(); M.mesh(new T.SphereGeometry(.62, 28, 20), M.mat(o.renk || '#e4573d'), 0, .62, 0, g); const b = M.mesh(new T.TorusGeometry(.62, .07, 8, 30), M.mat('#fff4dc'), 0, .62, 0, g); b.rotation.y = .5; return g; },
  sandik: () => { const g = new T.Group(), m = M.mat('#8a5a34'); for (let i = 0; i < 3; i++) for (const s of [-1, 1]) { M.mesh(M.rbox(2.4, .5, .18, .05), m, 0, .35 + i * .58, .85 * s, g); M.mesh(M.rbox(.18, .5, 1.6, .05), m, 1.1 * s, .35 + i * .58, 0, g); } M.mesh(M.rbox(2.3, .14, 1.7, .04), m, 0, .1, 0, g); return g; }
};
const KS = {}, NS = {}; let FILM, ANIM, ENV, mekan, mekanAd, ATM;
const kurKarakter = id => { const v = FILM.varlik[id]; if (!v) throw Error('varlik yok: ' + id); const r = M.karakter(v.params); r.id = id; r.boy = v.params.boy || 1; r.faz = 0; r.g.userData.kimlik = id; S.add(r.g); r.g.visible = false; return r; };
window.kur = f => { FILM = f; ANIM = f.anim; ATM = f.atmosfer; for (const s of f.sahneler) { for (const c of s.characters || []) KS[c.id] ||= kurKarakter(c.id); (s.props || []).forEach((p, i) => { const a = p.id + '#' + i; if (!NS[a]) { const v = f.varlik[p.id]; if (!v) throw Error('varlik yok: ' + p.id); NS[a] = NESNE[v.builder](v.params || {}); NS[a].userData.kimlik = p.id; S.add(NS[a]); } }); } return true; };

// ---------- goruntu isleme: ortam golgesi + alan derinligi + parlama + renk ----------
// Kenar yumusatma: 1.5 kat buyuk cizip kucultme. MSAA kullanilmaz: yazilimla cizimde kameraya tam yan duran yuzeyler duvarin icinden nokta sizdiriyor.
const BW = Math.round(W * 1.5), BH = Math.round(H * 1.5), dt = new T.DepthTexture(BW, BH, T.UnsignedIntType), RT = new T.WebGLRenderTarget(BW, BH, { type: T.HalfFloatType, depthTexture: dt });
const kucuk = new T.WebGLRenderTarget(W >> 1, H >> 1, { type: T.HalfFloatType, generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, depthBuffer: false }), aoT = new T.WebGLRenderTarget(W >> 1, H >> 1, { depthBuffer: false });
const oc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), dort = new T.Mesh(new T.PlaneGeometry(2, 2)), OS = new T.Scene(); OS.add(dort); dort.frustumCulled = false;
const vs = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', DZ = 'uniform sampler2D dp;uniform float n,f;float Z(vec2 p){float d=texture2D(dp,p).r;return n*f/(f-d*(f-n));}';
const uni = { n: { value: .3 }, f: { value: 900 }, dp: { value: dt } };
const mAO = new T.ShaderMaterial({ depthTest: false, uniforms: { ...uni, pr: { value: new T.Vector2() } }, vertexShader: vs, fragmentShader: `varying vec2 u;uniform vec2 pr;${DZ}
  vec3 P(vec2 p){float z=Z(p);return vec3((p*2.-1.)*pr*z,-z);}
  void main(){vec3 p=P(u);if(-p.z>150.){gl_FragColor=vec4(1.);return;}vec3 N=cross(dFdx(p),dFdy(p));float nl=length(N);if(!(nl>1e-12)){gl_FragColor=vec4(1.);return;}N/=nl;float r=.95,s=0.,j=fract(52.98*fract(dot(floor(gl_FragCoord.xy),vec2(.0671,.00583))))*6.283;
  for(int i=0;i<10;i++){float a=j+float(i)*2.4,q=(float(i)+.6)/10.;vec2 o=vec2(cos(a),sin(a))*q*r/(pr*2.*-p.z);vec3 v=P(u+o)-p;float d2=dot(v,v);s+=max(0.,dot(v,N)/sqrt(d2+1e-4)-.12)*smoothstep(r*r*2.2,0.,d2);}
  if(!(s>=0.&&s<100.))s=0.;gl_FragColor=vec4(vec3(clamp(1.-s*.2,0.,1.)),1.);}` });
const mKop = new T.ShaderMaterial({ depthTest: false, uniforms: { t: { value: RT.texture } }, vertexShader: vs, fragmentShader: 'varying vec2 u;uniform sampler2D t;void main(){vec3 c=texture2D(t,u).rgb;if(!(c.r>=0.&&c.g>=0.&&c.b>=0.))c=vec3(0.);gl_FragColor=vec4(min(c,vec3(5.)),1.);}' });
const mSon = new T.ShaderMaterial({ depthTest: false, uniforms: { ...uni, t: { value: RT.texture }, k: { value: kucuk.texture }, ao: { value: aoT.texture }, px: { value: new T.Vector2(1 / W, 1 / H) }, od: { value: 10 }, fl: { value: 0 }, poz: { value: 1 }, doy: { value: 1.1 }, vin: { value: .2 }, par: { value: .3 }, tint: { value: new T.Vector3(1, 1, 1) } }, vertexShader: vs, fragmentShader: `varying vec2 u;uniform sampler2D t,k,ao;uniform vec2 px;uniform float od,fl,poz,doy,vin,par;uniform vec3 tint;${DZ}
  float C(vec2 p){float z=Z(p);return clamp((abs(z-od)-od*.12)/z,0.,1.)*fl*(z<od?.7:1.);}
  void main(){float a=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)a+=texture2D(ao,u+vec2(x,y)*px*3.).r;a/=9.;if(!(a>=0.&&a<=1.))a=1.;
  vec3 c=vec3(0.);float cw=0.;for(int i=0;i<4;i++){vec2 o=vec2(i<2?-.27:.27,(i==1||i==2)?-.27:.27)*px;vec3 q=texture2D(t,u+o).rgb;if(!(q.r>=0.&&q.g>=0.&&q.b>=0.))continue;float w=1./(1.+max(q.r,max(q.g,q.b)));c+=q*w;cw+=w;}c/=max(cw,1e-4);float b=C(u);
  if(b>.03){vec3 s=vec3(0.);float w=0.;for(int i=0;i<14;i++){float g=float(i)*2.4,q=sqrt((float(i)+.5)/14.);vec2 p=u+vec2(cos(g),sin(g))*q*b*vec2(1.,px.y/px.x)*.02;float o=max(C(p),.02);s+=textureLod(k,p,1.).rgb*o;w+=o;}vec3 m=s/w;if(m.r>=0.&&m.g>=0.&&m.b>=0.)c=mix(c,m,smoothstep(.03,.2,b));}
  c*=mix(vec3(.45,.42,.6)*a+vec3(.0),vec3(1.),a);vec3 g=(max(textureLod(k,u,3.).rgb-1.,0.)+max(textureLod(k,u,4.5).rgb-.9,0.)+max(textureLod(k,u,6.).rgb-.8,0.))*par;if(g.r>=0.&&g.g>=0.&&g.b>=0.)c+=g;c=clamp(c*poz*tint,0.,20.);
  c=c*(1.+c/12.)/(1.+c*.62);float l=dot(c,vec3(.3,.59,.11));c=max(mix(vec3(l),c,doy),0.);c=pow(c,vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.3);vec2 q=(u-.5)*vec2(.95,1.1);c*=1.-vin*smoothstep(.3,.85,length(q));gl_FragColor=vec4(c,1.);}` });
const gec = (m, rt) => { dort.material = m; R.setRenderTarget(rt); R.render(OS, oc); };

// ---------- atmosfer ----------
function atmosfer(ad, t) { const a = ATM[ad]; if (!a) throw Error('atmosfer yok: ' + ad); const u = gok.userData, C = (x, y) => x.set(y); C(u.ust.value, a.gokUst); C(u.alt.value, a.gokAlt); u.yildiz.value = a.yildiz; u.ay.value.set(...a.cisim); C(u.ayR.value, a.cisimRenk); u.z.value = t; C(blt.userData.color, a.bulut); C(blt.userData.emissive, a.bulutIsik); C(S.fog.color, a.gokAlt); S.fog.near = a.sis[0]; S.fog.far = a.sis[1]; C(hemi.color, a.hemi[0]); C(hemi.groundColor, a.hemi[1]); hemi.intensity = a.hemi[2]; C(ana.color, a.ana[0]); ana.intensity = a.ana[1]; C(dolgu.color, a.dolgu[0]); dolgu.intensity = a.dolgu[1]; const U = mSon.uniforms; U.poz.value = a.poz; U.doy.value = a.doy; U.vin.value = a.vinyet; U.par.value = a.parlama; blt.position.x = t * 1.2;
  const m = mekan.userData; if (m.deniz) { const d = m.deniz; C(d.derin.value, a.deniz[0]); C(d.sig.value, a.deniz[1]); C(d.ufuk.value, a.gokAlt); d.ay.value.copy(u.ay.value); C(d.ayR.value, a.cisimRenk); d.t.value = t; m.pencere.emissiveIntensity = a.pencere; m.kayiklar.forEach((k, i) => { k.position.y = dalga(k.position.x, k.position.z, t) + .1; k.rotation.z = Math.sin(t * 1.1 + i) * .05; }); } return a; }

// ---------- animasyon: JSON anahtar kareleri ----------
const EK = ['govde', 'bas', 'solK', 'sagK', 'solB', 'sagB'];
function poz(a, p) { const K = a.keys; let i = 0; while (i < K.length - 2 && p > K[i + 1].t) i++; const A = K[i], B = K[Math.min(i + 1, K.length - 1)], k = A === B ? 0 : ease((p - A.t) / Math.max(1e-6, B.t - A.t)), o = {}; for (const e of [...EK, 'y', 'z']) { const x = A[e], y = B[e]; if (x === undefined && y === undefined) continue; if (e === 'y' || e === 'z') o[e] = lerp(x || 0, y || 0, k); else { const q = x || [0, 0, 0], w = y || [0, 0, 0]; o[e] = q.map((v, j) => lerp(v, w[j], k)); } } return o; }
export const yol = (c, u) => { const a = c.start, b = c.end || c.start, [i, j] = c.go || [0, 1], k = clamp((u - i) / (j - i)); return { x: lerp(a[0], b[0], k), z: lerp(a[1], b[1], k), k, mes: Math.hypot(b[0] - a[0], b[1] - a[1]) * k, gidiyor: c.end && u >= i && u < j }; };
const yonu = c => { if (c.face !== undefined) return c.face * Math.PI / 180; const b = c.end || c.start; return Math.atan2(b[0] - c.start[0], b[1] - c.start[1]); };
function oyna(r, c, s, u, t) {
  const y = yol(c, u), zem = FILM.varlik[s.location].params.zemin || 0, d = s.bit - s.bas, z = u * d; r.g.visible = true; r.g.scale.setScalar(r.boy); r.g.position.set(y.x, zem, y.z); r.g.rotation.set(0, yonu(c), 0);
  const T0 = {}; for (const e of EK) T0[e] = [0, 0, 0]; let dy = 0, dz = 0; const n = Math.sin(t * 2.1) * .03; T0.solK[2] += .06 + n; T0.sagK[2] -= .06 + n; T0.govde[0] += n * .3; T0.bas[2] += Math.sin(t * 1.1) * .025;
  for (const a of c.actions || []) { const A = ANIM[a.anim]; if (!A) throw Error('animasyon yok: ' + a.anim); const b = a.t0, e = a.t1; if (z < b - .01 || z > e + .2) continue; const w = Math.min(ease((z - b) / .18 + .001), a.tut ? 1 : 1 - ease((z - e) / .2)) * (a.guc ?? 1); if (w <= 0) continue; if (A.byDistance && !y.gidiyor && !a.yerinde) continue;
    const p = A.loop ? ((A.byDistance ? y.mes / (A.stride * r.boy) : (z - b) / A.dur) % 1 + 1) % 1 : clamp((z - b) / (a.sure || Math.min(A.dur, e - b))), q = poz(A, p); for (const k of EK) if (q[k]) for (let i = 0; i < 3; i++) T0[k][i] += q[k][i] * w; dy += (q.y || 0) * w; dz += (q.z || 0) * w; }
  for (const e of EK) (r[e]).rotation.set(...T0[e]); r.govde.position.set(0, 2 + dy, dz); if (dy < -.2) { r.solB.position.y = r.sagB.position.y = 2 + dy; r.solB.position.z = r.sagB.position.z = dz; } else { r.solB.position.set(.5, 2, 0); r.sagB.position.set(-.5, 2, 0); }
  let if_ = 'normal'; for (const e of c.faces || []) if (z >= e.t0 - .001) if_ = e.face; const ses = c.talk ? FILM.zarf[Math.floor(t * 30)] || 0 : 0, ag = ses < .12 ? 0 : ses < .4 ? 1 : ses < .72 ? 2 : 3, kr = ((t * .37) % 1) < .035; r.yuz.material = M.yuzMat(if_, ag, kr, r.gz);
}
let SON = null;
window.durum = t => { // sahneyi t anina kurar, cizmez
  const s = FILM.sahneler.find(x => t < x.bit - 1e-6) || FILM.sahneler.at(-1), d = s.bit - s.bas, u = clamp((t - s.bas) / d);
  if (mekanAd !== s.location) { if (mekan) S.remove(mekan); const v = FILM.varlik[s.location]; if (!v) throw Error('varlik yok: ' + s.location); mekan = MEKAN[v.builder](v.params); mekan.userData.kimlik = s.location; mekanAd = s.location; S.add(mekan); }
  for (const k in KS) KS[k].g.visible = false; for (const k in NS) NS[k].visible = false; const a = atmosfer(s.atmosphere, t), isik = [];
  for (const c of s.characters || []) oyna(KS[c.id], c, s, u, t);
  (s.props || []).forEach((p, i) => { const o = NS[p.id + '#' + i], z = u * d; o.visible = true; let A = p.keys?.[0] || p, B = A, k = 0; if (p.keys) for (let j = 0; j < p.keys.length - 1; j++) if (z >= p.keys[j].t0) { A = p.keys[j]; B = p.keys[j + 1]; k = ease((z - A.t0) / Math.max(.01, B.t0 - A.t0)); } const v = (n, y) => { const x = A[n] ?? p[n] ?? y, w = B[n] ?? p[n] ?? y; return x.map((q, j) => lerp(q, w[j], k)); }; o.position.set(...v('pos', [0, 0, 0])); o.rotation.set(...v('rot', [0, 0, 0]).map(q => q * Math.PI / 180), 'YXZ'); o.scale.setScalar(p.scale || 1); if (o.userData.isik) isik.push(o.position); if (p.sway) o.rotateY(Math.sin(z * p.sway[0]) * p.sway[1]); });
  PL.forEach((l, i) => { l.intensity = isik[i] ? 14 : 0; if (isik[i]) l.position.copy(isik[i]).z += .8; });
  const K = s.camera, ref = K.subject || s.characters?.[0]?.id, ci = (s.characters || []).find(c => c.id === ref), pr = (s.props || []).findIndex(p => p.id === ref);
  const oz = u2 => { if (K.point) return { p: new T.Vector3(...K.point), yon: 0 }; if (ci) { const y = yol(ci, u2), b = KS[ci.id].boy, ky = { EWS: 3, WS: 3, FS: 2.9, MWS: 3.7, MS: 4.1, MCU: 4.45, CU: 4.6, ECU: 4.75 }[K.shot] ?? 4; return { p: new T.Vector3(y.x, (FILM.varlik[s.location].params.zemin || 0) + ky * b, y.z), yon: yonu(ci) }; } if (pr >= 0) return { p: NS[ref + '#' + pr].position.clone(), yon: 0 }; throw Error(s.id + ': kamera oznesi yok'); };
  const k = kamera(K, u, oz); cam.position.copy(k.pos); cam.up.set(0, 1, 0); cam.fov = k.fov; cam.updateProjectionMatrix(); cam.lookAt(k.hedef); cam.rotateZ(k.roll); cam.updateMatrixWorld(true);
  const yon = new T.Vector3(...(s.light || a.ana[2])).normalize(), o = oz(u).p; ana.target.position.copy(o); ana.position.copy(o).addScaledVector(yon, 60); const sc = K.shot === 'EWS' ? 36 : 20; Object.assign(ana.shadow.camera, { left: -sc, right: sc, top: sc, bottom: -sc }); ana.shadow.camera.updateProjectionMatrix(); dolgu.position.copy(cam.position).add(new T.Vector3(4, 5, 0)); dolgu.target.position.copy(o); S.updateMatrixWorld(true);
  mSon.uniforms.od.value = k.odak; mSon.uniforms.fl.value = k.flu; mAO.uniforms.pr.value.set(Math.tan(cam.fov * Math.PI / 360) * cam.aspect, Math.tan(cam.fov * Math.PI / 360)); SON = { s, u, k, ozne: ci ? KS[ci.id].g : pr >= 0 ? NS[ref + '#' + pr] : null, kafa: ci ? KS[ci.id].bas : null }; return SON;
};
window.ciz = t => { durum(t); R.setRenderTarget(RT); R.clear(); R.render(S, cam); gec(mAO, aoT); gec(mKop, kucuk); gec(mSon, null); };
window.kare = (t, q = .95) => { ciz(t); return R.domElement.toDataURL('image/jpeg', q); };
// kamera teknik ciktisi: gercekten uygulanan degerler
window.kameraDokum = () => FILM.sahneler.map(s => { const f = u => { const x = durum(s.bas + (s.bit - s.bas) * u * .9999), y = q => q.toArray().map(n => +n.toFixed(2)); return { konum: y(x.k.pos), hedef: y(x.k.hedef), fov: +x.k.fov.toFixed(2), odak: +x.k.odak.toFixed(2) }; }, a = f(0), b = f(1), yolu = Math.hypot(...a.konum.map((v, i) => v - b.konum[i])); return { id: s.id, olcek: s.camera.shot, aci: s.camera.angle || 'eye', hareket: s.camera.move, egri: s.camera.ease || 'soft', sure: +(s.bit - s.bas).toFixed(3), hiz: +(yolu / (s.bit - s.bas)).toFixed(2), baslangic: a, bitis: b, gecis: s.transition || 'cut' }; });
window.__ic = { T, S, cam, KS, NS, R, get mekan() { return mekan; }, get FILM() { return FILM; } }; window.hazir = true;
