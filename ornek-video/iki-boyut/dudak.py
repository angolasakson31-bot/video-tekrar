# anlatimdan dudak hareketi: ses siddeti -> agiz acikligi, sesli harf -> agiz genisligi
import re,json,sys,numpy as np,soundfile as sf
A,B=map(float,sys.argv[1:3]); y,sr=sf.read("../ses/anlatim.wav"); K=[]
sn=lambda s:sum(float(x)*m for x,m in zip(s.split(":"),(3600,60,1)))
for l in open("../altyazi.ass",encoding="utf8"):
    if l.startswith("Dialogue"):
        p=l.split(",",9); w=re.search(r"\\c&H1FD8FF&\}([^{]+)",p[9])[1]; K.append([w,sn(p[1])-A,sn(p[2])-A])
G=dict(A=.55,E=.8,I=.6,İ=.95,O=.1,Ö=.12,U=0,Ü=.05); F=[]
for i in range(int((B-A)*24)+2):
    t=A+i/24; s=y[int(t*sr):int((t+1/24)*sr)]; a=min(1,float(np.sqrt(np.mean(s**2)+1e-9))/.17); g=.5
    for w,b,e in K:
        if b<=t-A<e:
            v=[c for c in w if c in G]; g=G[v[min(len(v)-1,int((t-A-b)/(e-b)*len(v)))]] if v else .5
    F.append([round(a if a>.09 else 0,3),g])
json.dump(dict(agiz=F,kelime=[k for k in K if k[2]>0 and k[1]<B-A]),open("dudak.json","w"),ensure_ascii=False); print([k for k in K if k[2]>0 and k[1]<B-A])
