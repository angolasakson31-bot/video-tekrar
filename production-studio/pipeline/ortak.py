import json,os,hashlib,re,sqlite3,glob,time
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS=30
yol=lambda *a:os.path.join(KOK,*a)
oku=lambda p:json.load(open(p,encoding="utf8"))
def yaz(p,o):
    os.makedirs(os.path.dirname(p),exist_ok=True); t=p+".tmp"; open(t,"w",encoding="utf8").write(json.dumps(o,ensure_ascii=False,indent=1)); os.replace(t,p)
def ozet(*a):
    h=hashlib.sha256()
    for x in a: h.update(open(x,"rb").read() if isinstance(x,str) and os.path.isfile(x) else json.dumps(x,sort_keys=True,ensure_ascii=False).encode())
    return h.hexdigest()[:16]
low=lambda s:re.sub(r"[^a-zçğıöşü ]","",s.replace("I","ı").replace("İ","i").lower()).strip()
MODEL=os.environ.get("STUDIO_MODELS",yol(".models"))
def proje(ad):
    d=yol("projects",ad)
    if not os.path.isdir(d): raise SystemExit(f"proje yok: {ad}")
    return d
def db():
    c=sqlite3.connect(yol("asset-database","studio.db")); c.row_factory=sqlite3.Row; c.executescript(open(yol("asset-database","schema.sql")).read()); return c
def ses_dosyasi(id): return next(iter(glob.glob(yol("assets","audio",id+"*.wav"))),None)
