# Ucuncu varlik paketi: PROJECT_003 Uzun Dev. Kayitli dosyayi degistirmez, yalniz olmayani ekler.
import re
kod=open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"paket2.py"),encoding="utf8").read(); exec(kod[:kod.index('an("ANIM_019')]) # ortak yardimcilar: ekle, an, K, ses araclari
from ses_kutup import piy,yay,gum
an("ANIM_034_WAVE_BIG","İki kolla el sallama",[K(0,sagK=[-2.9,0,-.55],solK=[-.2,0,.2],govde=[0,0,-.05],bas=[-.15,0,.05]),K(.25,sagK=[-2.9,0,.15],govde=[0,0,.05],y=.18),K(.5,sagK=[-2.9,0,-.55],govde=[0,0,-.05]),K(.75,sagK=[-2.9,0,.15],govde=[0,0,.05],y=.18),K(1,sagK=[-2.9,0,-.55],govde=[0,0,-.05],bas=[-.15,0,.05])],dur=.8,loop=True)
an("ANIM_035_REACH","Elini öne uzatma",[K(0),K(.6,sagK=[-1.35,0,.12],govde=[.12,0,0],bas=[.05,0,0]),K(1,sagK=[-1.5,0,.1],govde=[.16,0,0],bas=[.02,0,0])],dur=1.1)
an("ANIM_036_HIDE","Çömelip saklanma",[K(0),K(.3,solK=[-2.7,0,-.35],sagK=[-2.7,0,.35],govde=[.5,0,0],bas=[.35,0,0],y=-.55,solB=[-1,0,0],sagB=[-1,0,0]),K(1,solK=[-2.8,0,-.35],sagK=[-2.8,0,.35],govde=[.55,0,0],bas=[.4,0,0],y=-.6,solB=[-1.05,0,0],sagB=[-1.05,0,0])],dur=.5)
an("ANIM_037_CLING","Tutunma",[K(0,solK=[-1.1,0,.75],sagK=[-1.1,0,-.75],govde=[.1,0,.08],bas=[-.2,.2,0]),K(.5,solK=[-1.2,0,.85],sagK=[-1.2,0,-.85],govde=[.14,0,-.08],bas=[-.2,-.2,0]),K(1,solK=[-1.1,0,.75],sagK=[-1.1,0,-.75],govde=[.1,0,.08],bas=[-.2,.2,0])],dur=.9,loop=True)
an("ANIM_038_HOLD_FRONT","Önünde bir şey tutma",[K(0,solK=[-1.15,0,-.5],sagK=[-1.15,0,.5],bas=[.12,0,0]),K(1,solK=[-1.2,0,-.5],sagK=[-1.2,0,.5],bas=[.05,0,0])],dur=2)
an("ANIM_039_CLOSE_CURTAIN","Perde çekme",[K(0,solK=[-1.6,0,1],sagK=[-1.6,0,-1]),K(.6,solK=[-1.7,0,-.25],sagK=[-1.7,0,.25],govde=[.06,0,0]),K(1,solK=[-1.7,0,-.3],sagK=[-1.7,0,.3],govde=[.04,0,0])],dur=.9)
an("ANIM_040_SCARY_GRAB","Pençe gibi anlatma",[K(0,solK=[-1.8,0,.7],sagK=[-1.8,0,-.7],govde=[-.1,0,0]),K(.3,solK=[-2.4,0,.5],sagK=[-2.4,0,-.5],govde=[-.12,0,0],bas=[-.1,0,0]),K(.55,solK=[-1.3,0,.1],sagK=[-1.3,0,-.1],govde=[.3,0,0],bas=[-.15,.15,0]),K(1,solK=[-1.5,0,.2],sagK=[-1.5,0,-.2],govde=[.22,0,0],bas=[-.1,-.1,0])],dur=1.3)
an("ANIM_041_RUB_BELLY","Karnını ovma",[K(0,sagK=[-.85,0,.75],solK=[-.2,0,.25],govde=[-.08,0,.04],bas=[.05,0,.06]),K(.5,sagK=[-1.05,0,.5],solK=[-.2,0,.25],govde=[-.08,0,-.04],bas=[.05,0,-.06]),K(1,sagK=[-.85,0,.75],solK=[-.2,0,.25],govde=[-.08,0,.04],bas=[.05,0,.06])],dur=.8,loop=True)
def model(kat,id,klas,ad,b,params={},**k): ekle(kat,id,klas,ad,yontem="prosedürel three.js modeli (engine/modeller3.js)",uretim_tarifi=dict(builder=b,params=params),builder=b,params=params,seed_notu="Model kodla kurulur, seed kullanılmaz.",**k)
ac="Ev içi. Kamera -z tarafında durur, pencere arka duvarda (x 0, y 8.3, z 6.6). Dışarıdaki dev: pos [0,-22,16], rot 180."
model("environments","ENV_003_ODA","ENV_003_ODA","Çocuk odası","oda",dict(zemin=2),aciklama=ac)
model("environments","ENV_004_ODA_SARI","ENV_004_ODA_SARI","Komşu odası","oda",dict(zemin=2,duvar=["#a8794a","#b98a58"],yorgan="#3f8f7a",hali="#7fb7c9"),aciklama=ac)
model("environments","ENV_005_ODA_BOS","ENV_005_ODA_BOS","Defne'nin odası (yatak boş)","oda",dict(zemin=2,duvar=["#8a5f88","#9b7099"],yorgan="#e08aa8",hali="#f0d9a0",bos=1,yatakX=-1.2),aciklama=ac)
for n,klas,ad,b,p in((13,"UZUN_DEV","Uzun Dev","uzunDev",{}),(14,"DEV_AVUC","Uzun Dev'in avucu","devAvuc",{}),(15,"PERDE_KIRMIZI","Kırmızı perde","perde",dict(renk="#b8433f")),(16,"PERDE_YESIL","Yeşil perde","perde",dict(renk="#4a8f6a")),(17,"PERDE_LILA","Lila perde","perde",dict(renk="#9a6ab8")),(18,"BARDAKLAR","Bardaklar","bardaklar",{}),(19,"KAYIK","Kayık","kayik",{}),(20,"DEV_DALGA","Dev dalga","devDalga",{}),(21,"FOTO","Eski fotoğraf","foto",{}),(22,"SAAT","Duvar saati","saat",{}),(23,"SU_SICRAMA","Su sıçraması","toz",dict(n=90,renk="#d6efff",hiz=15,omur=2)),(25,"SAPKA","Devin şapkası","sapka",{}),(26,"AYAK_IZI","Devin ayak izi","ayakIzi",{}),(27,"ISLAK_IZLER","Islak ayak izleri","islakIzler",{}),(28,"KAZAN","Çorba kazanı","kazan",{}),(24,"BALONCUK","Küçük su damlası","toz",dict(n=30,renk="#d6efff",hiz=6,omur=1.3))): model("props",f"PROP_{n:03d}",f"PROP_{n:03d}_{klas}",ad,b,p)
C=lambda i:oku(yol("assets","characters",i,"v001","asset.json"))["params"]
for id,ad,pr in(("CHAR_010","Defne",{"ust":"#e2453c","alt":"#3a4a78","tip":"mont","detay":"#ffd45e","detay2":"#fff1d8","sac":"#2a1812","stil":"uzun","ten":"#eebf97","boy":.7,"ayk":"#f2c230"}),("CHAR_011","Can",{"ust":"#3f6fa8","alt":"#2b3550","tip":"mont","detay":"#9cc3e6","detay2":"#dbe8f2","sac":"#4a2c1c","stil":"dagin","ten":"#e6cbb4","boy":.74,"ayk":"#5a3a28","atki":"#b8322f"}),("CHAR_012","Turuncu kazaklı çocuk",{"ust":"#ef8a3a","alt":"#3f5a4a","tip":"cizgili","detay2":"#fff0d0","sac":"#20140f","stil":"kisa","ten":"#c98a62","boy":.74}),("CHAR_013","Yeşil bereli kız",{"ust":"#58a86a","alt":"#6b4a7a","tip":"yelek","detay":"#3c7a4c","sac":"#a8622d","stil":"uzun","sapka":"bere","sapkaR":"#f0b93e","ten":"#f2c79c","boy":.72})):
    ekle("characters",id,id,ad,yontem="prosedürel three.js modeli (engine/modeller.js)",uretim_tarifi=dict(builder="karakter",params=pr),builder="karakter",params=pr)
# ---- sesler
def env(t,d,a=.02,b=.2): return np.minimum(1,np.minimum(t/a,(d-t)/b))
def adimD(): t=tt(1.9); return np.sin(2*np.pi*(38*t+3*(1-np.exp(-t*14))))*np.exp(-t*3.2)*1.3+flt(gur(1.9),190,"low")*np.exp(-t*7)*3+np.roll(flt(gur(1.9),[900,4200],"band")*np.exp(-t*9)*.18,int(.06*SR))
def nefes(d=3.2): t=tt(d); u=t/d; e=np.where(u<.42,np.sin(np.pi*u/.42)**1.5*.7,np.sin(np.pi*np.clip((u-.5)/.5,0,1))**1.2); return (flt(gur(d),[180,900],"band")+.5*flt(gur(d),[70,180],"band")*(1+.6*np.sin(2*np.pi*27*t)))*e
def kukre(d=3.4): t=tt(d); u=t/d; f=np.interp(u,[0,.18,.6,1],[70,128,112,52])*(1+.03*np.sin(2*np.pi*6.5*t)+.02*np.sin(2*np.pi*31*t)); p=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(p*j+.3*j)/j**.85 for j in range(1,16)); x=np.tanh(x*1.5)+.6*flt(gur(d),[250,1800],"band"); y=flt(x,[60,1600],"band")*np.interp(u,[0,.07,.65,1],[0,1,.85,0]); z=np.zeros(len(y)+int(.5*SR)); [z.__setitem__(slice(int(q*SR),int(q*SR)+len(y)),z[int(q*SR):int(q*SR)+len(y)]+y*g) for q,g in((0,1),(.13,.4),(.29,.25))]; return z
def bardak(d=2.2):
    y=np.zeros(int(d*SR)); g=np.random.default_rng(3); a=0.
    while a<d-.35:
        t=tt(.3); f=g.choice([2350,2790,3130,3720,4180]); x=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(22+9*k))/k for k in(1,2.76,5.4))*g.uniform(.3,1); i=int(a*SR); y[i:i+len(x)]+=x; a+=g.uniform(.035,.1)
    return y*env(tt(d),d,.2,.6)[:len(y)]
def gok_gur(d=4.5): t=tt(d); return flt(gur(d),[1200,6000],"band")*np.exp(-t*16)*.9+flt(gur(d),[35,240],"band")*4*np.exp(-t*.95)*(1+.7*np.sin(2*np.pi*2.7*t+np.sin(9*t)))
def yagmurS(d=14): t=tt(d); g=np.random.default_rng(8); x=flt(gur(d),[900,7500],"band")*.5+flt(gur(d),[200,800],"band")*.35; k=np.zeros_like(x); k[g.integers(0,len(x)-9,2600)]=g.uniform(-1,1,2600); z=int(.5*SR); y=x+flt(k,[1500,6000],"band")*5; y[:z]=y[:z]*np.linspace(0,1,z)+y[-z:]*np.linspace(1,0,z); return y[:-z]
def dalgaS(d=4): t=tt(d); u=t/d; return flt(gur(d),[90,1400],"band")*np.interp(u,[0,.25,.32,1],[0,.7,1.4,0])*2+flt(gur(d),[2000,8000],"band")*np.interp(u,[0,.28,.36,1],[0,.1,.6,0])+np.sin(2*np.pi*40*t)*np.interp(u,[0,.28,.33,.7,1],[0,0,1.2,.1,0])
def canS(): # dokuz vurus yerine uc: saatin cani
    y=np.zeros(int(5.4*SR))
    for a in(0,1.1,2.2): t=tt(3); x=sum(np.sin(2*np.pi*f*t)*np.exp(-t*q)*g for f,q,g in((196,1.1,1),(392.5,1.6,.6),(471,2,.5),(588,2.4,.35),(1180,4,.2)))*np.minimum(1,t/.003); i=int(a*SR); y[i:i+len(x)]+=x
    return y
def tik(d=6): y=np.zeros(int(d*SR)); t=tt(.05); [y.__setitem__(slice(int(i*.5*SR),int(i*.5*SR)+len(t)),np.sin(2*np.pi*(1900 if i%2 else 2500)*t)*np.exp(-t*130)) for i in range(int(d/.5))]; return y
def kalpS(d=5): y=np.zeros(int(d*SR)); [y.__setitem__(slice(int(a*SR),int(a*SR)+int(.3*SR)),y[int(a*SR):int(a*SR)+int(.3*SR)]+np.sin(2*np.pi*52*tt(.3))*np.exp(-tt(.3)*17)*g) for i in range(int(d/.8)) for a,g in((i*.8,1),(i*.8+.22,.7))]; return y
def fis(): t=tt(1.4); return flt(gur(1.4),[400,2600],"band")*np.sin(np.pi*t/1.4)**2*(1+.4*np.sin(2*np.pi*3*t))
def cizik(d=1.6): t=tt(d); return flt(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,d],[900,1500])*(1+.05*np.sin(2*np.pi*17*t)))/SR)),[1200,4200],"band")*np.sin(np.pi*t/d)**2
KUT=[(76,0),(79,1),(83,2),(82,3),(79,4),(76,5),(75,6),(76,7),(72,8),(76,9),(79,10),(78,11),(75,12),(71,13),(72,14),(71,15)]
def kutu(m,v): t=tt(2.2); f=hz(m)*(1+.0025*np.sin(2*np.pi*4.1*t)); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.45*np.sin(3.01*p)*np.exp(-t*7)+.2*np.sin(6.2*p)*np.exp(-t*16))*np.exp(-t*2.6)*np.minimum(1,t/.003)*v
def mus_korku(): # bozuk muzik kutusu + derin ugultu, 4 olcu dikissiz
    v=.42; n=int(16*v*2*SR); y=np.zeros(n)
    def e(t,x,g=1): i=(int(t*SR)+np.arange(len(x)))%n; np.add.at(y,i,x*g)
    for q in(0,1):
        for m,b in KUT:
            if not(q and b%4==2): e((b+16*q)*v,kutu(m+(1 if q and b==13 else 0),.16))
    for b,c in enumerate([(40,52,59,63),(36,48,55,59),(33,45,52,60),(35,47,54,58)]): e(b*8*v,yay(c,8*v+1.6),1.3); t=tt(8*v+.6); e(b*8*v,np.sin(2*np.pi*hz(c[0]-12)*t)*np.clip(t/.4,0,1)*np.clip((8*v+.6-t)/.6,0,1),.1)
    return y
def mus_firtina(): # kosan yaylilar ve davul
    v=.2; n=int(64*v*SR); y=np.zeros(n)
    def e(t,x,g=1): i=(int(t*SR)+np.arange(len(x)))%n; np.add.at(y,i,x*g)
    A=[(38,45,50,53),(34,46,50,53),(43,46,50,55),(33,45,49,52)]
    for b,c in enumerate(A):
        for j in range(16): t=tt(.24); m=c[[0,2,3,2][j%4]]+12; e((b*16+j)*v,flt(sum(np.sin(2*np.pi*hz(m)*k*t)/k for k in range(1,9)),2200,"low")*np.exp(-t*9)*np.minimum(1,t/.006),.13 if j%4 else .2)
        for j in(0,3,6,8,11,14): t=tt(.5); e((b*16+j)*v,np.sin(2*np.pi*(58*t+2*(1-np.exp(-t*25))))*np.exp(-t*9),.42 if j in(0,8) else .26)
        e(b*16*v,yay(c,16*v+1.2),1.5)
    return y
for k,(f,a) in {"SFX_017_DEV_ADIM":(adimD,"Devin ağır adımı"),"SFX_018_NEFES":(nefes,"Devin nefesi"),"SFX_019_KUKREME":(kukre,"Dev kükremesi"),"SFX_020_BARDAK":(bardak,"Bardak şıngırtısı"),"SFX_021_GOK":(gok_gur,"Gök gürültüsü"),"SFX_022_YAGMUR":(yagmurS,"Yağmur"),"SFX_023_DALGA":(dalgaS,"Dev dalganın yıkılması"),"SFX_024_CAN":(canS,"Saat çanı"),"SFX_025_TIK":(tik,"Saat tik takı"),"SFX_026_KALP":(kalpS,"Kalp atışı"),"SFX_027_PERDE":(fis,"Perde çekilmesi"),"SFX_028_CIZIK":(cizik,"Gerilim çığlığı"),"MUS_005_KORKU":(mus_korku,"Bozuk müzik kutusu"),"MUS_006_FIRTINA":(mus_firtina,"Fırtına takibi")}.items():
    p=yol("assets","audio",k+".wav")
    if not os.path.exists(p): x=f(); sf.write(p,x/np.abs(x).max()*.8,SR,subtype="PCM_16")
    ekle("audio","_".join(k.split("_")[:2]),k,a,yontem="numpy ses sentezi (pipeline/paket3.py)",tarif=dict(islev=k),dosya=f"assets/audio/{k}.wav")
T=oku(yol("templates","atmosfer.json")); G=T["gece"]; Z=lambda **k:{**json.loads(json.dumps(G)),**k}
T.setdefault("aksam",{**json.loads(json.dumps(T["safak"])),"gokUst":"#2b2a6e","gokAlt":"#f08a5a","yildiz":.4,"hemi":["#b9a8ff","#7a4a58",1.5],"ana":["#ff9e62",2.3,[-.7,.4,-.45]],"pencere":2.2,"kontur":["#ffb070",1.2],"sis":[60,260],"poz":1.2})
T.setdefault("korku",Z(gokUst="#04101c",gokAlt="#2f5a66",yildiz=.25,cisim=[.12,.3,1],cisimRenk="#d8f5e8",bulut="#2b4652",bulutIsik="#0e222b",sis=[16,120],hemi=["#6fa8b8","#1c2c3c",1.05],ana=["#a8e4e0",1.9,[.35,.6,.75]],dolgu=["#5f86a8",.75],deniz=["#04141f","#2a5a68"],pencere=0,poz=1.28,vinyet=.5,parlama=.42,kontur=["#9ff0e0",2.2],doy=1.05))
T.setdefault("firtina",Z(gokUst="#0a1226",gokAlt="#3d567c",yildiz=0,cisim=[0,-.5,-1],cisimRenk="#223",bulut="#3a4868",bulutIsik="#141c30",sis=[26,190],hemi=["#8fa9d8","#2b3450",1.35],ana=["#c4d6ff",1.7,[-.4,.7,-.5]],dolgu=["#a8bce0",1.1],deniz=["#071a38","#2f6088"],dalga=2.1,dalgaHiz=1.5,pencere=1.2,poz=1.25,vinyet=.42,kontur=["#a8c8ff",1.9],doy=1.05))
T.setdefault("oda_gece",Z(gokUst="#0a1430",gokAlt="#3a5a86",sis=[40,200],hemi=["#8aa0dc","#4a3a52",1.05],ana=["#a9c8ff",3.2,[-.25,.55,1]],dolgu=["#ffcf9a",.55],pencere=0,poz=1.25,vinyet=.46,kontur=["#7fa8ff",.6]))
T.setdefault("oda_lamba",Z(gokUst="#18246e",gokAlt="#5a78d2",hemi=["#ffdcb0","#6a4a4a",1.35],ana=["#a9c8ff",1.6,[-.25,.55,1]],dolgu=["#ffd09a",1.5],pencere=1.8,poz=1.2,vinyet=.34,kontur=["#ffc890",.7]))
yaz(yol("templates","atmosfer.json"),T)
