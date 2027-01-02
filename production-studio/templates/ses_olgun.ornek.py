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
TIZ3="rubberband=tempo=1.10:pitch=1.10:formant=shifted,highpass=f=130,equalizer=f=1200:t=q:w=1.4:g=4,equalizer=f=2400:t=q:w=1.2:g=4,equalizer=f=250:t=q:w=1:g=-4,asoftclip=type=tanh:threshold=.6,acompressor=threshold=-22dB:ratio=4:attack=4:release=70:makeup=3,loudnorm=I=-15:TP=-2"
subprocess.run(["ffmpeg","-v","error","-y","-i",D+"o0.wav","-af",TIZ3,"-ar","44100","-b:a","192k",D+"Ses.mp3"],check=True)
