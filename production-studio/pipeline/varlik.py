# Gorsel hafiza. asset.json dosyalari asil kaynaktir, SQLite onlarin aranabilir dizinidir.
#   varlik.py esitle | ara KELIME | surum ID 'alan=deger' ... | goster ID
import sys,shutil
from ortak import *
def hepsi(): return sorted(glob.glob(yol("assets","*","*","v*","asset.json")))
def esitle(sessiz=False):
    c=db(); n=0
    for p in hepsi():
        a=oku(p); s=ozet(p); e=c.execute("SELECT sha FROM varlik WHERE id=? AND surum=?",(a["id"],a["surum"])).fetchone()
        if e and e["sha"]!=s: raise SystemExit(f"HATA: {a['id']} v{a['surum']} sonradan degistirilmis. Kayitli surum degismez; yeni surum ac: varlik.py surum {a['id']} ...")
        if not e: c.execute("INSERT INTO varlik VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",(a["id"],a["surum"],a["kategori"],a["ad"],a["aciklama"],os.path.relpath(p,KOK),a["yontem"],json.dumps(a.get("uretim_tarifi") or a.get("tarif") or {},ensure_ascii=False),a.get("seed"),os.path.relpath(os.path.join(os.path.dirname(p),"gorunum"),KOK),s,time.strftime("%F"))); n+=1
    c.commit()
    if not sessiz: print(f"{n} yeni kayit, toplam {c.execute('SELECT COUNT(*) FROM varlik').fetchone()[0]}")
def coz(ref): # "CHAR_001" -> son surum, "CHAR_001@1" -> sabit surum
    id,_,s=ref.partition("@"); d=[p for p in hepsi() if oku(p)["id"]==id]
    if not d: return None
    return next((p for p in d if oku(p)["surum"]==int(s)),None) if s else max(d,key=lambda p:oku(p)["surum"])
def surum(id,degis):
    p=coz(id) or sys.exit("varlik yok: "+id); a=oku(p); esk=os.path.dirname(p); a["surum"]+=1
    for x in degis: k,v=x.split("=",1); a["params"][k]=json.loads(v) if v[:1] in '[{"0123456789-' else v
    a["uretim_tarifi"]["params"]=a["params"]; y=os.path.join(os.path.dirname(esk),f"v{a['surum']:03d}","asset.json"); yaz(y,a); esitle(); print("yeni surum:",os.path.relpath(y,KOK))
if __name__=="__main__":
    k,*r=sys.argv[1:] or ["esitle"]
    if k=="esitle": esitle()
    elif k=="ara":
        for x in db().execute("SELECT id,MAX(surum) s,ad,aciklama FROM varlik WHERE id||ad||aciklama||kategori LIKE ? GROUP BY id",(f"%{r[0] if r else ''}%",)): print(x["id"],f"v{x['s']}",x["ad"],"|",x["aciklama"])
    elif k=="surum": surum(r[0],r[1:])
    elif k=="goster": print(open(coz(r[0])).read()); print("kullanan projeler:",[x[0] for x in db().execute("SELECT DISTINCT proje FROM kullanim WHERE varlik=?",(r[0],))])
