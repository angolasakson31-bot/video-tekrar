// 2B eklemli karakter ve cizim motoru (yalniz Canvas)
const W=1080,H=1920; let c; const PI=Math.PI,{sin,cos,abs,min,max,hypot,atan2}=Math;
const kl=(x,a=0,b=1)=>max(a,min(b,x)),lp=(a,b,k)=>a+(b-a)*k,sg=(x,a,b)=>{x=kl((x-a)/(b-a));return x*x*(3-2*x)},pop=(x,a,b)=>{x=kl((x-a)/(b-a));return x>=1?1:1-Math.pow(2,-9*x)*cos(x*9)};
const nz=(t,s=0)=>(sin(t*1.7+s*9.1)+sin(t*2.9+s*4.7)+sin(t*4.3+s*2.3))/3,rs=i=>{const x=sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),rgb=(a,o=1)=>`rgba(${a.map(v=>kl(v,0,255)|0).join()},${o})`,mx=(a,b,k)=>a.map((v,i)=>lp(v,b[i],k));
let I={L:[-9,-9],isik:hx('#9fc4ff'),amb:[.72,.76,.98],guc:.7,golge:hx('#0b1038')}; // isik ayari
const ren=h=>{const b=hx(h).map((v,i)=>v*I.amb[i]);return{b:rgb(b),r:rgb(mx(b,I.isik,I.guc)),g:rgb(mx(b.map(v=>v*.62),I.golge,.34)),k:rgb(mx(b.map(v=>v*.22),I.golge,.5))}};
const yer=(x,y)=>{const m=c.getTransform(),d=m.a*m.d-m.b*m.c;return[(m.d*x-m.c*y)/d,(-m.b*x+m.a*y)/d]};
const kay=(p,x,y)=>{const q=new Path2D();q.addPath(p,new DOMMatrix([1,0,0,1,x,y]));return q};
// sekil: kontur + kenar isigi + golge
function S(p,h,o={}){const r=ren(h),k=o.k??1,[x,y]=yer(I.L[0]*k,I.L[1]*k),ol=(o.o??3.2)*.42;c.lineJoin='round';if(ol){c.strokeStyle=r.k;c.lineWidth=ol*2;c.stroke(p)}
 c.save();c.clip(p);c.fillStyle=r.r;c.fill(p);const a=kay(p,-x*.45,-y*.45);c.clip(a);c.fillStyle=r.g;c.fill(p);c.fillStyle=r.b;c.fill(kay(p,x*1.5,y*1.5));c.restore()}
// blok: on yuz + yan yuz (2B'de hacim) ; w: bakis yonu
function kutu(x,y,g,h,r,renk,w,d,alt=1){const e=w*d;if(abs(e)>1){const q=rgb(hx(renk).map(v=>v*.6));S(rr(min(x,x-e),y+2,g+abs(e),h-3,r),q[0]==='r'?hex(q):q,{k:.8})}const p=rr(x+e*.25,y,g,h,r);S(p,renk,{k:1.2});if(alt){c.save();c.clip(p);const G=c.createLinearGradient(0,y,0,y+h);G.addColorStop(0,'rgba(255,255,255,.10)');G.addColorStop(.5,'rgba(0,0,0,0)');G.addColorStop(1,'rgba(10,8,60,.30)');c.fillStyle=G;c.fill(p);c.restore()}}
const hex=s=>'#'+s.match(/\d+/g).slice(0,3).map(v=>(+v).toString(16).padStart(2,'0')).join('');
const P=f=>{const p=new Path2D();f(p);return p},el=(x,y,a,b=a,r=0)=>P(p=>p.ellipse(x,y,a,b,r,0,7)),rr=(x,y,w,h,r)=>P(p=>p.roundRect(x,y,w,h,r));
const cok=(l)=>P(p=>l.forEach(([x,y,r,q])=>{p.moveTo(x+r,y);p.ellipse(x,y,r,q??r,0,0,7)}));
function kol(a,b,d,w0,w1,duz){const L=[],R=[],n=12;for(let i=0;i<=n;i++){const t=i/n,u=1-t,x=u*u*a[0]+2*u*t*b[0]+t*t*d[0],y=u*u*a[1]+2*u*t*b[1]+t*t*d[1];let dx=u*(b[0]-a[0])+t*(d[0]-b[0]),dy=u*(b[1]-a[1])+t*(d[1]-b[1]);const m=hypot(dx,dy)||1,w=lp(w0,w1,t);dx/=m;dy/=m;L.push([x-dy*w,y+dx*w]);R.unshift([x+dy*w,y-dx*w])}
 return P(p=>{[...L,...R].forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));p.closePath();if(!duz){p.moveTo(a[0]+w0,a[1]);p.arc(...a,w0,0,-7,true);p.moveTo(d[0]+w1,d[1]);p.arc(...d,w1,0,-7,true)}})}
// iki parcali blok uzuv
function uzuv(a,b,d,w){const q=new Path2D();for(const[s,e]of[[a,b],[b,d]]){const L=hypot(e[0]-s[0],e[1]-s[1]),k=new Path2D();k.roundRect(-w*.55,-w,L+w*(e===b?1.1:.55),2*w,w*.42);q.addPath(k,new DOMMatrix().translateSelf(...s).rotateSelf(atan2(e[1]-s[1],e[0]-s[0])*180/PI))}const k=new Path2D();k.arc(...b,w,0,7);q.addPath(k);return q}
function ik(a,h,l,yon){let dx=h[0]-a[0],dy=h[1]-a[1],d=hypot(dx,dy)||1;const m=min(d,l*1.98);const e=[a[0]+dx/d*m,a[1]+dy/d*m],q=Math.sqrt(max(0,l*l-m*m/4))*1.5*yon;return[[(a[0]+e[0])/2-dy/d*q,(a[1]+e[1])/2+dx/d*q],e]}
function el5(h,ac,ten,ac2=1){c.save();c.translate(...h);c.rotate(ac);S(rr(-20,-23,42,46,9),ten,{k:1.1});c.restore()}
const TEN='#ffcfa6';
const K={
 ege:{ten:TEN,ust:'#ffc21f',alt:'#2f55c4',ayak:'#e2352c',bw:46,hw:60,sac:'#6b2f1c',kas:'#4a1d10',kapus:1},
 nine:{ten:'#ffd6b4',ust:'#9b45c9',alt:'#5a2486',ayak:'#4a2a22',bw:48,hw:70,sac:'#eee9f5',kas:'#c9c2d6',gozluk:1,etek:1},
 kaptan:{ten:'#f9c49a',ust:'#27408f',alt:'#39324a',ayak:'#2b1d1a',bw:54,hw:58,sac:'#f0f0f4',kas:'#e8e8ee',sapka:'kaptan',biyik:'#f3f3f6',sakal:1},
 asci:{ten:'#eab184',ust:'#f4f1ee',alt:'#5a617c',ayak:'#3a2420',bw:64,hw:76,sac:'#231a1c',kas:'#1c1315',sapka:'asci',biyik:'#231a1c',onluk:1},
 kiz:{ten:'#c98a5e',ust:'#1fa79a',alt:'#d24b63',ayak:'#5a2c22',bw:42,hw:62,sac:'#2a1b22',kas:'#1d1217',orgu:1}};
const YUZ={normal:{kas:0,ka:0,goz:1,kap:.12,ac:0,gen:.45,gul:.15,pup:1},korku:{kas:.8,ka:-.32,goz:1.22,kap:0,ac:.35,gen:.3,gul:-.4,pup:.62},uzgun:{kas:.35,ka:-.42,goz:1,kap:.24,ac:0,gen:.35,gul:-.75,pup:1.05},cigl:{kas:1,ka:-.36,goz:1.28,kap:0,ac:1,gen:.75,gul:-.15,pup:.5},merak:{kas:.6,ka:.05,goz:1.08,kap:.05,ac:.15,gen:.25,gul:0,pup:.95}};
const yuzKar=(a,b,k)=>{const o={};for(const i in YUZ[a])o[i]=lp(YUZ[a][i],YUZ[b][i],k);return o};
function yuz(k,p){const y=p.yuz||YUZ.normal,w=p.yaw||0,q=p.pitch||0,fx=w*30,fy=q*20+6,px=(p.px||0)*9,py=(p.py||0)*10,kr=p.kirp||0;
 for(const s of[-1,1])0;
 for(const s of[-1,1]){const d=1-max(0,s*w)*.28,x=fx+s*34*d,rx=18*d*lp(1,y.goz,.6),ry=22*y.goz,l=max(y.kap,kr);c.save();c.translate(x,fy);
  if(l>.9){c.strokeStyle='#2a1418';c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(-rx,4);c.quadraticCurveTo(0,14,rx,4);c.stroke()}else{const e=el(0,0,rx,ry);c.fillStyle='#fffdf8';c.fill(e);c.save();c.clip(e);const ig=c.createLinearGradient(0,-ry,0,ry*.4);ig.addColorStop(0,'rgba(70,70,130,.45)');ig.addColorStop(1,'rgba(70,70,130,0)');c.fillStyle=ig;c.fill(e);const r=13*lp(1,y.pup,.6);c.fillStyle='#6b3a1f';c.fill(el(px,py,r));c.fillStyle='#170b0c';c.fill(el(px,py,r*.62*y.pup));c.fillStyle='#fff';c.fill(el(px-5,py-6,5*d));c.fill(el(px+5,py+6,2.4));
   c.rotate(s*y.ka*.5);c.fillStyle=ren(K[k].ten).b;c.fillRect(-40,-ry-20,80,20+l*ry*2);c.fillStyle=ren(K[k].ten).k;c.fillRect(-40,-ry+l*ry*2-1,80,5);c.restore();c.strokeStyle='#2a1418';c.lineWidth=4.5;c.beginPath();c.ellipse(0,0,rx,ry,0,PI*1.08,PI*1.92);c.stroke()}
  c.translate(0,-ry-13-y.kas*15);c.rotate(-s*y.ka*-1);S(kol([-20*d,s<0?3:0],[0,-9],[20*d,s<0?0:3],5.5,5.5),K[k].kas,{o:0,k:.4});c.restore()}
 if(K[k].gozluk){c.strokeStyle=rgb(hx('#c98a3a'));c.lineWidth=5;for(const s of[-1,1]){const d=1-max(0,s*w)*.28;c.beginPath();c.ellipse(fx+s*35*d,fy+1,28*d,28,0,0,7);c.stroke()}c.beginPath();c.moveTo(fx-7,fy);c.quadraticCurveTo(fx,fy-7,fx+7,fy);c.stroke()}
 for(const s of[-1,1]){const g=c.createRadialGradient(fx+s*56,fy+32,0,fx+s*56,fy+32,22);g.addColorStop(0,'rgba(255,90,80,.38)');g.addColorStop(1,'rgba(255,90,80,0)');c.fillStyle=g;c.fillRect(fx+s*56-24,fy+8,48,48)}
 // agiz
 c.save();c.translate(fx*1.2,fy+44+q*5);const hw=11+20*y.gen,m=y.gul,o=y.ac;c.lineCap='round';if(o<.07){c.strokeStyle='#4a1518';c.lineWidth=5;c.beginPath();c.moveTo(-hw,-m*6);c.quadraticCurveTo(0,m*13,hw,-m*6);c.stroke()}else{const mp=P(p=>{p.moveTo(-hw,-m*5);p.bezierCurveTo(-hw*.6,-7,hw*.6,-7,hw,-m*5);p.bezierCurveTo(hw*1.05,o*34+m*6,-hw*1.05,o*34+m*6,-hw,-m*5)});c.fillStyle='#4b0f1a';c.fill(mp);c.save();c.clip(mp);c.fillStyle='#ff6f76';c.fill(el(0,o*28+7,hw*.7,12));c.fillStyle='#fff';c.fill(rr(-hw*.8,-16,hw*1.6,16+o*5,4));c.restore();c.strokeStyle='#3a0c14';c.lineWidth=3.5;c.stroke(mp)}c.restore();
 if(K[k].biyik){const b=o*4;S(cok([[fx*1.35-17,fy+37-b,20,10],[fx*1.35+17,fy+37-b,20,10],[fx*1.35-35,fy+33-b,9,8],[fx*1.35+35,fy+33-b,9,8]]),K[k].biyik,{k:.6})}}
function kafa(k,p,t){const d=K[k],w=p.yaw||0,arka=p.arka,sv=(p.sv||0); // sv: sac savrulma
 if(k==='kiz')S(kol([-20,-20],[-60+sv*20,60],[-54+sv*46,130],26,14),d.sac);
 if(k==='nine')S(cok([[-w*14,-112,38]]),d.sac);
 if(k==='nine'||k==='kiz')S(rr(-93-w*8,-86,186,k==='kiz'?176:120,34),d.sac);
 kutu(-80,-78,160,154,30,arka?d.sac:d.ten,w,26);if(d.sakal&&!arka)S(P(p=>{p.moveTo(-84,14);p.quadraticCurveTo(-70,46,-30,48);p.lineTo(w*24+30,48);p.quadraticCurveTo(70,46,84,14);p.quadraticCurveTo(92,100,0,112);p.quadraticCurveTo(-92,100,-84,14)}),d.sac);
 if(!arka)yuz(k,p);const u=sv*8;
 if(k==='ege'){const n=[[-82,-28,24],[-76,-60,30],[-48,-86,34],[-10,-98,37],[32,-92,35],[66,-70,32],[84,-34,24]];S(cok(n.map(([x,y,r],i)=>[x-w*6+u*(-y/90)+sin(t*3+i)*1.3,y+sin(t*4+i*2)*1.2,r])),d.sac);if(!arka)for(const[x,y,a]of[[-58,-52,-.12],[-21,-47,.05],[17,-50,-.05],[54,-52,.12]]){c.save();c.translate(x+w*12+u*.4,y+(p.pitch||0)*8);c.rotate(a+sin(t*4+x)*.02);S(rr(-22,-25,43,50,11),d.sac);c.restore()}else S(cok([[-50,10,38],[0,20,46],[50,10,38],[-36,-40,46],[36,-40,46]]),d.sac,{o:0})}
 if(k==='nine'&&!arka)S(P(p=>{const x=w*16;p.moveTo(-90,-10);p.quadraticCurveTo(-86,-88,x,-84);p.quadraticCurveTo(88,-88,90,-10);p.quadraticCurveTo(70,-50,x,-48);p.quadraticCurveTo(-66,-50,-90,-10)}),d.sac);
 if(k==='kiz'&&!arka)S(P(p=>{const x=w*18;p.moveTo(-90,6);p.quadraticCurveTo(-96,-90,0,-88);p.quadraticCurveTo(96,-90,90,6);p.quadraticCurveTo(76,-24,60+x*.3,-34);p.quadraticCurveTo(x,-24,-50+x,-40);p.quadraticCurveTo(-80,-20,-90,6)}),d.sac);
 const hy=p.sy||0,ha=p.sa||0;c.save();c.translate(p.sx||0,-58-hy);c.rotate(ha);
 if(d.sapka==='kaptan'){S(P(p=>{p.moveTo(-88,2);p.lineTo(-104,-44);p.quadraticCurveTo(0,-88,104,-44);p.lineTo(88,2);p.closePath()}),'#25366f',{k:1.2});S(rr(-90,-10,180,22,8),'#f2b632');if(!arka){S(P(p=>{p.moveTo(-74+w*14,12);p.quadraticCurveTo(w*24,44,74+w*14,12);p.quadraticCurveTo(w*20,2,-74+w*14,12)}),'#151a2e');S(el(w*26,-26,13),'#f2b632',{o:2})}}
 if(d.sapka==='asci'){const b=sin(t*9)*2;S(cok([[-52,-58+b,42],[0,-80-b,50],[52,-58+b,42]]),'#fbf8f4',{k:1.3});S(rr(-76,-40,152,50,10),'#efeae6')}c.restore()}
// p: x,y,s,f,l(egim),cr(comelme),sq, hl/hr eller, fl/fr ayaklar, kafa: kr,yaw,pitch,px,py,yuz,kirp ; tut: elde cizilecek
function adam(k,p,t){const d=K[k];c.save();c.translate(p.x,p.y);const s=p.s||1,sq=p.sq||1;c.fillStyle='rgba(5,8,40,.35)';if(!p.golgeYok)c.fill(el(0,4,78*s,13*s));c.scale(s*(p.f||1)/Math.sqrt(sq),s*sq);
 const cr=p.cr||0,hip=[p.hx||0,-100+cr],a=p.l||0,D=([x,y])=>[hip[0]+x*cos(a)-y*sin(a),hip[1]+x*sin(a)+y*cos(a)],fl=p.fl||[-26,0],fr=p.fr||[26,0],yon=p.yan?-1:0;
 for(const[f,s2]of[[fl,-1],[fr,1]]){const S0=[hip[0]+s2*26*(p.yan?.4:1),hip[1]],F=[f[0],f[1]-16],[e,h]=ik(S0,F,46,yon||-s2*.35);S(uzuv(S0,e,h,23),d.alt,{k:1.1});c.save();c.translate(h[0],h[1]);c.rotate((p.yan?kl(f[1]/90,-1,0)*-.9:0));const y0=p.yan?1:s2*.5;S(rr(-25+max(0,p.yan?0:0),-10,p.yan?58:50,27,8),d.ayak);c.restore()}
 const SL=D([-d.bw+4,-112]),SR=D([d.bw-4,-112]),hl=p.hl||[-64,-70+cr],hr=p.hr||[64,-70+cr];
 const kolc=(A,h,s2,g)=>{const[e,b]=ik(A,h,56,(p.dir||1)*-s2);S(uzuv(A,e,b,24),d.ust,{k:1.2});{const q=atan2(b[1]-e[1],b[0]-e[0]);c.save();c.translate(...b);c.rotate(q);S(rr(-9,-28,15,56,6),d.ust);c.restore()}const an=atan2(b[1]-e[1],b[0]-e[0]);el5([b[0]+cos(an)*13,b[1]+sin(an)*13],an,d.ten,g??.8)};
 if(p.yan||p.arka)kolc(SL,hl,-1,p.gl);
 c.save();c.translate(...hip);c.rotate(a);const fw=(p.sv||0)*10;
 
 kutu(-d.bw-6,-138,d.bw*2+12,d.etek?146:158,13,d.ust,p.yaw||0,16);if(d.etek)kutu(-d.hw+4+fw*.4,-6,d.hw*2-8,66,12,d.alt,p.yaw||0,14);
 if(!p.arka){const x=(p.yaw||0)*16;if(d.onluk)S(P(q=>{q.moveTo(-32+x,-104);q.lineTo(32+x,-104);q.lineTo(46+x,-50);q.lineTo(52+x,14);q.lineTo(-52+x,14);q.lineTo(-46+x,-50);q.closePath()}),'#ffffff',{o:2});
  if(k==='kiz')S(rr(-13+x,-130,26,140,3),'#f2efe6',{o:1});if(k==='ege'){S(rr(-15+x,-128,30,144,3),'#eee6ea',{o:1});for(const s2 of[-1,1])S(rr(x+s2*18-5,-130,10,147,3),'#ffe08a',{o:1});c.strokeStyle='rgba(0,0,0,0)';c.lineWidth=5;c.beginPath();c.moveTo(x,-124);c.quadraticCurveTo(x+4,-50,x,22);c.stroke();for(const s2 of[-1,1])S(rr(s2*34+x*.6-15,-30,30,26,6),d.ust,{o:2})}
  if(k==='kaptan')for(const y of[-88,-54,-20])for(const s2 of[-1,1])S(el(x+s2*17,y,6),'#f2b632',{o:2});
  if(k==='nine')for(const y of[-96,-68,-42])S(el(x,y,5.5),'#ffe0a0',{o:2});}
 else if(d.kapus)S(rr(-40,-112,80,58,16),d.ust);else if(d.onluk){c.strokeStyle='#d9d4d0';c.lineWidth=9;c.beginPath();c.moveTo(-d.bw,-46);c.lineTo(d.bw,-46);c.stroke()}
 c.translate(0,-134);c.rotate((p.kr||0)-a*.6);c.translate(0,-76);if(d.kapus){c.save();c.translate(0,76);S(rr(-66,-13,132,30,14),'#ffd768');c.restore()}kafa(k,p,t);c.restore();
 if(p.tut)p.tut(hl,hr);if(!(p.yan||p.arka))kolc(SL,hl,-1,p.gl);kolc(SR,hr,1,p.gr);if(p.son)p.son(hl,hr);c.restore()}
function isi(x,y,r,h,o=1){c.save();c.globalCompositeOperation='screen';const g=c.createRadialGradient(x,y,0,x,y,r),a=hx(h);g.addColorStop(0,rgb(a,o));g.addColorStop(.25,rgb(a,o*.42));g.addColorStop(.6,rgb(a,o*.1));g.addColorStop(1,rgb(a,0));c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function fener(x,y,s,yan,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.strokeStyle='#3a2018';c.lineWidth=6;c.beginPath();c.arc(0,4,15,PI,0);c.stroke();c.fillStyle=yan>.05?rgb(mx(hx('#3a3344'),hx('#ffd878'),yan)):'#2b2a40';c.fill(rr(-20,16,40,48,5));S(P(p=>{p.moveTo(-28,18);p.lineTo(-14,2);p.lineTo(14,2);p.lineTo(28,18);p.closePath()}),'#a4562c');S(rr(-28,62,56,12,4),'#a4562c');for(const i of[-22,-1,20])S(rr(i,18,4,44,1),'#a4562c',{o:1});c.restore();if(yan>.05){isi(x,y+40*s,230*s,'#ffa63d',.75*yan)}}
