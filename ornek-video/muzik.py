# Muzik ve efektler tamamen sentezlenir (telifsiz). zaman.json'a gore yerlesir.
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; Z=json.load(open("zaman.json")); T=Z["sure"]; S=Z["satirlar"]; N=int(T*SR); r=np.random.default_rng(5)
b=lambda n,f=0:S[n]["bas"]+f*(S[n]["bit"]-S[n]["bas"]); tt=lambda d:np.arange(int(d*SR))/SR
def flt(x,f,k,o=2): return sosfilt(butter(o,f,k,fs=SR,output="sos"),x)
class Bus:
    def __init__(s): s.a=np.zeros((N+SR*6,2))
    def ekle(s,t,x,g=1,p=0):
        i=int(max(0,t)*SR); x=x[:max(0,len(s.a)-i)]; s.a[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.414; s.a[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.414
M,F=Bus(),Bus(); hz=lambda m:440*2**((m-69)/12)
def piyano(m,d=3.2,v=1):
    t=tt(d); f=hz(m); x=sum(np.sin(2*np.pi*f*k*np.sqrt(1+3e-4*k*k)*t+k)*np.exp(-t*(1.1+.55*k)*(f/260)**.35)/k**1.45 for k in range(1,9)); h=flt(r.normal(size=len(t)),900,"low")*np.exp(-t*60)*.5; return (x+h)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.2)*v*.22
def yayli(ms,d,v=1):
    t=tt(d); x=0
    for m in ms:
        for dt in(-.07,0,.06): p=2*np.pi*hz(m+dt)*t+.25*np.sin(2*np.pi*5*t+m); x=x+sum(np.sin(p*k)/k**1.6 for k in range(1,7))
    e=np.clip(t/1.1,0,1)*np.clip((d-t)/1.3,0,1); return flt(x*e,1500,"low")*v*.035
VUR=60/76
# bolumler: gizem (Re minor) -> korku -> merak -> acima -> cozulme (Re major)
BOL=[(0,b(5),"giz"),(b(5),b(7),"kork"),(b(7),b(10),"merak"),(b(10),b(13),"huzun"),(b(13),T+3,"son")]
AK={"giz":[(38,62,65,69),(34,58,62,65),(31,58,62,67),(33,57,61,64)],"kork":[(38,50,57,58),(37,49,56,58)],"merak":[(38,62,65,72),(34,58,65,69),(41,60,65,69),(36,60,64,67)],"huzun":[(43,58,62,70),(41,57,60,69),(39,58,63,67),(38,57,62,66)],"son":[(38,62,66,69),(35,59,62,66),(43,59,62,67),(45,61,64,69)]}
for a,z,k in BOL:
    t=a;i=0
    while t<z-.4:
        c=AK[k][i%len(AK[k])]; d=min(4*VUR,z-t); M.ekle(t-.2,yayli([c[0]+12]+list(c[1:]),d+1.6,{"kork":1.5,"son":1.35}.get(k,1)))
        t0=tt(d+1); M.ekle(t,np.sin(2*np.pi*hz(c[0])*t0)*np.clip(t0/.3,0,1)*np.clip((d+1-t0),0,1),.07)
        if k!="kork":
            P=[0,2,3,2,1,2,3,2] if k!="son" else [0,1,2,3,4,3,2,1]; n=[c[0]+24,c[1]+12,c[2]+12,c[3]+12,c[1]+24]
            for j,q in enumerate(P):
                if t+j*VUR/2<z: M.ekle(t+j*VUR/2+r.normal()*.006,piyano(n[q],v=.5+.18*(j%4==0)+r.random()*.08),{"giz":.62,"merak":.8,"huzun":.8}.get(k,1),(-1)**j*.25)
        t+=4*VUR;i+=1
# finalde sade ezgi
for j,(q,m) in enumerate([(0,78),(1,81),(2,86),(3.5,85),(4,81),(6,78),(7,76),(8,78),(9,83),(10,81),(12,74),(13,78),(14,86)]): 
    x=b(13,.4)+q*VUR
    if x<T-.3: M.ekle(x,piyano(m,4,.95),1,.1)
# ---- efektler ----
g=r.normal(size=N+SR*6); lf=.55+.45*np.sin(2*np.pi*np.arange(len(g))/SR/5.3); F.a[:,0]+=flt(flt(g,900,"low"),120,"high")*lf*.055; F.a[:,1]+=flt(flt(np.roll(g,9111),1100,"low"),120,"high")*(1.1-lf)*.055
def vus(d=.5): t=tt(d); x=r.normal(size=len(t)); return (flt(x,[500,1400],"band")*np.sin(np.pi*t/d)**2+.5*flt(x,[1400,3500],"band")*np.sin(np.pi*t/d)**4)*.8
def sapirt(d=.7,k=1): t=tt(d); x=r.normal(size=len(t)); return flt(x,[300*k,2600*k],"band")*np.exp(-t*7)*np.minimum(1,t/.01)*.9+np.sin(2*np.pi*(180*k*t+90*k*t*t))*np.exp(-t*14)*.5
def gum(d=1.6,f=52): t=tt(d); return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*9))/9*2))*np.exp(-t*3.2)+flt(r.normal(size=len(t)),160,"low")*np.exp(-t*5)*2
def dev(d=2.6,a=62,c=95,z=70): # yumusak, balina gibi inilti
    t=tt(d); f=np.interp(t/d,[0,.35,1],[a,c,z])*(1+.012*np.sin(2*np.pi*5.2*t)); p=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(p*k)/k**1.1*(1+.4*np.sin(2*np.pi*.8*t+k)) for k in range(1,12)); return flt(x,520,"low")*np.sin(np.pi*np.clip(t/d,0,1))**.7*.3
def civ(d=.32,a=900,c=1500): t=tt(d); f=np.interp(t/d,[0,.5,1],[a,c,a*1.1]); return np.sin(2*np.pi*np.cumsum(f)/SR+2*np.sin(2*np.pi*22*t))*np.sin(np.pi*t/d)**1.5*.35
def isilti(): 
    y=np.zeros(SR*3)
    for i,m in enumerate([86,90,93,98,102,105]): x=piyano(m,2,.6); q=int(i*.07*SR); y[q:q+len(x)]+=x
    return y
for i in range(6): F.ekle(b(0,.1)+i*.52,vus(),.20,(-1)**i*.5); F.ekle(b(0,.1)+i*.52+.95,sapirt(.6,1+i%3*.2),.10,(-1)**i*.6)
F.ekle(b(1,.15),dev(3.2,45,66,50),.75); F.ekle(b(1,.5),gum(2,40),.35)
for i in range(6): F.ekle(b(3)+.1+i*.42,vus(.4),.16,.3)
F.ekle(b(4,.45),gum(1.2,70),.25); F.ekle(b(5)-.1,flt(r.normal(size=int(3.2*SR)),130,"low")*np.sin(np.pi*tt(3.2)/3.2),2.6); F.ekle(b(5,.45),sapirt(1.6,.5),.7); F.ekle(b(5,.5),gum(2.4,42),.8); F.ekle(b(5,.62),dev(2.8,58,92,64),1)
for i in range(16): F.ekle(b(6)+i*.095,flt(r.normal(size=2400),700,"low")*np.exp(-tt(.05)*70),1.1,(-1)**i*.4)
F.ekle(b(7,.38),gum(1.6,48),.55); F.ekle(b(7,.6),isilti(),.6); F.ekle(b(9,.05),dev(2.8,70,86,60),.55)
F.ekle(b(10,.42),civ(.5,700,1100),.5,-.2); F.ekle(b(10,.7),civ(.45,760,1000),.6,-.1)
for i in range(4): F.ekle(b(11,.1)+i*.8,civ(.4,820-i*20,1150),.36,.1); F.ekle(b(11,.25)+i*.8,sapirt(.35,1.6),.14)
for i in range(3): F.ekle(b(13,.04)+i*.28,flt(r.normal(size=2400),[2500,7000],"band")*np.exp(-tt(.05)*90),.5)
F.ekle(b(13,.36),civ(.3,1000,1700),.6); F.ekle(b(13,.44),vus(.7),.3); F.ekle(b(13,.72),civ(.35,1100,1800),.6); F.ekle(b(13,.75),dev(2.6,80,110,92),.6); F.ekle(b(13,.7),isilti(),.6)
for i in range(4): F.ekle(b(14,.2)+i*.22,sapirt(.35,1.5),.12)
F.ekle(b(14,.6),civ(.3,1000,1500),.45); F.ekle(b(15,.35),dev(3.2,72,104,80),.55); F.ekle(b(15,.6),civ(.4,950,1600),.35,-.5)
t=tt(2.6); ir=np.stack([flt(r.normal(size=len(t)),4200,"low")*np.exp(-t*2.6) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
def yanki(x,w): return x+np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)*w
kis=np.clip((T-np.arange(N)/SR)/1.2,0,1)[:,None]
sf.write("ses/muzik.wav",np.tanh(yanki(M.a,.4)[:N]*kis*.9),SR); sf.write("ses/efekt.wav",np.tanh(yanki(F.a,.22)[:N]*kis*.8),SR); print("tamam",T)
