import sys,glob,subprocess,numpy as np,soundfile as sf,librosa; sys.path.insert(0,"/tmp/claude-0/s/244626074689/scratchpad"); from blok5 import B
D="/tmp/claude-0/s/244626074689/scratchpad/k5/"; P=[]; tot=0
for i,(s,e,L) in enumerate(B):
    y,_=librosa.load(f"{D}{i:02d}.wav",sr=24000); iv=librosa.effects.split(y,top_db=36,frame_length=1024,hop_length=256); out=[]
    for k,(a,b) in enumerate(iv):
        out.append(y[max(0,a-600):b+900])
        if k<len(iv)-1: out.append(np.zeros(int(min((iv[k+1][0]-b)/24000,.28)*24000*.6)))
    y=np.concatenate(out); w=sum(len(x.split()) for x in L); v=w/(len(y)/24000); hed=3.15 if s=="Puck" else v; h=float(np.clip(hed/v,.95,1.28))
    sf.write(D+"g.wav",y,24000); subprocess.run(["ffmpeg","-v","error","-y","-i",D+"g.wav","-af",f"rubberband=tempo={h}:formant=preserved,loudnorm=I=-16:TP=-2","-ar","24000",D+f"t{i:02d}.wav"],check=True); z,_=sf.read(D+f"t{i:02d}.wav")
    f0=librosa.yin(z.astype(np.float32),fmin=70,fmax=500,sr=24000); print(i,s,f"{v:.2f} kel/sn hiz x{h:.2f} {len(z)/24000:.1f}sn perde {np.median(f0):.0f} yayilim {np.percentile(f0,90)-np.percentile(f0,10):.0f}"); P+= [z,np.zeros(6000)]
sf.write(D+"uyuyan-dev-ses.wav",np.concatenate(P),24000); subprocess.run(["ffmpeg","-v","error","-y","-i",D+"uyuyan-dev-ses.wav","-b:a","160k",D+"uyuyan-dev-ses.mp3"]); print(sum(map(len,P))/24000)
