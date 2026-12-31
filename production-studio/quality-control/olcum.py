# Denetcinin ortak araclari. Uretim hattindan (pipeline/) bilerek hicbir sey almaz.
import json,os,subprocess,tempfile,glob,re,hashlib
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); oku=lambda p:json.load(open(p,encoding="utf8")); yol=lambda *a:os.path.join(KOK,*a)
low=lambda s:re.sub(r"[^a-zçğıöşü ]","",s.replace("I","ı").replace("İ","i").lower()).strip()
def yaz(p,o): os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"w",encoding="utf8").write(json.dumps(o,ensure_ascii=False,indent=1))
def _yer(id,s):
    for p in glob.glob(yol("assets","*","*",f"v{s:03d}","asset.json")):
        if oku(p)["id"]==id: return p
    raise FileNotFoundError(f"{id} v{s}")
def bagimsiz_film(P): # sahne verisi + kutuphanedeki ASIL varliklar (film.json icindeki kopyaya guvenilmez)
    F=oku(P+"/scene_data/film.json"); L=dict(x.split("@") for x in oku(P+"/assets_used/liste.json")); fark=[]
    for g in("varlik","anim"):
        for k in list(F[g]):
            a=oku(_yer(k,int(L.get(k,1))))
            if a["params" if g=="varlik" else "keys"]!=F[g][k].get("params" if g=="varlik" else "keys"): fark.append(k)
            F[g][k]=a
    return F,fark
def goz(F,sorgu): # buyuk sorgu 3 surece bolunur
    n=min(3,len(sorgu)//4)
    if n<2: return _goz(F,sorgu)
    from concurrent.futures import ThreadPoolExecutor as X; k=-(-len(sorgu)//n); return sum(X(n).map(lambda i:_goz(F,sorgu[i*k:(i+1)*k]),range(n)),[])
def _goz(F,sorgu):
    with tempfile.TemporaryDirectory() as d:
        json.dump(F,open(d+"/f.json","w")); json.dump(sorgu,open(d+"/q.json","w")); r=subprocess.run(["node",yol("quality-control","goz.cjs"),d+"/f.json",d+"/q.json"],capture_output=True,text=True)
        if r.returncode: raise RuntimeError(r.stderr[-400:])
        return json.loads(r.stdout)
R=oku(yol("quality-control","kurallar.json"))
def kamera_hatalari(id,o): # goz olcumu -> hata listesi
    h=[]; e=lambda kod,onem,m,on:h.append(dict(kod=kod,sahne=id,kategori="kamera",onem=onem,mesaj=m,oneri=on)); n=len(o)
    ic=[r for r in o if r["icinde"] or r["zeminAlti"]]
    if ic: e("KAM_DUVAR","CRITICAL",f"Kamera sahnenin %{100*len(ic)//n} kadarında bir cismin içinde ({ic[0]['icinde'] or 'zemin'}).","Kamera açısı veya mesafesi değiştirilmeli.")
    a=[r for r in o if r.get("acik",1)<R["acik_min"]]
    if a and not ic: e("KAM_ENGEL","CRITICAL" if len(a)>n/2 else "MAJOR",f"Öznenin başı sahnenin %{100*len(a)//n} kadarında {a[0].get('engel')} arkasında kalıyor.","Kamera engelin çevresinden dolaştırılmalı.")
    g=[r for r in o if r.get("govdeKapali",0)>=.6]
    if g and not ic and not a: e("KAM_ENGEL","MAJOR",f"Öznenin gövdesinin önünden {g[0]["govdeEngel"]} geçiyor (sahnenin %{int(100*g[0]["u"])} anında).","Kamera veya yürüyüş yolu değiştirilmeli.")
    k=[r for r in o if r.get("kadraj",1)<R["kadraj_min"]]
    if k: e("KAM_KADRAJ","MAJOR",f"Öznenin başı sahnenin %{100*len(k)//n} kadarında kadraj dışında.","track hareketi, daha geniş ölçek veya daha kısa hareket kullanılmalı.")
    f=[r for r in o if r["on"]>R["on_nesne_max"]]
    if f and not ic: e("KAM_ONNESNE","MAJOR",f"Ön plandaki bir nesne kadrajın %{int(100*max(r['on'] for r in f))} kadarını kapatıyor.","Kamera açısı değiştirilmeli.")
    alt=[r for r in o if (r.get("kafaBoy") or 0)>.08 and .66<r["ekran"][1]<.74 and r["kadraj"]>=.8]
    if len(alt)>n/2: e("KAM_ALTYAZI","MINOR","Yüz altyazı bandının arkasında kalıyor.","headroom düşürülmeli.")
    return h
