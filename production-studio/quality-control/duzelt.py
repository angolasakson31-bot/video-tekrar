# Rapordaki hatalara karsilik gelen en kucuk duzeltmeyi uygular. Kamera adaylarini cizmeden, geometriyle dener.
import sys,sqlite3,time,shutil; from olcum import *
ad=sys.argv[1]; ON="--on" in sys.argv; P=yol("projects",ad); r=oku(P+"/quality_reports/"+("on_kontrol.json" if ON else "rapor.json")); sj=P+"/scene_data/scenes.json"; S=oku(sj); D=sqlite3.connect(yol("asset-database","studio.db")); yap=[]; dgs=False
def sil(*a): D.executemany("DELETE FROM asama WHERE proje=? AND asama=?",[(ad,x) for x in a]); D.commit()
def cizimi_sil(sah):
    for s in sah: [os.remove(f) for f in glob.glob(f"{P}/renders/{s}.*")]
    sil("cizim","kurgu")
ciddi=[h for h in r["hatalar"] if h["onem"]!="MINOR"]; kodlar={h["kod"] for h in ciddi}; tur_say=oku(P+"/quality_reports/duzeltme.json").get("tur",0) if os.path.exists(P+"/quality_reports/duzeltme.json") and ON else 0
if ON and tur_say>=3: yaz(P+"/quality_reports/duzeltme.json",dict(uygulandi=[],not_="3 tur doldu",tur=0)); sys.exit()
kam={h["sahne"] for h in ciddi if h["kod"] in("KAM_DUVAR","KAM_ENGEL","KAM_KADRAJ","KAM_ONNESNE")}
if kam:
    F,_=bagimsiz_film(P)
    for s in S["scenes"]:
        if s["id"] not in kam: continue
        c=s["camera"]; ada=[]
        if c["move"]=="path": yap.append(f"{s['id']}: elle çizilmiş kamera yolu, yönetmen düzeltmeli"); continue
        f=next(x for x in F["sahneler"] if x["id"]==s["id"]); yuruyor=any(x.get("end") for x in s.get("characters",[]))
        for m in [c["move"]]+(["track"] if yuruyor and c["move"]!="track" else []):
            for g in(1,.6,.35):
                for a in(0,18,-18,35,-35,55,-55):
                    for ek in({},{"elevation":12},{"fov":50},{"fov":64}): ada.append((abs(a)/18+(1-g)*3+(m!=c["move"])*3+(1.5+ek.get("fov",0)/90 if ek else 0),{**c,"move":m,"guc":round(g*c.get("guc",1),2),"azimuth":(c.get("azimuth") or dict(side=90,threequarter=38).get(c.get("angle"),180 if m=="follow" else 0))+a,**ek}))
        ada.sort(key=lambda x:x[0]); ada=ada[:60]; O=goz(F,[dict(id=s["id"],camera=x) for _,x in ada]); say=lambda h:sum(dict(CRITICAL=100,MAJOR=10,MINOR=1)[x["onem"]] for x in h)
        P0=[(say(kamera_hatalari(s["id"],o)),i) for i,o in enumerate(O)]; en=min(P0)
        if en[0]<10: s["camera"]=ada[en[1]][1]; dgs=True; yap.append(f"{s['id']}: kamera {json.dumps({k:v for k,v in s['camera'].items() if c.get(k)!=v})} olarak değişti ({len(ada)} aday denendi)")
if "MUZ_YUKSEK" in kodlar: S.setdefault("mix",{}); S["mix"]["music"]=round(S["mix"].get("music",.3)*.65,3); dgs=True; yap.append(f"Müzik {S['mix']['music']} düzeyine indirildi")
if dgs: shutil.copy(sj,yol("backups",f"{ad}_scenes_{time.strftime('%Y%m%d_%H%M%S')}.json")); yaz(sj,S)
if kodlar&{"ALT_KAYMA","ALT_METIN","VAR_FARK"}: sil("zaman","kurgu"); yap.append("Zamanlama ve altyazı yeniden üretilecek")
if kodlar&{"SES_EKSIK","SES_CUMLE"}:
    pf=P+"/audio/kayit/puan.json"; pu=oku(pf); sec=oku(P+"/audio/secim.json"); bz={h["sahne"] for h in ciddi if h["kod"]=="SES_CUMLE"}; ml=[m for s in S["scenes"] if s["id"] in bz for m in (s["narration"] if isinstance(s["narration"],list) else [s["narration"]]) if m in sec]; b=", ".join({sec[m] for m in ml} or {min(sec.values(),key=lambda x:pu[x]["puan"])})
    for x in b.split(", "): pu[x]["puan"]=0
    yaz(pf,pu); sil("ses","zaman","kurgu"); yap.append(f"En zayıf ses kaydı ({b}) elendi, sıradaki kayıt seçilecek")
yen={h["sahne"] for h in ciddi if h["kod"] in("TEK_SIYAH","TEK_DONUK","TEK_KESME","GOR_RENK","KAM_SABIT","KAM_HAREKETSIZ","KAM_TERS") and h["sahne"]}
if yen: cizimi_sil(yen); yap.append("Yeniden çizilecek: "+", ".join(sorted(yen)))
if kodlar&{"TEK_KARE","TEK_ACILMIYOR","SES_DUZEY","SES_TEPE","TEK_KODEK","TEK_FPS"} and not yen: sil("kurgu"); yap.append("Kurgu yeniden yapılacak")
yaz(P+"/quality_reports/duzeltme.json",dict(uygulandi=yap,giderilemeyen=[] if yap else [f"{h['sahne']} {h['kod']}" for h in ciddi],tur=tur_say+1)); print("  duzeltme "+("; ".join(yap) or "uygulanacak otomatik duzeltme yok"))
