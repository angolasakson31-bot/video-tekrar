# Uretim hatti. Her asama girdisinin ozetini saklar: degismeyen is tekrar yapilmaz, kesilen yerden devam eder.
#   studyo.py yeni PROJE | uret PROJE [--onizleme] | durum PROJE | onayla PROJE
import sys,subprocess,shutil,time as Z,numpy as np
from difflib import SequenceMatcher as SM
from ortak import *; import varlik as V
PY=sys.executable; ENG=[yol("engine",x) for x in("modeller.js","studyo.js","kamera.js","modeller2.js","modeller3.js","modeller4.js","modeller5.js","modeller6.js")]; SR=48000; ON=.12
kos=lambda *a,**k:subprocess.run([str(x) for x in a],check=True,**k)
class Proje:
    def __init__(s,ad): s.ad=ad; s.d=proje(ad); s.y=lambda *a:os.path.join(s.d,*a); s.c=db()
    def asama(s,ad,girdi,is_,cikti=()):
        h=ozet(*girdi); e=s.c.execute("SELECT * FROM asama WHERE proje=? AND asama=?",(s.ad,ad)).fetchone()
        if e and e["durum"]=="tamam" and e["ozet"]==h and all(os.path.exists(x) for x in cikti): print(f"  {ad:8} degismedi, atlandi"); return
        t=Z.time(); kay=lambda d,n="":(s.c.execute("INSERT OR REPLACE INTO asama VALUES(?,?,?,?,?,?,?)",(s.ad,ad,d,h,round(Z.time()-t,1),n,Z.strftime("%F %T"))),s.c.commit()); kay("calisiyor")
        try: n=is_() or ""; kay("tamam",str(n)); print(f"  {ad:8} tamam {Z.time()-t:6.1f} sn {n}",flush=True)
        except BaseException as x: kay("hata",str(x)[:300]); s.c.execute("INSERT INTO hata VALUES(?,?,?,?)",(s.ad,ad,str(x)[:1000],Z.strftime("%F %T"))); s.c.commit(); raise SystemExit(f"  {ad} HATA: {x}\n  Ayni komut bu asamadan devam eder.")
def an(x,b,son,kel): # 0-1 oran | "@kelime" | "@kelime+0.3"  -> sahne saniyesi
    if x is None: return son-b
    if isinstance(x,(int,float)): return x*(son-b)
    m=re.match(r"@([^+\-]+)([+-][\d.]+)?$",x); k=low(m[1]); w=next((w for w in kel if low(w[0]).startswith(k)),None)
    if not w: raise ValueError(f"zaman isareti bulunamadi: {x}")
    return max(0,w[1]-b+float(m[2] or 0))
def plan_kontrol(P):
    S=oku(P.y("scene_data","scenes.json")); atm=oku(yol("templates","atmosfer.json")); hata=[]; used=[]; ids=[s["id"] for s in S["scenes"]]
    if len(set(ids))<len(ids): hata.append("ayni sahne kimligi iki kez")
    for s in S["scenes"]:
        for a in("id","narration","location","camera","atmosphere"):
            if a not in s: hata.append(f"{s.get('id')}: {a} eksik")
        if s.get("atmosphere") not in atm: hata.append(f"{s['id']}: atmosfer yok {s.get('atmosphere')}")
        for r in [s["location"],*[c["id"] for c in s.get("characters",[])],*[a["anim"] for c in s.get("characters",[]) for a in c.get("actions",[])],*[p["id"] for p in s.get("props",[])],*[x["id"] for x in s.get("sfx",[])]]:
            if not V.coz(r): hata.append(f"{s['id']}: kutuphanede yok -> {r}")
            else: used.append((s["id"],oku(V.coz(r))))
    if hata: raise ValueError("; ".join(hata))
    P.c.execute("DELETE FROM kullanim WHERE proje=?",(P.ad,)); P.c.executemany("INSERT OR IGNORE INTO kullanim VALUES(?,?,?,?)",[(P.ad,a["id"],a["surum"],i) for i,a in used]); P.c.commit()
    yaz(P.y("assets_used","liste.json"),sorted({f"{a['id']}@{a['surum']}" for _,a in used})); return f"{len(ids)} sahne, {len({a['id'] for _,a in used})} varlik kutuphaneden"
def seslendir(P):
    S=oku(P.y("scene_data","scenes.json")); ref=ses_dosyasi(S.get("voice","VOICE_001")); K=P.y("audio","kayit"); os.makedirs(K,exist_ok=True); J=[]
    for s in S["scenes"]:
        for m in [x for x in s["narration"] if x] if isinstance(s["narration"],list) else [s["narration"]]:
            if m: J.append([os.path.join(K,ozet(m,ref)),m])
    if S.get("ses_kaydi"): # hazir kayit (ses_bol.py ile bolunmus, or. Google sesi): yeniden seslendirme yok
        sf=P.y("audio","secim.json"); sec=oku(sf) if os.path.exists(sf) else {}; ek=[m for _,m in J if not sec.get(m) or not os.path.exists(os.path.join(K,sec[m]))]
        if ek: raise RuntimeError(f"hazir kayitta eksik {len(ek)} cumle, once ses_bol.py calistir: {ek[0]}")
        return f"hazir kayit {S['ses_kaydi']}: {len(sec)} cumle"
    import librosa; from faster_whisper import WhisperModel; W=None; pf=os.path.join(K,"puan.json"); pu=oku(pf) if os.path.exists(pf) else {}; en=lambda kok:max((x for x in pu if x.startswith(os.path.basename(kok)+"_")),key=lambda x:pu[x]["puan"],default=None)
    for toh in("1,2","3,4","5,6,7"): # iyi kayit cikinca durur, yalniz zayif cumle icin yeni deneme yapar
        ek=[[k,m] for k,m in J if not en(k) or pu[en(k)]["puan"]<1.05]
        if not ek: break
        n=min(2,len(ek)); pr=[subprocess.Popen([PY,yol("pipeline","seslendir.py"),ref,str(i),str(n)],stdin=subprocess.PIPE,env={**os.environ,"T":str(4//n),"TOHUM":toh}) for i in range(n)]
        for p in pr: p.stdin.write(json.dumps(ek).encode()); p.stdin.close()
        if any([p.wait() for p in pr]): raise RuntimeError("seslendirme basarisiz")
        for kok,m in ek:
            for f in sorted(glob.glob(kok+"_*.wav")):
                b=os.path.basename(f)
                if b in pu: continue
                W=W or WhisperModel(os.path.join(MODEL,"asr"),compute_type="int8",cpu_threads=4); w=[[q.word,q.start,q.end,q.probability] for z in W.transcribe(librosa.load(f,sr=16000)[0],language="tr",beam_size=5,word_timestamps=True)[0] for q in z.words]
                pu[b]=dict(puan=SM(None,low(" ".join(q[0].strip() for q in w)),low(m)).ratio()+.15*float(np.mean([q[3] for q in w] or [0])),kelime=w)
        yaz(pf,pu)
    sec={m:en(k) for k,m in J}; yaz(P.y("audio","secim.json"),sec); m=min(sec,key=lambda m:pu[sec[m]]["puan"]); return "en zayif cumle %.2f: %s"%(pu[sec[m]]["puan"],m)
def kalin(y,tmp,n=-4): # dev sesi: sozcukler net kalsin diye rubberband, sure degismez
    import soundfile as sf; sf.write(tmp,y,SR); kos("ffmpeg","-v","error","-y","-i",tmp,"-af",f"apad=pad_dur=0.3,rubberband=pitch={2**(n/12):.4f}:formant=shifted:pitchq=quality,equalizer=f=3500:t=q:w=.9:g=5",tmp+"b.wav"); k=sf.read(tmp+"b.wav")[0][:len(y)]; os.remove(tmp); os.remove(tmp+"b.wav"); return np.pad(k,(0,len(y)-len(k)))
def zamanla(P):
    import librosa,soundfile as sf
    S=oku(P.y("scene_data","scenes.json")); sec=oku(P.y("audio","secim.json")); pu=oku(P.y("audio","kayit","puan.json")); hiz=S.get("speed",1.05); t=ON; K=[]; par=[]; R=[]; bas=0
    for si,s in enumerate(S["scenes"]):
        kel=[]; t+=s.get("lead",0)
        for m in (s["narration"] if isinstance(s["narration"],list) else [s["narration"]]):
            if not m: continue
            y=librosa.load(P.y("audio","kayit",sec[m]),sr=SR)[0]; iv=librosa.effects.split(y,top_db=38,frame_length=2048,hop_length=256); a=max(0,iv[0][0]-int(.03*SR)); e=min(len(y),iv[-1][1]+int(.09*SR)); y=y[a:e]
            if S.get("hece_hizi"): hiz=float(np.clip((S["hece_hizi"]/(max(1,len(re.findall("[aeıioöuü]",low(m))))/(len(y)/SR)))**.75,.92,1.5)) if not s.get("hiz") else s["hiz"] # cumleler arasi tempo farkini yumusat
            tmp=P.y("audio","_a.wav"); sf.write(tmp,y,SR); kos("ffmpeg","-v","error","-y","-i",tmp,"-af",f"atempo={hiz}",tmp+"b.wav"); y=sf.read(tmp+"b.wav")[0]; os.remove(tmp); os.remove(tmp+"b.wav"); y=y/np.sqrt(np.mean(y[np.abs(y)>.01]**2))*.11*s.get("ses_guc",1); q=min(len(y),480); y[:q]*=np.linspace(0,1,q); y[-q:]*=np.linspace(1,0,q); d=len(y)/SR; dv=s.get("dev_sesi"); w_=pu[sec[m]]["kelime"]
            if dv:
                i0=0 if dv is True else int(max(0,(next(q[1] for q in w_ if low(dv) in low(q[0]))-a/SR)/hiz-.05)*SR); k_=kalin(y[i0:],P.y("audio","_k.wav")); k_=k_+.18*np.concatenate([np.zeros(int(.09*SR)),k_])[:len(k_)]; z_=min(480,len(k_)); k_[:z_]*=np.linspace(0,1,z_); k_=k_/np.sqrt(np.mean(k_[np.abs(k_)>.01]**2))*.13; y=np.concatenate([y[:i0],k_])
            par.append((t,y))
            w=pu[sec[m]]["kelime"]; B="".join(low(x) for x in m.split()); tc=[]
            for x in w: n=max(1,len(low(x[0]))); tc+=[(x[1]+(x[2]-x[1])*i/n,x[1]+(x[2]-x[1])*(i+1)/n) for i in range(n)]
            p=0; f=lambda x:t+min(d,max(0,(x-a/SR)/hiz))
            for x in m.split(): n=len(low(x)); i0=min(len(tc)-1,round(p/len(B)*len(tc))); i1=min(len(tc)-1,max(i0,round((p+n)/len(B)*len(tc))-1)); kel.append([x,round(f(tc[i0][0]),3),round(f(tc[i1][1]),3)]); p+=n
            t+=d+.16
        t+=s.get("hold",0); son=round(t*FPS)/FPS if si<len(S["scenes"])-1 else round((t+S.get("tail",.8))*FPS)/FPS; r=json.loads(json.dumps(s)); r.update(bas=bas,bit=son,k0=round(bas*FPS),k1=round(son*FPS),kelimeler=kel); f=lambda x:round(an(x,bas,son,kel),3)
        for c in r.get("characters",[]):
            for a in c.get("actions",[]): a["t0"]=f(a.get("at",0)); a["t1"]=f(a.get("until")); a["tut"]=a.get("hold",False)
            c["faces"]=[dict(face=q["face"],t0=f(q.get("at",0))) for q in c.get("faces",[])]
            if isinstance(c.get("face"),list): [q.update(t0=f(q.get("at",0))) for q in c["face"]]
            if isinstance(c.get("donuk"),dict): D=c["donuk"]; D["t0"]=f(D.get("at",0)); D["t1"]=f(D["until"]) if "until" in D else 1e9
            elif c.get("donuk"): c["donuk"]=dict(t0=0,t1=1e9)
            for q in c.get("kol",[]): q["t0"]=f(q.get("at",0))
            if "go" in c: c["go"]=[f(x)/(son-bas) for x in c["go"]]
            if "yukAt" in c: c["yukAt"]=[f(x) for x in c["yukAt"]]
        for q in r.get("simsek",[])+r.get("pencereSon",[]): q["t0"]=f(q.get("at",0))
        for q in r["camera"].get("keys",[]): q["t0"]=f(q.get("at",0))
        for q in r["camera"].get("sars",[]): q["t0"]=f(q.get("at",0))
        r["camera"]["sure"]=round(son-bas,3)
        for p in r.get("props",[]):
            if "at" in p: p["t0"]=f(p["at"])
            for k in p.get("keys",[]): k["t0"]=f(k.get("at",0))
        for x in r.get("sfx",[]): x["t0"]=round(bas+f(x.get("at",0)),3)
        # ayak sesleri yuruyus dongusunden kendiliginden cikar
        for c in r.get("characters",[]):
            an_=next((oku(V.coz(a["anim"])) for a in c.get("actions",[]) if oku(V.coz(a["anim"])).get("byDistance")),None)
            if an_ and c.get("end"):
                L=float(np.hypot(c["end"][0]-c["start"][0],c["end"][1]-c["start"][1])); g=c.get("go",[0,1]); boy=oku(V.coz(c["id"]))["params"].get("boy",1); n=1
                while n*.5*an_["stride"]*boy<L: r.setdefault("sfx",[]).append(dict(id=r.get("step_sfx","SFX_001"),t0=round(bas+(g[0]+(g[1]-g[0])*n*.5*an_["stride"]*boy/L)*(son-bas),3),gain=.16,oto=True)); n+=1
        R.append(r); K+=[[s["id"],*k] for k in kel]; bas=son
    N=int(bas*SR); A=np.zeros(N+SR)
    for a,y in par: i=int(a*SR); y=y[:len(A)-i]; A[i:i+len(y)]+=y
    A=A[:N]; sf.write(P.y("audio","anlatim.wav"),A,SR)
    F=np.zeros(N+SR*8); mz=np.zeros(N+SR)
    for r in R:
        for x in r.get("sfx",[]):
            y=sf.read(ses_dosyasi(x["id"]))[0]; i=int(x["t0"]*SR); q=x.get("until_end"); y=y[:int((r["bit"]-x["t0"])*SR)] if q else y; y=y[:len(F)-i].copy(); z=min(2400,len(y)); y[-z:]*=np.linspace(1,0,z); F[i:i+len(y)]+=y*x.get("gain",.4)
    amb=S.get("ambience")
    if amb: y=sf.read(ses_dosyasi(amb["id"]))[0]; F[:N]+=np.resize(y,N)*amb.get("gain",.08)
    B=S.get("music",[]); 
    for j,b in enumerate(B):
        i0=int(next(r["bas"] for r in R if r["id"]==b["from"])*SR); i1=int(next(r["bas"] for r in R if r["id"]==B[j+1]["from"])*SR) if j+1<len(B) else N; y=np.resize(sf.read(ses_dosyasi(b["id"]))[0],i1-i0+int(.4*SR))[:len(mz)-i0].copy(); z=int(.4*SR); y[:z]*=np.linspace(0,1,z); y[-z:]*=np.linspace(1,0,z); mz[i0:i0+len(y)]+=y*b.get("gain",1)
    z=int(.6*SR); mz=mz[:N]; mz[-z:]*=np.linspace(1,0,z); F=F[:N]; F[-z:]*=np.linspace(1,0,z); sf.write(P.y("audio","efekt.wav"),np.clip(F,-1,1),SR); sf.write(P.y("audio","muzik.wav"),mz*.6,SR)
    e=np.array([np.sqrt(np.mean(A[int(i/FPS*SR):int((i+1)/FPS*SR)]**2)+1e-12) for i in range(round(bas*FPS))]); e=np.convolve(e,[.25,.5,.25],"same"); e=np.clip(e/np.percentile(e,95),0,1)
    ids={x for r in R for x in [r["location"],*[c["id"] for c in r.get("characters",[])],*[p["id"] for p in r.get("props",[])]]}; an_ids={a["anim"] for r in R for c in r.get("characters",[]) for a in c.get("actions",[])}
    yaz(P.y("scene_data","film.json"),dict(fps=FPS,sure=bas,sahneler=R,varlik={i:oku(V.coz(i)) for i in ids},anim={i:oku(V.coz(i)) for i in an_ids},atmosfer=oku(yol("templates","atmosfer.json")),zarf=[round(float(x),2) for x in e]))
    G=[]
    for k in K:
        if G and G[-1][0][0]==k[0] and len(G[-1])<3 and sum(len(q[1]) for q in G[-1])+len(k[1])<17 and G[-1][-1][1][-1] not in ".,!?:": G[-1].append(k)
        else: G.append([k])
    ts=lambda x:f"{int(x//3600)}:{int(x//60%60):02d}:{x%60:05.2f}"; bu=lambda s:s.replace("i","İ").replace("ı","I").upper().rstrip(".,"); o=[open(yol("templates","altyazi_bas.ass"),encoding="utf8").read().rstrip()]
    for gi,g in enumerate(G):
        for i,k in enumerate(g):
            b=k[2] if i else g[0][2]; nx=g[i+1][2] if i+1<len(g) else min(k[3]+.25,G[gi+1][0][2] if gi+1<len(G) else bas)
            if nx>b: o.append(f"Dialogue: 0,{ts(b)},{ts(nx)},A,,0,0,0,,{{\\pos(540,1335)}}"+(r"{\fscx86\fscy86\t(0,90,\fscx100\fscy100)}" if i==0 else "")+" ".join((r"{\c&H1FD8FF&}"+bu(q[1])+r"{\c&HFFFFFF&}") if j==i else bu(q[1]) for j,q in enumerate(g)))
    os.makedirs(P.y("subtitles"),exist_ok=True); open(P.y("subtitles","altyazi.ass"),"w",encoding="utf8").write("\n".join(o)); return f"{bas:.2f} sn, {round(bas*FPS)} kare"
def sahne_ozet(F,s,mot):
    ids=[s["location"],*[c["id"] for c in s.get("characters",[])],*[p["id"] for p in s.get("props",[])]]; g={k:v for k,v in s.items() if k not in("narration","sfx","kelimeler")}; kon=any(c.get("talk") for c in s.get("characters",[]))
    return ozet(g,[F["varlik"][i] for i in ids],[F["anim"][a["anim"]] for c in s.get("characters",[]) for a in c.get("actions",[])],F["atmosfer"][s["atmosphere"]],F["zarf"][s["k0"]:s["k1"]] if kon else 0,mot)
def ciz(P):
    fj=P.y("scene_data","film.json"); F=oku(fj); mot=ozet(*ENG); is_=[]; R=P.y("renders")
    for s in F["sahneler"]:
        h=sahne_ozet(F,s,mot); v=os.path.join(R,s["id"]+".mp4"); m=os.path.join(R,s["id"]+".json"); 
        if os.path.exists(v) and os.path.exists(m) and oku(m)["ozet"]==h: continue
        k=os.path.join(R,"kare",s["id"]); im=os.path.join(k,"ozet"); 
        if os.path.isdir(k) and (not os.path.exists(im) or open(im).read()!=h): shutil.rmtree(k)
        os.makedirs(k,exist_ok=True); open(im,"w").write(h); is_.append((s,h,v,m,k))
    if not is_: return "butun sahneler hazir"
    n=int(os.environ.get("ISCI","4")); sec=",".join(s["id"] for s,*_ in is_)
    for deneme in range(2): # en fazla bir tekrar; var olan kareler yeniden cizilmez
        pr=[subprocess.Popen(["node",yol("engine","render.cjs"),"kareler",fj,os.path.join(R,"kare"),str(i),str(n),sec]) for i in range(n)]; kod=[p.wait() for p in pr]
        if not any(kod): break
    else: raise RuntimeError("cizim iki denemede de basarisiz")
    for s,h,v,m,k in is_:
        ad=s["k1"]-s["k0"]
        if len(glob.glob(k+"/*.jpg"))!=ad: raise RuntimeError(f"{s['id']}: kare eksik")
        kos("ffmpeg","-v","error","-y","-framerate",FPS,"-i",k+"/%05d.jpg","-c:v","libx264","-preset","veryfast","-crf",12,"-pix_fmt","yuv420p",v); yaz(m,dict(ozet=h,kare=ad,varlik={i:F["varlik"][i]["surum"] for i in [s["location"],*[c["id"] for c in s.get("characters",[])]]})); shutil.rmtree(k)
    kos("node",yol("engine","render.cjs"),"kamera",fj,P.y("scene_data","kamera.json"),"108"); return f"{len(is_)} sahne cizildi: {sec}"
def kurgula(P):
    F=oku(P.y("scene_data","film.json")); S=oku(P.y("scene_data","scenes.json")); g=S.get("mix",{}); l=P.y("renders","liste.txt"); open(l,"w").write("".join(f"file '{s['id']}.mp4'\n" for s in F["sahneler"])); os.makedirs(P.y("final_video"),exist_ok=True); c=P.y("final_video","video.mp4")
    kos("ffmpeg","-v","error","-y","-f","concat","-safe",0,"-i",l,"-i",P.y("audio","anlatim.wav"),"-i",P.y("audio","muzik.wav"),"-i",P.y("audio","efekt.wav"),"-filter_complex",f"""[0:v]ass={P.y('subtitles','altyazi.ass')}:fontsdir={yol('fonts')},format=yuv420p[v];
[1:a]{g['ses']+',' if g.get('ses') else ''}aformat=channel_layouts=stereo,highpass=f=80,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,asplit=3[s][k][k2];[2:a]aformat=channel_layouts=stereo,volume={g.get('music',.3)}[m];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=450[md];[3:a]aformat=channel_layouts=stereo,volume={g.get('sfx',.45)}[f0];[f0][k2]sidechaincompress=threshold=0.03:ratio=4:attack=12:release=220[f];[s][md][f]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=.74:level=0[a]""","-map","[v]","-map","[a]","-r",FPS,"-c:v","libx264","-preset","medium","-crf",19,*(["-maxrate",str(int(700e6/F["sure"])),"-bufsize",str(int(1400e6/F["sure"]))] if F["sure"]>90 else []),"-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar",48000,"-movflags","+faststart","-t",f"{F['sure']:.4f}",c); return os.path.relpath(c,KOK)
def uret(ad,oniz=False,kalite=True):
    V.esitle(True); P=Proje(ad); sc=P.y("scene_data","scenes.json"); print(ad); kod=lambda f:open(f).read()
    P.asama("plan",[sc],lambda:plan_kontrol(P)); N=[[s["narration"]] for s in oku(sc)["scenes"]]
    P.asama("ses",[N,oku(sc).get("voice","")],lambda:seslendir(P),[P.y("audio","secim.json")])
    kul=[V.coz(x) for x in oku(P.y("assets_used","liste.json"))]
    P.asama("zaman",[sc,P.y("audio","secim.json"),yol("templates","atmosfer.json"),yol("pipeline","studyo.py"),*kul],lambda:zamanla(P),[P.y("scene_data","film.json"),P.y("audio","anlatim.wav")])
    # ucuz on kontrol: kamera hatalari pahali cizimden once yakalanir
    r=subprocess.run([PY,yol("quality-control","denetci.py"),ad,"--on"]);
    if r.returncode==2: subprocess.run([PY,yol("quality-control","duzelt.py"),ad,"--on"],check=True); return uret(ad,oniz,kalite) if oku(P.y("quality_reports","duzeltme.json"))["uygulandi"] else sys.exit("On kontrol kritik hatayi gideremedi, insan karari gerekli.")
    if oniz: kos("node",yol("engine","render.cjs"),"onizleme",P.y("scene_data","film.json"),P.y("renders","onizleme"),"360"); kos("ffmpeg","-v","error","-y","-pattern_type","glob","-i",P.y("renders","onizleme","*.jpg"),"-vf",f"scale=270:-1,tile=9x{-(-len(oku(P.y('scene_data','film.json'))['sahneler'])//3)}","-frames:v",1,P.y("renders","onizleme.jpg")); print("  onizleme:",P.y("renders","onizleme.jpg")); return
    F=oku(P.y("scene_data","film.json")); mot=ozet(*ENG); P.asama("cizim",[[sahne_ozet(F,s,mot) for s in F["sahneler"]]],lambda:ciz(P),[P.y("renders",s["id"]+".mp4") for s in F["sahneler"]])
    P.asama("kurgu",[P.y("subtitles","altyazi.ass"),oku(sc).get("mix",{}),oku(P.y("scene_data","film.json"))["sure"],[ozet(P.y("renders",s["id"]+".mp4")) for s in F["sahneler"]],ozet(P.y("audio","anlatim.wav")),ozet(P.y("audio","muzik.wav")),ozet(P.y("audio","efekt.wav"))],lambda:kurgula(P),[P.y("final_video","video.mp4")])
    if kalite:
        for tur in range(1,5):
            r=subprocess.run([PY,yol("quality-control","denetci.py"),ad,"--tur",str(tur)]).returncode
            if r==0: print("  kalite   GECTI. Yayin yapilmadi, onayini bekliyor: studyo.py onayla",ad); return
            if tur==4: break
            subprocess.run([PY,yol("quality-control","duzelt.py"),ad],check=True)
            if not oku(P.y("quality_reports","duzeltme.json"))["uygulandi"]: break
            uret(ad,kalite=False)
        sys.exit("  kalite   GECMEDI: otomatik duzeltme yetmedi, insan karari gerekli. Rapor: quality_reports/")
if __name__=="__main__":
    k,ad=(sys.argv[1:3]+["",""])[:2]
    if k=="yeni":
        for x in "source_story research script scene_data assets_used audio subtitles renders quality_reports final_video".split(): os.makedirs(yol("projects",ad,x),exist_ok=True)
        shutil.copy(yol("templates","scenes.ornek.json"),yol("projects",ad,"scene_data","scenes.json")); print("projects/"+ad)
    elif k=="uret": uret(ad,"--onizleme" in sys.argv)
    elif k=="durum": [print(f"{x['asama']:8} {x['durum']:9} {x['sure']:7} sn  {x['not_']}") for x in db().execute("SELECT * FROM asama WHERE proje=? ORDER BY zaman",(ad,))]
    elif k=="onayla":
        x=db().execute("SELECT karar FROM kalite WHERE proje=? ORDER BY rowid DESC",(ad,)).fetchone()
        if not x or x[0]!="PASS": sys.exit("Son kalite karari PASS degil, onaylanamaz.")
        yaz(proje(ad)+"/final_video/onay.json",dict(onay=True,video=ozet(proje(ad)+"/final_video/video.mp4"),zaman=Z.strftime("%F %T"))); print("onaylandi (yayin adimi henuz yok)")
    else: print(open(__file__).read().split("\n")[1])
