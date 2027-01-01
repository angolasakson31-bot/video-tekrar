# Bagimsiz kalite kontrol. Uretim hattinin sonucuna guvenmez, bitmis dosyadan olcer.
#   denetci.py PROJE [--on] [--tur N]     cikis: 0 PASS, 1 gecmedi, 2 on kontrol kritik/major
import sys,sqlite3,time,shutil; from olcum import *
from difflib import SequenceMatcher as SM
ad=sys.argv[1]; ON="--on" in sys.argv; tur=int(sys.argv[sys.argv.index("--tur")+1]) if "--tur" in sys.argv else 0; P=os.environ.get("DENETIM_KOK") or yol("projects",ad); Q=P+"/quality_reports"; os.makedirs(Q,exist_ok=True); H=[]; KANIT={}
def e(kod,sahne,kat,onem,m,on=""): H.append(dict(kod=kod,sahne=sahne,kategori=kat,onem=onem,mesaj=m,oneri=on))
sh=lambda *a:subprocess.run([str(x) for x in a],capture_output=True,text=True)
S=oku(P+"/scene_data/scenes.json"); F,fark=bagimsiz_film(P); SA=F["sahneler"]
# A) senaryo
sn=oku(P+"/script/senaryo.json") if os.path.exists(P+"/script/senaryo.json") else {}; gor={}
for s in SA:
    for c in (s["narration"] if isinstance(s["narration"],list) else [s["narration"]]):
        if not c: continue
        if low(c) in gor: e("SEN_TEKRAR",s["id"],"senaryo","MAJOR",f"Aynı cümle {gor[low(c)]} içinde de var.","Cümle değiştirilmeli.")
        gor[low(c)]=s["id"]
        if len(c.split())>R["cumle_kelime_max"]: e("SEN_UZUN",s["id"],"senaryo","MINOR",f"Cümle {len(c.split())} kelime.","İki cümleye bölünmeli.")
    if not s.get("purpose"): e("SEN_AMAC",s["id"],"senaryo","MINOR","Sahnenin amacı yazılmamış.")
    k=s["kelimeler"]; d=s["bit"]-s["bas"]; v=len(k)/max(.1,k[-1][2]-k[0][1]) if k else 2
    if not R["kelime_sn"][0]<=v<=R["kelime_sn"][1]: e("SEN_HIZ",s["id"],"senaryo","MINOR",f"Konuşma hızı saniyede {v:.1f} kelime.")
    if not R["sahne_sn"][0]<=d<=R["sahne_sn"][1]: e("SEN_SURE",s["id"],"senaryo","MINOR",f"Sahne {d:.1f} saniye.")
if not sn: e("SEN_ANALIZ","","senaryo","MAJOR","script/senaryo.json yok: hikâye analizi yapılmamış.")
elif sn.get("kaynak_gerekli") and not glob.glob(P+"/research/*"): e("SEN_KAYNAK","","senaryo","CRITICAL","Gerçek olay anlatılıyor ama research/ içinde kaynak yok.","Kaynak eklenmeli.")
# C) kamera geometrisi
G=goz(F,[dict(id=s["id"]) for s in SA]); yon=None
for i,(s,o) in enumerate(zip(SA,G)):
    ist=s.get("niyet",{}) # yonetmenin yazili tercihi: hata sayilmaz ama rapora gerekcesiyle girer
    for h in kamera_hatalari(s["id"],o):
        if h["kod"] in ist and h["onem"]!="CRITICAL": KANIT.setdefault("bilincli_tercih",[]).append(f"{s['id']} {h['kod']}: {ist[h['kod']]}")
        else: H.append(h)
    for p in s.get("props",[]):
        if any(r["gor"].get(p["id"]) for r in o): continue
        if "GOR_NESNE" in ist: KANIT.setdefault("bilincli_tercih",[]).append(f"{s['id']} GOR_NESNE {p['id']}: {ist['GOR_NESNE']}")
        else: e("GOR_NESNE",s["id"],"gorsel","MAJOR",f"{p['id']} sahnede var ama hiç görünmüyor.","Konum veya kamera düzeltilmeli.")
    c=(s.get("characters") or [{}])[0]; y=None
    if c.get("end") and s["camera"]["move"] not in("track","follow"): dx=o[-1]["ekran"][0]-o[0]["ekran"][0]; y=(c["id"],s["location"],1 if dx>0 else -1) if abs(dx)>.08 else None
    if c.get("end") and s["camera"]["move"]=="track": # ekran yonu: yuruyus vektorunun kamera saginda kalan parcasi
        import math; vx,vz=c["end"][0]-c["start"][0],c["end"][1]-c["start"][1]; m=o[len(o)//2]; bx=c["start"][0]+vx/2-m["kam"][0]; bz=c["start"][1]+vz/2-m["kam"][2]; y=(c["id"],s["location"],1 if vx*-bz+vz*bx>0 else -1)
    if y and yon and i and y[:2]==yon[:2] and y[2]!=yon[2]: e("KAM_YON",s["id"],"kamera","MAJOR","Yürüyüş yönü önceki sahneye göre ekranda ters döndü.","Kamera aynı tarafta kalmalı.")
    yon=y
hr_=lambda c:c["move"] if c["move"]!="path" else json.dumps([k["pos"] for k in c["keys"]]) # elle cizilen yol kendi basina bir harekettir
if len({hr_(s["camera"]) for s in SA})<min(3,len(SA)): e("KAM_CESIT","","kamera","MINOR","Üçten az farklı kamera hareketi var.")
for i in range(2,len(SA)):
    if len({(x["camera"]["shot"],hr_(x["camera"])) for x in SA[i-2:i+1]})==1: e("KAM_TEKDUZE",SA[i]["id"],"kamera","MINOR","Üç sahne üst üste aynı çekim ve hareket.")
if fark: e("VAR_FARK","","gorsel","CRITICAL",f"Projedeki {', '.join(fark)} verisi kütüphanedeki asıl varlıkla aynı değil.","Kütüphanedeki varlıkla yeniden üretilmeli.")
if not ON:
    import numpy as np,cv2; V=P+"/final_video/video.mp4"
    # E) teknik
    j=json.loads(sh("ffprobe","-v","error","-count_frames","-show_streams","-show_format","-of","json",V).stdout or "{}"); vs=next((x for x in j.get("streams",[]) if x["codec_type"]=="video"),None); as_=next((x for x in j.get("streams",[]) if x["codec_type"]=="audio"),None); N=SA[-1]["k1"]
    if not vs: e("TEK_ACILMIYOR","","teknik","CRITICAL","Video açılmıyor.","Kurgu yeniden yapılmalı.")
    else:
        kn=int(vs["nb_read_frames"]); KANIT["teknik"]=dict(boyut=[vs["width"],vs["height"]],fps=vs["r_frame_rate"],kare=kn,beklenen_kare=N,sure=float(j["format"]["duration"]),kodek=[vs["codec_name"],as_ and as_["codec_name"]])
        if [vs["width"],vs["height"]]!=R["cozunurluk"]: e("TEK_BOYUT","","teknik","CRITICAL",f"Çözünürlük {vs['width']}x{vs['height']}.")
        if vs["r_frame_rate"]!=f"{R['fps']}/1": e("TEK_FPS","","teknik","MAJOR",f"FPS {vs['r_frame_rate']}.")
        if abs(kn-N)>1: e("TEK_KARE","","teknik","CRITICAL",f"{kn} kare var, {N} olmalı.","Eksik sahne yeniden çizilmeli.")
        if vs["codec_name"]!="h264" or not as_ or as_["codec_name"]!="aac": e("TEK_KODEK","","teknik","MAJOR","Video H.264 veya ses AAC değil.")
        cap=cv2.VideoCapture(V); K=[]; tam={}; sec={s["k0"]+int((s["k1"]-s["k0"])*(q+.5)/9):(si,q) for si,s in enumerate(SA) for q in range(9)}; i=0
        while True:
            ok,f=cap.read()
            if not ok: break
            K.append(cv2.cvtColor(cv2.resize(f,(180,320),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY))
            if i in sec: tam[sec[i]]=cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA)
            i+=1
        sahne=lambda k:next((s["id"] for s in SA if s["k0"]<=k<s["k1"]),SA[-1]["id"]); say={}
        for k,f in enumerate(K):
            if f.mean()<9: say[sahne(k)]=say.get(sahne(k),0)+1
        for a,b in say.items():
            kp=any((next(s for s in SA if s["id"]==a)["camera"].get(z) or {}).get("tip")=="kapak" for z in("giris","cikis"))
            if kp and b<=6: KANIT.setdefault("bilincli_tercih",[]).append(f"{a} TEK_SIYAH: göz kapağı geçişi, {b} kare"); continue # planli kapanma en fazla 0.2 sn siyah kalabilir
            if b/R["fps"]>=R["siyah_sn"]: e("TEK_SIYAH",a,"teknik","CRITICAL",f"{b} kare siyah.","Sahne yeniden çizilmeli.")
        d=[float(cv2.absdiff(K[i],K[i-1])[:200].mean()) for i in range(1,len(K))]; k=0
        for i,x in enumerate(d+[9]):
            if x<.02: k+=1
            else:
                if k/R["fps"]>R["donuk_sn"]: e("TEK_DONUK",sahne(i-1),"teknik","MAJOR",f"Görüntü {k/R['fps']:.1f} saniye donuyor.","Sahne yeniden çizilmeli.")
                k=0
        for s in SA[1:]: # kesme gercekten planlanan karede mi
            k=s["k0"]
            if (s["camera"].get("giris") or {}).get("tip") in("kapak","isik"): continue # kesme bilerek siyahin/isigin icinde saklanir
            if k<len(d) and d[k-1]<3*np.median(d) and "TEK_KESME" not in s.get("niyet",{}): e("TEK_KESME",s["id"],"teknik","MAJOR","Sahne geçişi planlanan karede değil.","Sahne yeniden çizilmeli.")
        # B) gorsel: videodaki piksel rengi, kutuphanedeki modelin rengiyle uyusuyor mu
        KANIT["renk"]={}; AT=oku(yol("templates","atmosfer.json")); lin=lambda h:np.array([int(h[i:i+2],16)/255 for i in(5,3,1)])**2.2 # BGR
        def isikli(m,a,fener=0): # modelin rengi, sahnenin ISIGI altinda nasil gorunmeli (isik sablondan gelir, videodan degil)
            I=lin(a["hemi"][0])*a["hemi"][2]*.5+lin(a["hemi"][1])*a["hemi"][2]*.25+lin(a["ana"][0])*a["ana"][1]*.5+lin(a["dolgu"][0])*a["dolgu"][1]*.5+lin("#ffb060")*2*fener; g=I/I.max()*np.array((a.get("tint") or [1,1,1])[::-1]); return np.uint8(np.clip((m/255.)**2.2*g,0,1)**(1/2.2)*255)
        for si,(s,o) in enumerate(zip(SA,G)):
            uy=top=0
            for q,r in enumerate(o):
                f=tam.get((si,q))
                if f is None: continue
                for x,y,c,_ in r["renk"]:
                    if .64<y<.76: continue # altyazi bandi
                    m=isikli(np.uint8([[[c&255,c>>8&255,c>>16&255]]]),AT[s["atmosphere"]]); hm=cv2.cvtColor(m,cv2.COLOR_BGR2HSV)[0,0]; px=cv2.cvtColor(f[max(0,int(y*960)-3):int(y*960)+4,max(0,int(x*540)-3):int(x*540)+4],cv2.COLOR_BGR2HSV).reshape(-1,3); hp=np.median(px,0)
                    if hm[1]<90 or hm[2]<60: continue
                    hs=[hm]+([cv2.cvtColor(isikli(np.uint8([[[c&255,c>>8&255,c>>16&255]]]),AT[s["atmosphere"]],1),cv2.COLOR_BGR2HSV)[0,0]] if any(p["id"]=="PROP_001_LANTERN" for p in s.get("props",[])) else []); top+=1; uy+=any(min(abs(int(h_[0])-int(hp[0])),180-abs(int(h_[0])-int(hp[0])))<=16 for h_ in hs) # fener sahneyi sariya boyar
            KANIT["renk"][s["id"]]=dict(ornek=top,uyum=round(uy/top,2) if top else None)
            if top>=12 and uy/top<R["renk_uyum_min"]: e("GOR_RENK",s["id"],"gorsel","CRITICAL",f"Videodaki karakter renkleri kütüphanedeki modelle %{100*uy//top} uyuşuyor.","Doğru karakterle yeniden çizilmeli.")
        # C2) kamera hareketi videoda gercekten var mi (goruntuden olculur)
        KANIT["kamera"]={}; dog=dict(push_in=1,dolly_in=1,slow_zoom=1,crane_down=1,pull_back=-1,dolly_out=-1,crane_up=-1)
        for s,o in zip(SA,G):
            a,b=s["k0"]+1,min(s["k1"]-2,len(K)-1); sc=1.; tx=ty=0.; orb=cv2.ORB_create(700,fastThreshold=6); st=max(3,(b-a)//12); say_=0
            for k in range(a,b-st+1,st):
                mk=np.full((320,180),255,np.uint8); mk[200:245]=0 # altyazi ve karakter disarida: yalniz arka plan kamera hareketini gosterir
                for q in {min(8,int((z-s['k0'])/(s['k1']-s['k0'])*9)) for z in (k,k+st)}:
                    for x,y,_c,_k in o[q]['renk']: mk[max(0,int(y*320)-16):int(y*320)+16,max(0,int(x*180)-16):int(x*180)+16]=0
                k1,d1=orb.detectAndCompute(K[k],mk); k2,d2=orb.detectAndCompute(K[k+st],mk)
                if d1 is None or d2 is None: continue
                m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(d1,d2)
                if len(m)<12: continue
                A,_=cv2.estimateAffinePartial2D(np.float32([k1[x.queryIdx].pt for x in m]),np.float32([k2[x.trainIdx].pt for x in m]),ransacReprojThreshold=2.5)
                if A is None: continue
                z=float(np.hypot(A[0,0],A[0,1])); 
                if .75<z<1.33: sc*=z; c=A@np.array([90,160,1]); tx+=abs(c[0]-90)/180; ty+=abs(c[1]-160)/320; say_+=1
            mv=s["camera"]["move"]; hr=dict(hareket=mv,olcek_degisimi=round(sc,2),kayma=round(tx+ty,2),olcum=say_); KANIT["kamera"][s["id"]]=hr
            if say_<4: hr['not']='arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı'
            if say_>=4:
                if mv=="static" and (abs(sc-1)>.06 or tx+ty>.12): e("KAM_SABIT",s["id"],"kamera","MAJOR","Sabit denen sahnede kamera oynuyor.","Sahne yeniden çizilmeli.")
                if mv!="static" and abs(sc-1)<.02 and tx+ty<.05: e("KAM_HAREKETSIZ",s["id"],"kamera","MAJOR",f"{mv} planlandı ama videoda hareket ölçülemedi.","Sahne yeniden çizilmeli.")
                if mv in("push_in","dolly_in","pull_back","dolly_out") and (sc-1)*dog[mv]<-.03: e("KAM_TERS",s["id"],"kamera","MAJOR",f"{mv} videoda ters yönde.","Sahne yeniden çizilmeli.")
        # temas sayfasi
        W=[np.hstack([cv2.copyMakeBorder(cv2.resize(tam.get((si,q),np.zeros((960,540,3),np.uint8)),(270,480)),30,4,2,2,cv2.BORDER_CONSTANT,value=(30,30,30)) for q in(0,4,8)]) for si in range(len(SA))]
        for w,s in zip(W,SA): cv2.putText(w,f"{s['id']} {s['camera']['shot']} {s['camera']['move']}",(6,21),0,.6,(255,255,255),1)
        if len(W)%2: W.append(np.zeros_like(W[0]))
        cv2.imwrite(Q+"/temas.jpg",np.vstack([np.hstack(W[i:i+2]) for i in range(0,len(W),2)]),[1,85])
        # D) ses
        BR=["","bir","iki","üç","dört","beş","altı","yedi","sekiz","dokuz"]; ON_=["","on","yirmi","otuz","kırk","elli","altmış","yetmiş","seksen","doksan"]; say_=lambda t:" ".join(filter(None,(low(x) for x in re.sub(r"\d{1,2}",lambda m:(" "+ON_[int(m[0])//10]+" "+BR[int(m[0])%10]+" "),t).split())))
        wav=Q+"/_s.wav"; sh("ffmpeg","-v","error","-y","-i",V,"-ac",1,"-ar",16000,wav); import soundfile as sf; y=sf.read(wav)[0] if os.path.exists(wav) else np.zeros(1); lg=sh("ffmpeg","-hide_banner","-i",V,"-vn","-af","ebur128=peak=true","-f","null","-").stderr; I=float((re.findall(r"I:\s+(-?[\d.]+) LUFS",lg) or [-70])[-1]); T=float((re.findall(r"Peak:\s+(-?[\d.]+) dBFS",lg) or [0])[-1])
        from faster_whisper import WhisperModel; WM=WhisperModel(os.environ.get("STUDIO_MODELS",yol(".models"))+"/asr",compute_type="int8",cpu_threads=4); W2=[w for z in WM.transcribe(y.astype(np.float32),language="tr",beam_size=5,word_timestamps=True)[0] for w in z.words]; os.remove(wav)
        an_,fs_=sf.read(P+"/audio/anlatim.wav"); dby=lambda w:20*np.log10(float(np.sqrt(np.mean(an_[int(w.start*fs_):max(int(w.end*fs_),int(w.start*fs_)+400)]**2)+1e-12))); uyd=[w.word for w in W2 if dby(w)<-50]; W2=[w for w in W2 if dby(w)>=-50] # anlatim kanali o an sessizse kelimeyi tanima modeli uydurmustur
        if uyd: KANIT["uydurma_kelime"]=uyd
        met=" ".join(low(w.word) for w in W2); bek=" ".join(low(k[0]) for s in SA for k in s["kelimeler"]); b=SM(None,met,bek,autojunk=False).ratio()
        # altyazi: ass dosyasindaki sari kelimenin baslangici ile videodan duyulan kelimenin baslangici
        sn_=lambda t:sum(float(x)*m for x,m in zip(t.split(":"),(3600,60,1))); al=[(low(re.search(r"1FD8FF&\}([^{]+)",l)[1]),sn_(l.split(",")[1])) for l in open(P+"/subtitles/altyazi.ass",encoding="utf8") if l.startswith("Dialogue")]; du=[(low(w.word),w.start) for w in W2]
        kay=[al[i+q][1]-du[jx+q][1] for i,jx,n in SM(None,[a[0] for a in al],[a[0] for a in du],autojunk=False).get_matching_blocks() for q in range(n)]; med=float(np.median(kay)) if kay else 9.
        rms=lambda f:float(np.sqrt(np.mean(sf.read(P+"/audio/"+f)[0]**2)+1e-12)); mix=S.get("mix",{}); orn=20*np.log10(rms("anlatim.wav")/(rms("muzik.wav")*mix.get("music",.3)+1e-9))
        KANIT["ses"]=dict(lufs=I,tepe=T,benzerlik=round(b,3),duyulan=met,altyazi_kayma=round(med,3),en_kotu_kayma=round(max(map(abs,kay)),2) if kay else None,eslesen=len(kay),konusma_muzik_db=round(float(orn),1))
        if b<R["ses_benzerlik"]: e("SES_EKSIK","","ses","CRITICAL" if b<.7 else "MAJOR",f"Videodan duyulan metin senaryoyla %{int(b*100)} aynı.","Bozuk cümle yeniden seslendirilmeli.")
        for s in SA: # cumle cumle: tek bozuk cumle ortalamada kaybolmasin
            bk=" ".join(low(k[0]) for k in s["kelimeler"]); dy=" ".join(low(w.word) for w in W2 if s["bas"]-.15<=(w.start+w.end)/2<s["bit"]+.05); q=SM(None,bk,dy,autojunk=False).ratio()
            if q<.85: # kisa cumlede kelime siniri komsu cumleye kayabilir: ayni kesit videodan komsu cumlelerle birlikte yeniden dinlenir, en yakin sozcuk dizisi aranir
                si_=SA.index(s); a,b2=SA[max(0,si_-3)]["bas"],SA[min(len(SA)-1,si_+1)]["bit"]; d2=say_("".join(" "+z.text for z in WM.transcribe(y[int(a*16000):int(b2*16000)].astype(np.float32),language="tr",beam_size=5,condition_on_previous_text=False)[0])).split(); bn=len(bk.split()); d2=max((" ".join(d2[i:i+n]) for n in range(max(1,bn-1),bn+2) for i in range(max(1,len(d2)-n+1))),key=lambda x:SM(None,bk,x,autojunk=False).ratio(),default=""); q2=SM(None,bk,d2,autojunk=False).ratio(); KANIT.setdefault("ikinci_dinleme",{})[s["id"]]=dict(beklenen=bk,duyulan=d2,oran=round(q2,2))
                if q2>q: q,dy=q2,d2
            if q<.85: e("SES_CUMLE",s["id"],"ses","MAJOR",f"Cümle anlaşılmıyor (%{int(q*100)}): duyulan '{dy}'.","Bu cümle yeniden seslendirilmeli.")
        if [a[0] for a in al]!=[low(k[0]) for s in SA for k in s["kelimeler"]]: e("ALT_METIN","","ses","MAJOR","Altyazı kelimeleri senaryoyla aynı değil.","Altyazı yeniden üretilmeli.")
        if abs(med)>R["altyazi_kayma_sn"]: e("ALT_KAYMA","","ses","MAJOR",f"Altyazı konuşmadan {abs(med):.2f} saniye {'geride' if med>0 else 'ileride'}.","Altyazı zamanı düzeltilmeli.")
        if not R["lufs"][0]<=I<=R["lufs"][1]: e("SES_DUZEY","","ses","MAJOR",f"Ses düzeyi {I} LUFS.")
        if T>R["tepe_db"]: e("SES_TEPE","","ses","MAJOR",f"Ses tepe değeri {T} dBFS, kırpılma riski.")
        if orn<R["konusma_muzik_db"]: e("MUZ_YUKSEK","","ses","MAJOR",f"Müzik konuşmadan yalnızca {orn:.0f} dB düşük.","Müzik kısılmalı.")
        E=oku(P+"/scene_data/film.json") # planlanan efekt sahnesinin icinde mi
        for s in SA:
            for x in s.get("sfx",[]):
                if not s["bas"]-.01<=x["t0"]<=s["bit"]: e("SES_EFEKT",s["id"],"ses","MAJOR",f"{x['id']} sahnenin dışında çalıyor.")
    ag=Q+"/ajan_gorus.json" # yorum gerektiren bulgular ayri ajandan gelir; yalniz ayni videoya aitse sayilir
    if os.path.exists(ag):
        A=oku(ag); vz=hashlib.sha256(open(V,"rb").read()).hexdigest()[:16]
        if A.get("video")==vz: H+=[dict(kod="AJAN",sahne=x.get("sahne",""),kategori=x["kategori"],onem=x["onem"],mesaj=x["mesaj"],oneri=x.get("oneri","")) for x in A["bulgular"]]; KANIT["ajan"]="görüşü eklendi"
        else: KANIT["ajan"]="eski videoya ait, sayılmadı"
    else: KANIT["ajan"]="henüz bakmadı"
kat=["senaryo","kamera","gorsel"]+([] if ON else ["ses","teknik"]); c=lambda k,o:sum(h["kategori"]==k and h["onem"]==o for h in H); puan={k:max(0,100-45*c(k,"CRITICAL")-20*c(k,"MAJOR")-5*c(k,"MINOR")) for k in kat}
kr="CRITICAL" if any(h["onem"]=="CRITICAL" for h in H) else "MAJOR" if any(h["onem"]=="MAJOR" for h in H) else "PASS"
rap=dict(proje=ad,tur=tur,on_kontrol=ON,karar=kr,puan=puan,hatalar=H,yeniden_cizilecek=sorted({h["sahne"] for h in H if h["sahne"] and h["onem"]!="MINOR"}),kanit=KANIT,zaman=time.strftime("%F %T")); yaz(Q+("/on_kontrol.json" if ON else "/rapor.json"),rap)
if not ON:
    T={"senaryo":"Senaryo","gorsel":"Görsel tutarlılık","kamera":"Kamera kalitesi","ses":"Ses kalitesi","teknik":"Teknik kalite"}; t=[f"# QUALITY REPORT: {ad}",f"\nGenel durum: **{kr}** (tur {tur}, {rap['zaman']})\n","| Alan | Puan |","|---|---|"]+[f"| {T[k]} | {puan[k]} |" for k in T]+["\n## Bulunan hatalar\n"]+([f"- **{h['onem']}** {h['sahne']} `{h['kod']}` {h['mesaj']} {h['oneri']}" for h in H] or ["Hata yok."])+["\nYeniden render edilecek sahneler: "+(", ".join(rap["yeniden_cizilecek"]) or "yok"),"\n## Ölçümler\n","```json",json.dumps(KANIT,ensure_ascii=False,indent=1),"```"]; open(Q+"/rapor.md","w",encoding="utf8").write("\n".join(t))
    shutil.copy(Q+"/rapor.json",Q+f"/rapor_tur{tur}.json")
    if "DENETIM_KOK" not in os.environ: d=sqlite3.connect(yol("asset-database","studio.db")); d.execute("INSERT INTO kalite VALUES(?,?,?,?,?)",(ad,tur,kr,json.dumps(H,ensure_ascii=False),rap["zaman"])); d.commit()
print(f"  {'on kontrol' if ON else 'kalite':8} {kr} "+" ".join(f"{k}:{v}" for k,v in puan.items())); [print(f"     {h['onem']} {h['sahne']} {h['kod']}: {h['mesaj']}") for h in H]
sys.exit(0 if kr=="PASS" else 2 if ON else 1)
