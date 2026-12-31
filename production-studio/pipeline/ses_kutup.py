# Tekrar kullanilan efekt ve muzik kutuphanesi. Hepsi sentezlenir, telif yoktur.  python ses_kutup.py  -> assets/audio/*.wav
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from ortak import *
SR=48000; r=np.random.default_rng(5); tt=lambda d:np.arange(int(d*SR))/SR; flt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output="sos"),x); gur=lambda d:r.normal(size=int(d*SR)); hz=lambda m:440*2**((m-69)/12)
def adim(k=1): t=tt(.16); return (flt(gur(.16),[180*k,1500*k],"band")*np.exp(-t*42)*1.4+np.sin(2*np.pi*95*k*t)*np.exp(-t*38)*.6)
def ruzgar(d=20): t=tt(d); return flt(flt(gur(d),700,"low"),110,"high")*(.6+.4*np.sin(2*np.pi*t/5.3))*np.minimum(1,np.minimum(t,d-t)/.5)
def vus(d=.6): t=tt(d); return flt(gur(d),[450,1500],"band")*np.sin(np.pi*t/d)**2
def gum(d=2.2,f=44): t=tt(d); return np.sin(2*np.pi*(f*t+4*(1-np.exp(-t*9))))*np.exp(-t*2.4)+flt(gur(d),150,"low")*np.exp(-t*4)*2
def dev(d=3): t=tt(d); f=np.interp(t/d,[0,.35,1],[58,92,64])*(1+.012*np.sin(2*np.pi*5.2*t)); p=2*np.pi*np.cumsum(f)/SR; return flt(sum(np.sin(p*k)/k**1.1*(1+.4*np.sin(2*np.pi*.8*t+k)) for k in range(1,12)),520,"low")*np.sin(np.pi*t/d)**.7*.4
def kapi(): t=tt(.9); f=np.interp(t,[0,.5,.9],[310,520,380]); return flt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*t/.9)**2*(.5+.5*np.sin(2*np.pi*23*t)),[300,2500],"band")*.6
def carp(): t=tt(.5); return np.sin(2*np.pi*80*t)*np.exp(-t*16)+flt(gur(.5),[150,1800],"band")*np.exp(-t*26)*1.5
def piy(m,d=3,v=1): t=tt(d); f=hz(m); return sum(np.sin(2*np.pi*f*k*np.sqrt(1+3e-4*k*k)*t+k)*np.exp(-t*(1.1+.55*k)*(f/260)**.35)/k**1.45 for k in range(1,9))*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.2)*v*.25
def isilti(): y=np.zeros(int(2.8*SR)); [y.__setitem__(slice(int(i*.07*SR),int(i*.07*SR)+int(2*SR)),y[int(i*.07*SR):int(i*.07*SR)+int(2*SR)]+piy(m,2,.6)) for i,m in enumerate([86,90,93,98,102])]; return y
def yay(ms,d): t=tt(d); x=sum(np.sin(k*(2*np.pi*hz(m+q)*t+.25*np.sin(2*np.pi*5*t+m)))/k**1.6 for m in ms for q in(-.07,0,.06) for k in range(1,6)); return flt(x*np.clip(t/1.1,0,1)*np.clip((d-t)/1.3,0,1),1500,"low")*.035
AK={"gizem":[(38,62,65,69),(34,58,62,65),(31,58,62,67),(33,57,61,64)],"gerilim":[(38,50,57,58),(37,49,56,58)],"huzun":[(43,58,62,70),(41,57,60,69),(39,58,63,67),(38,57,62,66)],"umut":[(38,62,66,69),(35,59,62,66),(43,59,62,67),(45,61,64,69)]}
def muzik(ad,vur=60/76): # 4 akorluk, dikissiz tekrarlanan dongu
    L=AK[ad]*(4//len(AK[ad])); bar=4*vur; n=int(len(L)*bar*SR); y=np.zeros(n)
    def ek(t,x,g=1): i=(int(t*SR)+np.arange(len(x)))%n; np.add.at(y,i,x*g)
    for b,c in enumerate(L):
        ek(b*bar,yay([c[0]+12,*c[1:]],bar+1.6),1.4 if ad=="gerilim" else 1); t=tt(bar+.6); ek(b*bar,np.sin(2*np.pi*hz(c[0])*t)*np.clip(t/.3,0,1)*np.clip((bar+.6-t)/.6,0,1),.07)
        if ad!="gerilim":
            q=[c[0]+24,c[1]+12,c[2]+12,c[3]+12,c[1]+24]
            for j,k in enumerate([0,2,3,2,1,2,3,2]): ek(b*bar+j*vur/2,piy(q[k],v=.5+.18*(j%4==0)),.8)
    return y
SFX={"SFX_001_ADIM_TAS":(adim(),"Taş zeminde ayak sesi"),"SFX_002_ADIM_AHSAP":(adim(.6),"Ahşapta ayak sesi"),"SFX_003_RUZGAR":(ruzgar(),"Rüzgâr ortam sesi"),"SFX_004_HIZLI_GECIS":(vus(),"Hızlı hareket, vuş"),"SFX_005_DERIN_VURUS":(gum(),"Derin vuruş"),"SFX_006_DEV_INILTI":(dev(),"Devin yumuşak iniltisi"),"SFX_007_KAPI_GICIRTI":(kapi(),"Kapı açılırken gıcırtı"),"SFX_008_KAPI_KAPANMA":(carp(),"Kapı kapanması"),"SFX_009_ISILTI":(isilti(),"Işıltı"),**{f"MUS_{i+1:03d}_{k.upper()}":(muzik(k),f"Müzik döngüsü: {k}") for i,k in enumerate(AK)}}
if __name__=="__main__":
    for k,(x,a) in SFX.items():
        sf.write(yol("assets","audio",k+".wav"),x/np.abs(x).max()*.8,SR,subtype="PCM_16"); id="_".join(k.split("_")[:2])
        yaz(yol("assets","audio",k,"v001","asset.json"),dict(id=id,ad=a,kategori="audio",surum=1,aciklama=a,yontem="numpy ses sentezi (pipeline/ses_kutup.py)",tarif=dict(islev=k),seed=5,dosya=f"assets/audio/{k}.wav",kaynak="özgün"))
    yaz(yol("assets","audio","VOICE_001_anlatici","v001","asset.json"),dict(id="VOICE_001",ad="Anlatıcı sesi",kategori="audio",surum=1,aciklama="Tutarlı anlatıcı sesi için örnek kayıt. Sentetik ses, gerçek bir kişiye ait değil.",yontem="Chatterbox Multilingual referans kaydı",tarif={},seed=None,dosya="assets/audio/VOICE_001_anlatici.wav",kaynak="sentetik"))
