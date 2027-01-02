# Altinci varlik paketi: PROJECT_006 Kuyudaki Ses. Kayitli dosyayi degistirmez, yalniz olmayani ekler.
import os
K5=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"paket5.py"),encoding="utf8").read(); exec(K5[:K5.index('an("ANIM_053')]); exec(K5[K5.index("TAU="):K5.index("def fisil")]); exec(K5[K5.index("def dav("):K5.index("TEM=")])
def model(kat,id,klas,ad,b,params={},**k): ekle(kat,id,klas,ad,yontem="prosedürel three.js modeli (engine/modeller6.js)",uretim_tarifi=dict(builder=b,params=params),builder=b,params=params,seed_notu="Model kodla kurulur, seed kullanılmaz.",**k)
for id,ad,pr in(("CHAR_029","Yusuf",dict(ust="#3d5a80",alt="#2a2f3d",tip="mont",detay="#6d4c33",detay2="#d8dde6",sac="#1f1510",stil="dagin",ten="#e5b48a",boy=.98,ayk="#3a2a20")),
 ("CHAR_030","Kerem",dict(ust="#b9c4cf",alt="#4a5568",tip="cizgili",detay2="#7f8fa3",sac="#3a2014",stil="dagin",ten="#f2c79c",boy=.68,ayk="#2e3440"))): ekle("characters",id,id,ad,yontem="prosedürel three.js modeli (engine/modeller.js + modeller4.js)",uretim_tarifi=dict(builder="karakter",params=pr),builder="karakter",params=pr)
model("environments","ENV_011_KUYU_KOYU","ENV_011_KUYU_KOYU","Kuyu köyü","koy",dict(zemin=2,sade=1,cesmesiz=1),aciklama="ENV_009 yerleşimi, ortada çeşme yok; PROP_047 kuyu (0,2,0) konur.")
for n,ad,b,p in((47,"Köy kuyusu","kuyu",{}),(48,"Kuyu yüzlü adam","kuyuAdam",{}),(49,"Yüzün çıkması","yuzCik",{}),(50,"Kuyunun içi","kuyuIci",{}),(51,"Boy aynası","ayna",{}),(52,"Kaşık","esya",dict(tip="kasik")),(53,"Traktör","esya",dict(tip="traktor")),(54,"Altın yığını","altinYigin",{}),(55,"Emiş girdabı","emis",dict(y=22)),(56,"Altı kollu gölge","golge",dict(w=12)),(57,"Altın ayak izleri","izler",{}),(58,"Sökülen ev","evSokuk",{}),(59,"Sökülen ev mavi","evSokuk",dict(duvar="#a9cdf5",cati="#3b6cb8",panjur="#d8604f")),(61,"Araba","esya",dict(tip="araba")),(60,"Çatısız kuyu","kuyu",dict(catisiz=1))): model("props",f"PROP_{n:03d}",f"PROP_{n:03d}_{b.upper()}_{n}",ad,b,p)
def altinS(d=2): y=np.zeros(int((d+.8)*SR)); [koyy(y,a,sum(np.sin(TAU*f*tt(.5)*(1+.0*i))*np.exp(-tt(.5)*(9+2*i)) for i,f in enumerate(R_.uniform(1900,5200,3)))*R_.uniform(.15,.5)) for a in np.sort(R_.uniform(0,d,60)**1.15)]; return y
def kemikS(d=2.8):
    y=np.zeros(int((d+.6)*SR))
    for a in np.sort(R_.uniform(0,d,46)): koyy(y,a,vur(.1,R_.uniform(240,900),60,.7,2.2)+flt(gur(.1),[1400,7000],"band")*np.exp(-tt(.1)*80)*1.2)
    t=tt(d); koyy(y,0,flt(np.sign(np.sin(TAU*np.cumsum(np.interp(t/d,[0,1],[46,24])*(1+.2*np.sin(TAU*7*t)))/SR)),[50,500],"band")*env(t,d,.4,.4)*.5); return np.tanh(y)
def kopmaS(): y=np.zeros(int(1.4*SR)); t=tt(.7); koyy(y,0,flt(gur(.7),[300,2600],"band")*(t/.7)**2*(.6+.4*np.sign(np.sin(TAU*38*t)))); koyy(y,.68,vur(.6,70,9,1.6,1)); koyy(y,.68,flt(gur(.15),[900,7000],"band")*np.exp(-tt(.15)*40)*1.6); return y
def emisS(d=3.4): t=tt(d); u=t/d; return flt(gur(d),[120,1400],"band")*(.4+u)*env(t,d,.3,.2)*1.5+flt(gur(d),[1800,6000],"band")*.3*(1+np.sin(TAU*6*t))*u+np.sin(TAU*np.cumsum(np.interp(u,[0,1],[38,64]))/SR)*.8*env(t,d,.2,.2)
def aynaS(): y=np.zeros(int(2.4*SR)); [koyy(y,0,np.sin(TAU*f*tt(2.3))*np.exp(-tt(2.3)*(1.6+i*.5))/(i+1)) for i,f in enumerate((1318,2637,3322,4978,6270))]; koyy(y,0,flt(gur(.3),[4000,11000],"band")*np.exp(-tt(.3)*18)*.5); return y
def cokusS(): y=np.zeros(int(3.6*SR)); t=tt(1.25); u=t/1.25; koyy(y,0,flt(gur(1.25),[200,6000],"band")*u**2.5*1.6+np.sin(TAU*np.cumsum(60+900*u**3)/SR)*u**2*.5); koyy(y,1.3,vur(2.2,40,2.2,2.6,.9)); koyy(y,1.3,flt(gur(1.2),[80,3000],"band")*np.exp(-tt(1.2)*4)*1.2); return np.tanh(y*1.2)
def kayaS(): y=np.zeros(int(1.8*SR)); koyy(y,0,vur(1.4,48,5,2.2,.9)); [koyy(y,a,vur(.2,R_.uniform(150,420),30,.4,1.5)) for a in R_.uniform(.05,.7,14)]; return np.tanh(y)
def vur3(): y=np.zeros(int(2.1*SR)); [(koyy(y,a,vur(.6,58,10,1.8,.6)),koyy(y,a,vur(.25,170,26,.6,1))) for a in(0,.5,1.0)]; return np.tanh(y)
def inS(d=5): t=tt(d); return flt(gur(d),[60,420],"band")*(.6+.4*np.sin(TAU*.4*t))*env(t,d,.8,1)*1.3+sum(np.sin(TAU*np.cumsum(f*(1+.02*np.sin(TAU*.3*t+i)))/SR)*a for i,(f,a) in enumerate(((55,.6),(58.3,.5),(110.6,.2))))*env(t,d,.8,1)
# muzik: dusuk ugultu + kalp vurusu (korku), ayni nabzin hizlisi (kacis)
def korkuM(bpm=72,bar=8,hiz=0):
    v=60/bpm; n=bar*4; L=int(n*v*SR); y=np.zeros(L+3*SR); ak=[(38,45,50),(38,44,50),(36,43,51),(37,44,49)]
    for b in range(bar):
        o=b*4*v; d=4*v+1.2; t=tt(d)
        for m in ak[b%4]: f=440*2**((m-69)/12); koyy(y,o,flt(sum(np.sin(TAU*f*k*t*(1+.0015*np.sin(TAU*.5*t+k)))/k**1.2 for k in range(1,8)),[40,900],"band")*env(t,d,1,1.2)*.5)
        koyy(y,o+2*v,np.sin(TAU*(1174 if b%2 else 1108)*tt(2.6))*env(tt(2.6),2.6,.9,1.5)*.07)
        if hiz:
            for i in range(16): koyy(y,o+i*v/4,flt(np.sign(np.sin(TAU*(73.4 if b%2 else 69.3)*(2 if i%4==2 else 1)*tt(.16))),[60,700],"band")*np.exp(-tt(.16)*16)*(.55 if i%4==0 else .32))
            for i in range(4): koyy(y,o+i*v,dav(1,52))
        else:
            for i in(0,2): koyy(y,o+i*v,dav(.75,44)); koyy(y,o+i*v+.27,dav(.42,44))
    z=y[:L].copy(); z[:len(y)-L]+=y[L:]; return z
for k,(f,a) in {"SFX_053_ALTIN":(altinS,"Altın şıngırtısı"),"SFX_054_KEMIK":(kemikS,"Kemik çıtırtısıyla uzama"),"SFX_055_KOPMA":(kopmaS,"Yüzün yerinden çıkması"),"SFX_056_EMIS":(emisS,"Girdap emişi"),"SFX_057_AYNA":(aynaS,"Ayna çınlaması"),"SFX_058_COKUS":(cokusS,"Kendi içine çökme"),"SFX_059_KAYA":(kayaS,"Kayanın düşmesi"),"SFX_060_VUR3":(vur3,"Kayaya üç vuruş"),"SFX_061_KUYUIN":(inS,"Kuyunun iniltisi"),"MUS_013_KORKU":(korkuM,"Korku uğultusu"),"MUS_014_KACIS":(lambda:korkuM(132,8,1),"Korku kaçışı")}.items():
    p=yol("assets","audio",k+".wav")
    if not os.path.exists(p): x=f(); sf.write(p,x/np.abs(x).max()*.8,SR,subtype="PCM_16")
    ekle("audio","_".join(k.split("_")[:2]),k,a,yontem="numpy ses sentezi (pipeline/paket6.py)",tarif=dict(islev=k),dosya=f"assets/audio/{k}.wav")
T=oku(yol("templates","atmosfer.json")); G=lambda t,**k:{**json.loads(json.dumps(T[t])),**k}
T["ku_gunduz"]=G("koy_aksam",pencere=.5,vinyet=.22)
T["ku_gece"]=G("ay_gece",gokUst="#02060c",gokAlt="#12343c",ana=["#a8d4e0",1.7,[-.4,.75,-.5]],hemi=["#5f95a8","#26303a",1.2],pencere=1.2,vinyet=.42,sis=[40,260],doy=1.08,kontur=["#a8e0f0",1.8])
T["ku_korku"]=G("ku_gece",gokUst="#03090c",gokAlt="#1f4c56",ana=["#a8d4e0",1.75,[.4,.7,-.5]],hemi=["#5c93a2","#222a32",1.25],pencere=.05,vinyet=.52,sis=[30,190],doy=1.0,kontur=["#b0e8f4",2.6])
T["ku_sis"]=G("ku_gece",gokUst="#5d727a",gokAlt="#93a6a8",bulut="#8c9ea4",bulutIsik="#4a5a60",ana=["#dce8ea",1.5,[-.4,.8,-.5]],hemi=["#b4c6ca","#5d6468",1.35],pencere=.2,vinyet=.36,sis=[14,92],doy=.86,poz=1.08,parlama=.2)
T["ku_ic"]=G("ku_korku",gokUst="#000000",gokAlt="#020405",hemi=["#4f7f8c","#1d2228",.55],ana=["#9cc8d4",.5,[0,.7,-.5]],sis=[40,140])
T["ku_oda"]=G("ay_oda",vinyet=.5)
T["ku_safak"]=G("ay_altin",gokUst="#3a5a9a",gokAlt="#f0b070",vinyet=.2)
yaz(yol("templates","atmosfer.json"),T)
