# Karakter kimlik sayfalari: on, yan, arka gorunus ve yuz ifadeleri.  vitrin.py [CHAR_001 ...]
import sys,subprocess,tempfile
from ortak import *; import varlik as V
ids=sys.argv[1:] or sorted({oku(p)["id"] for p in V.hepsi() if oku(p)["kategori"]=="characters"}); S=[]; anlar=[]; t=0; atm=oku(yol("templates","atmosfer.json")); atm["gunduz"]["gokUst"]=atm["gunduz"]["gokAlt"]="#aebbd6"; G=[]
for i in ids:
    d=os.path.join(os.path.dirname(V.coz(i)),"gorunum"); os.makedirs(d,exist_ok=True); g=[]
    for ad,az,yuz,shot in [("on",0,"normal","WS"),("yan",90,"normal","WS"),("arka",180,"normal","WS")]+[("yuz_"+f,0,f,"CU") for f in("mutlu","kizgin","korku","uzgun","hayran")]:
        S.append(dict(id=f"{i}_{ad}",bas=t,bit=t+1,k0=0,k1=1,location="ENV_000_STUDIO",atmosphere="gunduz",light=[.4,.8,.7],characters=[dict(id=i,start=[0,0],face=0,faces=[dict(face=yuz,t0=0)])],camera=dict(shot=shot,move="static",azimuth=az,dof=0,**(dict(height=8.6,headroom=.02) if shot=="WS" else {})))); f=os.path.join(d,ad+".jpg"); anlar.append([t+.5,f]); g.append(f); t+=1
    G.append((d,g))
v={x:oku(V.coz(x)) for x in [*ids,"ENV_000_STUDIO"]}
with tempfile.TemporaryDirectory() as x:
    yaz(x+"/f.json",dict(fps=30,sahneler=S,varlik=v,anim={},atmosfer=atm,zarf=[],anlar=anlar)); subprocess.run(["node",yol("engine","render.cjs"),"anlar",x+"/f.json","-","360"],check=True)
for d,g in G: subprocess.run(["ffmpeg","-v","error","-y",*sum([["-i",f] for f in g],[]),"-filter_complex",f"hstack=inputs={len(g)}",d+"/kimlik.jpg"],check=True); [os.remove(f) for f in g]
print(len(ids),"karakter sayfasi")
