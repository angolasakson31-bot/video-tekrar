# 1) en iyi ses kayitlarini secer, 2) zaman.json ve altyazi.ass yazar, 3) ses/anlatim.wav uretir
import sys,json,glob,re,os,numpy as np,librosa,soundfile as sf
from difflib import SequenceMatcher as SM
from faster_whisper import WhisperModel
KAYIT,ASR=sys.argv[1:3]; SR=48000; HIZ=float(os.environ.get("HIZ","1.05")); ARA=.16; L=json.load(open("senaryo.json",encoding="utf8"))
W=WhisperModel(ASR,compute_type="int8",cpu_threads=int(os.environ.get("T","4")))
low=lambda s:re.sub(r"[^a-zçğıöşü ]","",s.replace("I","ı").replace("İ","i").lower()).strip()
cache=f"{KAYIT}/puan.json"; P=json.load(open(cache)) if os.path.exists(cache) else {}
for f in sorted(glob.glob(f"{KAYIT}/[0-9]*.wav")):
    b=os.path.basename(f)
    if b in P: continue
    n=int(b[:2]); y=librosa.load(f,sr=16000)[0]; s,_=W.transcribe(y,language="tr",beam_size=5,word_timestamps=True); w=[[q.word,q.start,q.end,q.probability] for z in s for q in z.words]
    P[b]=dict(n=n,puan=SM(None,low(" ".join(q[0].strip() for q in w)),low(L[n])).ratio()+.15*float(np.mean([q[3] for q in w] or [0])),metin="".join(q[0] for q in w),w=w,sure=len(y)/16000); json.dump(P,open(cache,"w"),ensure_ascii=False)
sec={}
for b,p in P.items():
    if p["n"] not in sec or p["puan"]>P[sec[p["n"]]]["puan"]: sec[p["n"]]=b
for n in range(len(L)): print(n,sec.get(n),f'{P[sec[n]]["puan"]:.3f}' if n in sec else "",P[sec[n]]["metin"] if n in sec else "YOK")
if len(sec)<len(L) or "--puan" in sys.argv: sys.exit()
os.makedirs("ses",exist_ok=True); t=.12; Z=[]; parca=[]; K=[]
for n in range(len(L)):
    y=librosa.load(f"{KAYIT}/{sec[n]}",sr=SR)[0]; iv=librosa.effects.split(y,top_db=38,frame_length=2048,hop_length=256); a=max(0,iv[0][0]-int(.03*SR)); e=min(len(y),iv[-1][1]+int(.09*SR)); y=y[a:e]
    sf.write("ses/_a.wav",y,SR); os.system(f"ffmpeg -v error -y -i ses/_a.wav -af atempo={HIZ} ses/_b.wav"); y=sf.read("ses/_b.wav")[0]; y=y/np.sqrt(np.mean(y[np.abs(y)>.01]**2))*.11; k=min(len(y),480); y[:k]*=np.linspace(0,1,k); y[-k:]*=np.linspace(1,0,k)
    d=len(y)/SR; parca.append((t,y)); ek=1.6 if n==len(L)-1 else ARA+(.35 if n in(5,8,10,13) else 0)
    bas=0 if n==0 else Z[-1]["bit"]; Z.append(dict(bas=round(bas,3),bit=round(t+d+ek,3)))
    # kelime zamanlari: ASR kelimeleri senaryo kelimelerine karakter oraniyla eslenir
    S=L[n].split(); w=P[sec[n]]["w"]; A="".join(low(q[0]) for q in w); B="".join(low(q) for q in S); tc=[]
    for q in w:
        c=max(1,len(low(q[0]))); tc+=[(q[1]+(q[2]-q[1])*i/c,q[1]+(q[2]-q[1])*(i+1)/c) for i in range(c)]
    p=0
    for q in S:
        c=len(low(q)); i0=min(len(tc)-1,round(p/len(B)*len(tc))); i1=min(len(tc)-1,max(i0,round((p+c)/len(B)*len(tc))-1)); f=lambda x:t+min(d,max(0,(x-a/SR)/HIZ)); K.append([n,q,f(tc[i0][0]),f(tc[i1][1])]); p+=c
    t+=d+(0 if n==len(L)-1 else ek)
son=Z[-1]["bit"]; y=np.zeros(int(son*SR)+SR); 
for a,b in parca: i=int(a*SR); y[i:i+len(b)]+=b
sf.write("ses/anlatim.wav",y[:int(son*SR)],SR); json.dump(dict(satirlar=Z,sure=son),open("zaman.json","w")); 
for f in("_a","_b"): os.remove(f"ses/{f}.wav")
# altyazi: 1-3 kelimelik gruplar, soylenen kelime sari
G=[]; 
for k in K:
    if G and G[-1][0][0]==k[0] and len(G[-1])<3 and sum(len(q[1]) for q in G[-1])+len(k[1])<17 and G[-1][-1][1][-1] not in ".,": G[-1].append(k)
    else: G.append([k])
ts=lambda x:f"{int(x//3600)}:{int(x//60%60):02d}:{x%60:05.2f}"; buyuk=lambda s:s.replace("i","İ").replace("ı","I").upper().rstrip(".,")
o=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: A,Montserrat Black,80,&H00FFFFFF,&H00FFFFFF,&H00100A08,&H90000000,0,0,0,0,100,100,0,0,1,9,4,5,60,60,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for gi,g in enumerate(G):
    for i,k in enumerate(g):
        b=k[2] if i else g[0][2]; nx=g[i+1][2] if i+1<len(g) else min(k[3]+.25,G[gi+1][0][2] if gi+1<len(G) else 1e9)
        if nx<=b: continue
        pop=r"{\fscx86\fscy86\t(0,90,\fscx100\fscy100)}" if i==0 else ""
        o.append(f"Dialogue: 0,{ts(b)},{ts(nx)},A,,0,0,0,,{{\\pos(540,1335)}}{pop}"+" ".join((r"{\c&H1FD8FF&}"+buyuk(q[1])+r"{\c&HFFFFFF&}") if j==i else buyuk(q[1]) for j,q in enumerate(g)))
open("altyazi.ass","w",encoding="utf8").write("\n".join(o)); print("sure",son,"grup",len(G))
