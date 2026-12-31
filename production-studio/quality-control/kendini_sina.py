# Denetciyi sinar: bitmis projenin kopyasina bilerek hata koyar, denetcinin yakalayip yakalamadigina bakar.  kendini_sina.py PROJE [a|b|c]  (a: veri, b: goruntu/ses, c: yarim video; grup verilmezse ucu ayni anda)
import sys,shutil,tempfile; from olcum import *
ad=sys.argv[1]; G=sys.argv[2] if len(sys.argv)>2 else ''
if not G:
    p=[subprocess.Popen([sys.executable,__file__,ad,g]) for g in 'abc']; [x.wait() for x in p]; L=[h for g in 'abc' for h in (oku(yol('reports',f'denetci_sinavi_{g}.json')) if os.path.exists(yol('reports',f'denetci_sinavi_{g}.json')) else [])]
    n=sum(h['yakalandi'] for h in L); print(f'TOPLAM {n}/{len(L)}'); sys.exit(any(x.returncode for x in p))
A=yol("projects",ad); D=tempfile.mkdtemp(); son=[]
def kopya(n): d=f"{D}/{n}"; os.makedirs(d); [shutil.copytree(f"{A}/{x}",f"{d}/{x}") for x in("scene_data","script","assets_used","subtitles","final_video")]; os.makedirs(d+"/audio"); [shutil.copy(f"{A}/audio/{x}.wav",d+"/audio") for x in("anlatim","muzik")]; return d
def basla(d,*a): return subprocess.Popen([sys.executable,yol("quality-control","denetci.py"),ad,*a],env={**os.environ,"DENETIM_KOK":d},stdout=subprocess.DEVNULL)
def bak(d,f,bek):
    r=oku(f"{d}/quality_reports/{f}"); k={(h["kod"],h["sahne"]) for h in r["hatalar"]}
    for kod,s,ac in bek: son.append((any(a==kod and (not s or b==s) for a,b in k),kod,s,ac))
F=oku(A+"/scene_data/film.json"); ids=[s["id"] for s in F["sahneler"]]; fp=30
# 1) veri hatalari (cizimsiz)
if G=="a":
    a=kopya("a"); f=json.loads(json.dumps(F)); sab=lambda k,p,l:k.update(move="path",keys=[dict(at=q,t0=q,pos=p,look=l,fov=40,roll=0) for q in(0,1)],giris=None,cikis=None,sars=[],pesinde=False); q=f["sahneler"][0]["characters"][0]["start"]; sab(f["sahneler"][2]["camera"],[*oku(yol("quality-control","sinav_duvar.json"))[F["sahneler"][2]["location"]]],[0,6,-10]); sab(f["sahneler"][0]["camera"],[q[0],7,q[1]-9],[q[0],7,q[1]-60]); f["sahneler"][0]["camera"]["subject"]=f["sahneler"][0]["characters"][0]["id"]; f["sahneler"][4]["narration"]=f["sahneler"][1]["narration"]; c=next(k for k in f["varlik"] if k.startswith("CHAR")); f["varlik"][c]["params"]["ust"]="#00ff00"; json.dump(f,open(a+"/scene_data/film.json","w"))
# 2) video hatalari: 1. sahne siyah, 3. sahne yanlis renk, 4. sahne donuk, 5. sahne sessiz, altyazi 1,2 sn gec
if G=="b":
    b=kopya("b"); z=[(s["bas"],s["bit"]) for s in F["sahneler"]]; V=A+"/final_video/video.mp4"; k0,k1=F["sahneler"][3]["k0"],F["sahneler"][3]["k1"]
    subprocess.run(["ffmpeg","-v","error","-y","-i",V,"-filter_complex",f"[0:v]drawbox=color=black:t=fill:enable='between(t,{z[0][0]+.5},{z[0][0]+1.2})',hue=h=150:enable='between(t,{z[2][0]},{z[2][1]})',select='not(between(n,{k0+5},{k1-1}))',fps=30[v];[0:a]volume=0:enable='between(t,{z[4][0]},{z[5][1]})'[a]","-map","[v]","-map","[a]","-frames:v",F["sahneler"][-1]["k1"].__str__(),"-r","30","-preset","ultrafast","-c:a","aac",b+"/final_video/video.mp4"],check=True)
    t=open(b+"/subtitles/altyazi.ass").read(); kay=lambda m:(lambda s:f"0:{int(s//60):02d}:{s%60:05.2f}")(sum(float(x)*q for x,q in zip(m[0].split(":"),(3600,60,1)))+1.2); open(b+"/subtitles/altyazi.ass","w").write(re.sub(r"\d:\d\d:\d\d\.\d\d",kay,t))
# 3) yarim video
if G=="c":
    c_=kopya("c"); subprocess.run(["ffmpeg","-v","error","-y","-i",A+"/final_video/video.mp4","-t",str(F["sahneler"][-2]["bit"]),"-c","copy",c_+"/final_video/video.mp4"],check=True)
if G=="a": basla(a,"--on").wait(); bak(a,"on_kontrol.json",[("KAM_DUVAR",ids[2],"kamera duvarın içinde"),("KAM_KADRAJ",ids[0],"karakter kadrajdan çıkıyor"),("VAR_FARK","","karakter kütüphanedekinden farklı"),("SEN_TEKRAR",ids[4],"tekrarlanan cümle")])
if G=="b": basla(b).wait(); bak(b,"rapor.json",[("TEK_SIYAH",ids[0],"siyah ekran"),("GOR_RENK",ids[2],"videoda yanlış renkli karakter"),("TEK_DONUK",ids[3],"donan görüntü"),("SES_CUMLE",ids[4],"kesilen anlatım"),("ALT_KAYMA","","1,2 sn kayan altyazı")])
if G=="c": basla(c_).wait(); bak(c_,"rapor.json",[("TEK_KARE","","eksik sahne")])
shutil.rmtree(D); [print("  YAKALADI " if o else "  KACIRDI  ",k,s,"-",ac) for o,k,s,ac in son]; n=sum(x[0] for x in son); print(f"grup {G}: {n}/{len(son)} hata yakalandi"); yaz(yol("reports",f"denetci_sinavi_{G}.json"),[dict(yakalandi=o,kod=k,sahne=s,hata=ac) for o,k,s,ac in son]); sys.exit(n<len(son))
