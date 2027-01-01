# Besinci varlik paketi: PROJECT_005 Iki Ay. Kayitli dosyayi degistirmez, yalniz olmayani ekler.
import os
K4=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"paket4.py"),encoding="utf8").read(); exec(K4[:K4.index('an("ANIM_042')]); exec(K4[K4.index("def vur("):K4.index("def krik")])
def model(kat,id,klas,ad,b,params={},**k): ekle(kat,id,klas,ad,yontem="prosedürel three.js modeli (engine/modeller5.js)",uretim_tarifi=dict(builder=b,params=params),builder=b,params=params,seed_notu="Model kodla kurulur, seed kullanılmaz.",**k)
an("ANIM_053_FLOAT","Havada süzülme",[K(0,solK=[-.5,0,1.5],sagK=[-.7,0,-1.35],solB=[.35,0,.1],sagB=[-.2,0,-.1],govde=[-.1,0,.06],bas=[-.45,0,.05]),K(.5,solK=[-.9,0,1.2],sagK=[-.4,0,-1.6],solB=[-.15,0,.1],sagB=[.4,0,-.1],govde=[-.16,0,-.06],bas=[-.5,0,-.05]),K(1,solK=[-.5,0,1.5],sagK=[-.7,0,-1.35],solB=[.35,0,.1],sagB=[-.2,0,-.1],govde=[-.1,0,.06],bas=[-.45,0,.05])],dur=1.9,loop=True)
an("ANIM_054_FLOAT_REACH","Havada aşağı uzanma",[K(0,solK=[-.7,0,.35],sagK=[-.75,0,-.2],solB=[.5,0,.15],sagB=[.2,0,-.15],govde=[.35,0,.05],bas=[.25,0,0]),K(.5,solK=[-.95,0,.2],sagK=[-.5,0,-.4],solB=[.1,0,.15],sagB=[.6,0,-.15],govde=[.4,0,-.05],bas=[.2,0,0]),K(1,solK=[-.7,0,.35],sagK=[-.75,0,-.2],solB=[.5,0,.15],sagB=[.2,0,-.15],govde=[.35,0,.05],bas=[.25,0,0])],dur=.7,loop=True)
an("ANIM_055_REACH_UP","Yukarı uzanma",[K(0,solK=[-2.75,0,.12],sagK=[-2.85,0,-.12],govde=[-.08,0,.03],bas=[-.5,0,0]),K(.5,solK=[-2.95,0,.05],sagK=[-2.65,0,-.05],govde=[-.12,0,-.03],bas=[-.55,0,0],y=.2),K(1,solK=[-2.75,0,.12],sagK=[-2.85,0,-.12],govde=[-.08,0,.03],bas=[-.5,0,0])],dur=.6,loop=True)
an("ANIM_056_COMMAND","Kolunu indirip emir verme",[K(0,sagK=[-3,0,-.25],solK=[-.3,0,.2],govde=[-.16,0,0],bas=[-.3,0,0],y=.12),K(.45,sagK=[-3.1,0,-.2],solK=[-.4,0,.25],govde=[-.2,0,0],bas=[-.35,0,0],y=.16),K(.7,sagK=[-1.3,0,-.1],solK=[.3,0,.25],govde=[.25,0,0],bas=[-.1,0,0]),K(1,sagK=[-1.2,0,-.1],solK=[.25,0,.25],govde=[.2,0,0],bas=[-.1,0,0])],dur=.75)
model("environments","ENV_009_KOY_SADE","ENV_009_KOY_SADE","Gece köyü (kolsuz çeşme)","koy",dict(zemin=2,sade=1),aciklama="ENV_006 ile aynı yerleşim, çeşmede kurma kolu yok.")
model("environments","ENV_010_CAYIR","ENV_010_CAYIR","Geniş çayır","tarla",dict(zemin=2),aciklama="Merkez (0,2,0), düz çayır yarıçap 90, çevrede köy evleri ve tepeler. Fener ayı için.")
for n,ad,b,p in((39,"Gerçek ay","ay",{}),(40,"Sahte ay","ay",dict(hale="#c8b8ff")),(41,"Gökyüzü canavarı","canavar",{}),(42,"Yıldız patlaması","yildizlar",dict(n=1500)),(43,"Yıldızlı gökyüzü","yildizlar",dict(gok=1,n=1700)),(44,"On bin fener","fenerTarla",dict(n=10000,r=58)),(45,"Kalabalık halka","kalabalik",dict(n=400,r0=61,r1=78,a0=206,a1=514)),(46,"Kalabalık ön sıra","kalabalik",dict(n=34,r0=63,r1=70,a0=154,a1=206,s=3))): model("props",f"PROP_{n:03d}",f"PROP_{n:03d}_{b.upper()}_{n}",ad,b,p)
for id,ad,pr in(("CHAR_025","Abi",dict(ust="#ffc83a",alt="#3a4a86",tip="mont",detay="#fff0b0",detay2="#e9f1f7",sac="#3a2014",stil="dagin",ten="#f2c79c",boy=.8,ayk="#b8452f",atki="#e2483c")),
 ("CHAR_026","Küçük Elif",dict(ust="#ff6f91",alt="#7a4fb0",tip="cizgili",detay2="#fff6ea",sac="#8a4a24",stil="uzun",ten="#f2c79c",boy=.66,ayk="#ffffff")),
 ("CHAR_027","Babaanne",dict(ust="#3f8f8a",alt="#54386e",tip="hirka",detay="#56aaa2",detay2="#fbe9c8",sac="#eceaf0",stil="topuz",gozluk=1,ten="#eebf97",boy=.94,ayk="#4a2f22")),
 ("CHAR_028","Anne",dict(ust="#b85a9a",alt="#3b4a68",tip="hirka",detay="#cc78b0",detay2="#fff1dc",sac="#3a2014",stil="uzun",ten="#efc3a0",boy=.98))): ekle("characters",id,id,ad,yontem="prosedürel three.js modeli (engine/modeller.js + modeller4.js)",uretim_tarifi=dict(builder="karakter",params=pr),builder="karakter",params=pr)
# ---- sesler
TAU=2*np.pi; R_=np.random.default_rng(55)
def fisil(d=5): t=tt(d); y=sum(flt(gur(d),[f,f*1.5],"band")*np.clip(np.sin(TAU*q*t+p),0,1)**2*a for f,q,p,a in((1400,1.7,0,.8),(2600,2.3,1,.6),(4200,3.1,2,.4),(700,.9,.5,.7))); return y*env(t,d,.4,.8)+.12*np.sin(TAU*np.cumsum(330+14*np.sin(TAU*.7*t))/SR)*env(t,d,.8,1)
def cat(): 
    y=np.zeros(int(2.6*SR)); koyy(y,0,vur(1.8,46,3.2,2.4,.6)); koyy(y,0,flt(gur(.25),[900,9000],"band")*np.exp(-tt(.25)*26)*3.2)
    for a in np.sort(R_.uniform(0,.55,34)): koyy(y,a,flt(gur(.06),[1200,8000],"band")*np.exp(-tt(.06)*70)*R_.uniform(.5,1.8))
    for a,f in((.02,2100),(.05,3150),(.09,2650)): koyy(y,a,np.sin(TAU*f*tt(.9))*np.exp(-tt(.9)*6)*.35)
    return np.tanh(y*1.3)
def yildizS(d=4.5):
    y=np.zeros(int((d+2.5)*SR)); koyy(y,0,flt(gur(2),[500,9000],"band")*np.exp(-tt(2)*2.2)*.8)
    for i in range(110): a=(R_.random()**1.7)*d; koyy(y,a,kutu(int(R_.choice([72,76,79,84,88,91,96,100])),.3*(1-a/d*.6)))
    return y
def fenerS(d=2.4):
    y=np.zeros(int((d+1)*SR)); n=150
    for i in range(n): u=(i/n)**.75; koyy(y,u*d,vur(.05,700+1900*u+R_.uniform(-120,120),75,.35+.4*u,1))
    t=tt(d); koyy(y,0,flt(gur(d),[200,1800],"band")*(t/d)**1.5*.8); koyy(y,d-.05,vur(.9,98,6,1,.3)); return y
def sonS(): y=np.zeros(int(1.5*SR)); koyy(y,0,flt(gur(.5),[150,2600],"band")*np.exp(-tt(.5)*9)*2); koyy(y,.02,vur(1.2,52,5,1.9,.2)); koyy(y,0,np.sin(TAU*np.cumsum(np.interp(tt(.6),[0,.6],[520,60]))/SR)*np.exp(-tt(.6)*5)*.6); return y
def yuksel(d=2.6): t=tt(d); return sum(np.sin(TAU*np.cumsum(f*(1+.9*(t/d)**1.4)*(1+.012*np.sin(TAU*5.5*t+i)))/SR) for i,f in enumerate((262,311,392,523)))*.25*env(t,d,.25,.3)*(t/d+.25)+flt(gur(d),[700,4000],"band")*.3*(t/d)**2*env(t,d,.1,.15)
def gozS(): y=np.zeros(int(1.3*SR)); t=tt(.16); koyy(y,0,np.sin(TAU*np.cumsum(np.interp(t,[0,.05,.16],[180,620,240]))/SR)*np.exp(-t*16)); koyy(y,.0,flt(gur(.1),[600,4200],"band")*np.exp(-tt(.1)*45)*1.1); koyy(y,.02,vur(1.1,62,5,1.5,.1)); t=tt(1.1); koyy(y,.02,(np.sin(TAU*740*t)+np.sin(TAU*784*t))*np.exp(-t*5)*.16); return y
def gozler(d=2.2): y=np.zeros(int((d+1.3)*SR)); [koyy(y,((i/42)**.7)*d,gozS()*(.35+.5*i/42)) for i in range(42)]; return y
def devK(d=3.8): t=tt(d); u=t/d; f=np.interp(u,[0,.15,.5,1],[44,92,74,30])*(1+.05*np.sin(TAU*9*t)+.04*np.sin(TAU*27*t)); p=TAU*np.cumsum(f)/SR; x=sum(np.sin(p*k+.4*np.sin(p*.5))/k**.55 for k in range(1,16)); f2=np.interp(u,[0,.2,.6,1],[700,1500,1150,420])*(1+.04*np.sin(TAU*13*t)); return np.tanh(1.6*flt(x,[50,2600],"band")*.35+flt(gur(d),[180,3200],"band")*1.1+.5*np.sin(TAU*np.cumsum(f2)/SR)*(.5+.5*np.sin(TAU*17*t)))*np.interp(u,[0,.06,.55,1],[0,1,.85,0])
def dalis(d=2.6): t=tt(d); u=t/d; return flt(gur(d),[250,5200],"band")*u**2.2*1.6+np.sin(TAU*np.cumsum(np.interp(u,[0,1],[900,190]))/SR)*u**1.5*.35+np.sin(TAU*np.cumsum(38+20*u)/SR)*u*.9
def agizS(d=2.4): t=tt(d); u=t/d; f=np.interp(u,[0,1],[34,62])*(1+.3*np.sign(np.sin(TAU*np.cumsum(9+10*u)/SR))); return np.tanh(2*flt(np.sign(np.sin(TAU*np.cumsum(f)/SR)),[60,900],"band"))*env(t,d,.25,.5)+flt(gur(d),[60,420],"band")*2.2*np.sin(np.pi*u)**1.2+.35*flt(gur(d),[1500,5200],"band")*u*env(t,d,.3,.5)
def sting(d=2.8): t=tt(d); return sum(np.sin(TAU*f*t*(1+.002*np.sin(TAU*6*t)))/(i+1)**.3 for i,f in enumerate((73.4,110,155.6,207.7,311.1,440.0,466.2)))*np.exp(-t*1.5)*.3+flt(gur(d),[60,3000],"band")*np.exp(-t*9)*1.6+np.sin(TAU*np.cumsum(50*np.exp(-t*2)+34)/SR)*np.exp(-t*2.2)*1.6
# ---- muzik: 140 bpm karanlik ostinato ve ayni temanin zaferi (ozgun)
def dav(g=1,f=62): t=tt(.42); return (np.sin(TAU*np.cumsum(f*(1+1.6*np.exp(-t*38)))/SR)*np.exp(-t*8.5)*1.5+flt(gur(.42),[1500,6000],"band")*np.exp(-t*60)*.5)*g
def sap(g=1): t=tt(.11); return flt(gur(.11),[5200,11000],"band")*np.exp(-t*48)*g
def tel(m,d,g=1): t=tt(d); f=440*2**((m-69)/12); return flt(sum(np.sin(TAU*f*k*t)/k for k in range(1,10)),[120,3800],"band")*np.exp(-t*9)*g
TEM=[(50,57,62,65),(50,57,62,65),(46,53,58,62),(48,55,60,63)]
def takip(bpm=140,bar=8,hafif=0):
    v=60/bpm; n=bar*4; y=np.zeros(int((n*v+3)*SR))
    for b in range(bar):
        A=TEM[b%4]; o=b*4*v
        for i in range(16): koyy(y,o+i*v/4,tel(A[[0,2,1,3,0,2,3,1][i%8]]+(0 if i%4 else 0),.24,(.6 if i%4==0 else .36)))
        koyy(y,o,yay([A[0]-12,A[0],A[2]+(12 if b%2 else 0)],4*v+.4)*4.2)
        if not hafif:
            for i in (0,1.5,2,3.25): koyy(y,o+i*v,dav(1.0 if i in(0,2) else .6))
            for i in range(8): koyy(y,o+i*v/2+v/4*0,sap(.22 if i%2 else .1))
        else: koyy(y,o,dav(.8,48)); koyy(y,o+.32*v,dav(.45,48))
    L=int(n*v*SR); z=y[:L].copy(); z[:len(y)-L]+=y[L:]; return z
def zafer(bpm=128,bar=8):
    v=60/bpm; n=bar*4; y=np.zeros(int((n*v+3)*SR)); A_=[(50,57,62,66),(55,59,62,67),(52,59,64,67),(57,61,64,69)]; EZG=[74,78,81,86,83,81,78,79,83,86,91,90,88,86,83,85]
    for b in range(bar):
        A=A_[b%4]; o=b*4*v; koyy(y,o,yay([A[0]-12,*A],4*v+.5)*4.6)
        for i in range(8): koyy(y,o+i*v/2,kutu(A[[0,1,2,3,2,3,1,2][i]]+24,.34))
        for i in range(2): koyy(y,o+i*2*v,kutu(EZG[(b*2+i)%16]+(0),.9))
        for i in (0,2): koyy(y,o+i*v,dav(.9))
        for i in (1,3): koyy(y,o+i*v,sap(.5))
    L=int(n*v*SR); z=y[:L].copy(); z[:len(y)-L]+=y[L:]; return z
for k,(f,a) in {"SFX_041_FISILTI":(fisil,"Ürpertici fısıltı"),"SFX_042_CAT":(cat,"Dev kırılma: ÇAT"),"SFX_043_YILDIZ":(yildizS,"Yıldız fışkırması"),"SFX_044_FENERLER":(fenerS,"Binlerce fenerin yanması"),"SFX_045_SONME":(sonS,"Hepsinin aynı anda sönmesi"),"SFX_046_YUKSEL":(yuksel,"Havaya yükselme"),"SFX_047_GOZ":(gozS,"Göz açılması"),"SFX_048_GOZLER":(gozler,"Yüz gözün açılması"),"SFX_049_DEVKUKRE":(devK,"Dağ kadar canavarın kükremesi"),"SFX_050_DALIS":(dalis,"Canavarın dalışı"),"SFX_051_AGIZ":(agizS,"Dev ağzın açılması"),"SFX_052_STING":(sting,"Korku vuruşu"),"MUS_010_TAKIP":(takip,"Karanlık takip"),"MUS_011_TAKIP_SESSIZ":(lambda:takip(104,8,1),"Karanlık takip, sakin"),"MUS_012_ZAFER":(zafer,"Yıldızlı zafer")}.items():
    p=yol("assets","audio",k+".wav")
    if not os.path.exists(p): x=f(); sf.write(p,x/np.abs(x).max()*.8,SR,subtype="PCM_16")
    ekle("audio","_".join(k.split("_")[:2]),k,a,yontem="numpy ses sentezi (pipeline/paket5.py)",tarif=dict(islev=k),dosya=f"assets/audio/{k}.wav")
T=oku(yol("templates","atmosfer.json")); G=lambda t,**k:{**json.loads(json.dumps(T[t])),**k}; YOK=dict(yildiz=0,cisim=[0,-1,0],cisimRenk="#000000")
T["ay_gece"]=G("koy_gece",**YOK,gokUst="#03040f",gokAlt="#1b2a66",bulut="#1a2350",bulutIsik="#0a1030",ana=["#b4c8ff",2.1,[-.45,.75,-.5]],hemi=["#7f98f0","#3a3260",1.45],sis=[80,420],pencere=1.9,poz=1.22,parlama=.4,doy=1.2,vinyet=.3)
T["ay_korku"]=G("ay_gece",gokUst="#010208",gokAlt="#1a1c5a",ana=["#9db4ff",1.9,[.35,.75,-.5]],hemi=["#6a82e0","#40285a",1.35],pencere=.25,vinyet=.42,kontur=["#9fc0ff",2.2],doy=1.24)
T["ay_kara"]=G("ay_gece",gokUst="#010207",gokAlt="#10183c",ana=["#90a8ee",1.6,[-.4,.8,-.5]],hemi=["#5f78d0","#2c2450",1.25],pencere=0,vinyet=.42)
T["ay_fener"]=G("ay_gece",gokUst="#02030c",gokAlt="#3a2350",ana=["#ffd0a0",1.9,[.3,.6,-.6]],hemi=["#9a96e8","#a8684a",1.5],dolgu=["#ffc890",.8],pencere=.1,kontur=["#ffc070",1.9],parlama=.45,vinyet=.28,doy=1.24)
T["ay_altin"]=G("ay_gece",gokUst="#151a66",gokAlt="#e08a4a",ana=["#ffe2a0",2.5,[-.4,.8,-.55]],hemi=["#b8b0ff","#c87a50",1.75],dolgu=["#ffe0b0",1.0],pencere=1.9,kontur=["#ffe0a0",1.7],parlama=.42,vinyet=.2,doy=1.22)
T["ay_oda"]=G("ev_gece",**YOK,gokUst="#03040f",gokAlt="#1b2a66")
yaz(yol("templates","atmosfer.json"),T)
