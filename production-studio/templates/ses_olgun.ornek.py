import soundfile as sf,numpy as np,subprocess,sys
D="/tmp/claude-0/s/244626074689/scratchpad/"
a,sr=sf.read("projects/PROJECT_005_IKI_AY/audio/anlatim.wav"); a=a.mean(1) if a.ndim>1 else a; a=a[:int(20.8*sr)]
h=sr//200; r=np.array([20*np.log10(np.sqrt(np.mean(a[i:i+h]**2))+1e-6) for i in range(0,len(a)-h,h)]); q=r<-38
par=[];i=0;n=len(q);ses=[]
while i<n:
    j=i
    while j<n and q[j]==q[i]: j+=1
    if not q[i]: ses.append([i,j])
    i=j
m=[]
for s in ses:
    if m and s[0]-m[-1][1]<14: m[-1][1]=s[1]   # 70 ms alti: dogal unsuz kapanisi, dokunma
    else: m.append(s)
m=[s for s in m if s[1]-s[0]>=6]
out=np.zeros(0); f=int(.008*sr)
for k,(s,e) in enumerate(m):
    p=a[max(0,s*h-int(.02*sr)):e*h+int(.03*sr)].copy(); p[:f]*=np.linspace(0,1,f); p[-f:]*=np.linspace(1,0,f); out=np.concatenate([out,p])
    if k+1<len(m) and (m[k+1][0]-e)*h/sr>.3: out=np.concatenate([out,np.zeros(int(.04*sr))])
sf.write(D+"o0.wav",out,sr); print(len(a)/sr,"->",len(out)/sr)
eq="highpass=f=70,equalizer=f=150:t=q:w=1:g={b},equalizer=f=4200:t=q:w=1:g=-1,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,loudnorm=I=-15:TP=-2"
for ad,fl in dict(A="rubberband=tempo=1.06:pitch=.89:formant=shifted,"+eq.format(b=2),B="rubberband=tempo=1.0:pitch=.93:formant=shifted,rubberband=tempo=1.1:pitch=.86:formant=preserved,"+eq.format(b=3)).items():
    subprocess.run(["ffmpeg","-v","error","-y","-i",D+"o0.wav","-af",fl,"-ar","44100","-b:a","192k",D+f"Ses_{ad}.mp3"],check=True)
