# k6 kayitlari -> temizlenmis, hizlandirilmis, efektli parcalar (hikaye sirasinda)
import numpy as np,soundfile as sf,librosa,subprocess,sys; sys.path.insert(0,"/tmp/claude-0/s/244626074689/scratchpad"); from blok6 import B
from faster_whisper import WhisperModel; import glob,os
D="/tmp/claude-0/s/244626074689/scratchpad/k6/"; m=glob.glob("/home/user/video-tekrar/production-studio/.models/**/model.bin",recursive=True)[0]; W=WhisperModel(os.path.dirname(m),compute_type="int8",cpu_threads=4)
def ff(y,af,tag="x.wav"): sf.write(D+"g.wav",y,24000); subprocess.run(["ffmpeg","-v","error","-y","-i",D+"g.wav","-af",af,"-ar","24000","-ac","1",D+tag],check=True); return sf.read(D+tag)[0]
def sik(y,mx=.17):
    iv=librosa.effects.split(y,top_db=36,frame_length=1024,hop_length=256); o=[]
    for k,(a,b) in enumerate(iv):
        o.append(y[max(0,a-500):b+800]); 
        if k<len(iv)-1: o.append(np.zeros(int(min((iv[k+1][0]-b)/24000,mx)*24000*.5)))
    return np.concatenate(o)
def kes(y,kel): # kelimenin basladigi yerin oncesindeki en sessiz nokta
    w=[q for s in W.transcribe(librosa.resample(y,orig_sr=24000,target_sr=16000),language="tr",word_timestamps=True)[0] for q in s.words]; i=next(i for i,q in enumerate(w) if q.word.strip().lower().startswith((kel,'10') if kel=='on' else kel)); a,b=int(w[i-1].end*24000-1200),int(w[i].start*24000+1200); r=librosa.feature.rms(y=y,frame_length=512,hop_length=120)[0][a//120:max(a//120+1,b//120)]; return a//120*120+int(np.argmin(r))*120
Y={}
for i in range(6):
    y,_=librosa.load(f"{D}{i:02d}.wav",sr=24000); z=sik(y); v=sum(len(x.split()) for x in B[i][2])/(len(z)/24000); h=float(np.clip(3.15/v,.95,1.28)); Y[i]=ff(z,f"rubberband=tempo={h}:formant=preserved,loudnorm=I=-16:TP=-2",f"t{i}.wav"); print(i,f"{v:.2f} x{h:.2f} {len(Y[i])/24000:.1f}sn")
y,_=librosa.load(D+"06.wav",sr=24000); a=kes(y,"abi"); b=kes(y,"şimdi"); K=[sik(y[:a],.3),sik(y[a:b],.3),sik(y[b:])]
K[0]=ff(K[0],"rubberband=pitch=0.94:tempo=1.12,aecho=0.8:0.6:60|130:0.35|0.22,vibrato=f=5:d=0.18,highpass=f=140,loudnorm=I=-17:TP=-2"); K[1]=ff(K[1],"rubberband=pitch=1.30:tempo=1.08,aecho=0.8:0.6:60|130:0.35|0.22,vibrato=f=5:d=0.18,loudnorm=I=-17:TP=-2"); K[2]=ff(K[2],"rubberband=pitch=0.82:formant=shifted,equalizer=f=2600:t=q:w=1:g=3,loudnorm=I=-14:TP=-1.5")
i1=kes(Y[1],"ama"); i4=next(iter([kes(Y[4],"on")]))
P=[Y[0],Y[1][:i1],K[0],Y[1][i1:],Y[2],K[1],Y[3],Y[4][:i4],K[2],Y[4][i4:],Y[5]]
for j,p in enumerate(P): sf.write(f"{D}p{j:02d}.wav",p,24000); print(j,f"{len(p)/24000:.1f}")
print("toplam",sum(map(len,P))/24000)
