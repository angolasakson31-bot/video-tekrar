import json,glob,subprocess,re,sys,os,numpy as np,soundfile as sf,librosa
from difflib import SequenceMatcher as SM
from faster_whisper import WhisperModel
D="/tmp/claude-0/s/244626074689/scratchpad/k8/"; SR=24000; J={j[0]:j[1].replace('dj','c') for j in json.load(open(D+"is.json"))}; pf=D+"puan.json"; PU=json.load(open(pf)) if os.path.exists(pf) else {}
n=lambda t:re.sub(r"[^\w]","",t.replace("I","ı").replace("İ","i").lower()); W=None
for k,t in J.items():
    if k in PU or not os.path.exists(k+".wav"): continue
    W=W or WhisperModel(D+"../wt",compute_type="int8",cpu_threads=4); d=" ".join(s.text for s in W.transcribe(librosa.load(k+".wav",sr=16000)[0],language="tr",beam_size=5)[0]); PU[k]=[round(SM(None,n(t),n(d)).ratio(),3),d.strip()]; json.dump(PU,open(pf,"w"),ensure_ascii=False)
def sec(b):
    k=max([k for k in PU if k.startswith(D+b+"_")],key=lambda k:PU[k][0]); print(b,PU[k]); return librosa.load(k+".wav",sr=SR)[0]
def bas(b,kel): # cumlenin basindaki fazla heceyi at
    from faster_whisper import WhisperModel as WM
    y=sec0(b); w=[q for s in WM(D+"../wt",compute_type="int8",cpu_threads=4).transcribe(librosa.resample(y,orig_sr=SR,target_sr=16000),language="tr",word_timestamps=True)[0] for q in s.words]; t=next((q.start for q in w if n(q.word)==kel),0); i=int(max(0,t-.12)*SR); j=int((t+.1)*SR); r=librosa.feature.rms(y=y[i:j],frame_length=240,hop_length=120)[0]; return y[i+int(np.argmin(r))*120:]
sec0=sec
def sec(b): return bas(b,"bizim") if b=="y00" else sec0(b)
def ff(y,af):
    sf.write(D+"i.wav",y,SR); subprocess.run(["ffmpeg","-v","error","-y","-i",D+"i.wav","-filter_complex",af,"-ar",str(SR),"-ac","1",D+"o.wav"],check=True); return sf.read(D+"o.wav")[0]
def sik(a,ara=.07): # cumle ici bosluklari kisalt
    iv=librosa.effects.split(a,top_db=36,frame_length=1024,hop_length=256); o=[]
    for i,(b,e) in enumerate(iv):
        b=max(0,b-500); e=min(len(a),e+900); p=a[b:e].copy(); f=150; p[:f]*=np.linspace(0,1,f); p[-f:]*=np.linspace(1,0,f); o.append(p)
        if i<len(iv)-1: o.append(np.zeros(int(ara*SR)))
    return np.concatenate(o)
KUY="highpass=f=75,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=2.5:attack=6:release=90"
def satir(b,tempo,db,ara,pit=1,ek=""):
    y=ff(sik(sec(b)),f"rubberband=tempo={tempo}:pitch={pit}:formant=preserved,{KUY}{ek}"); y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.11*10**(db/20); return [y,np.zeros(int(ara*SR))]
FIS=lambda y:y
CANAVAR="asplit=2[a][b];[b]rubberband=pitch=.6,volume=.7[c];[a]rubberband=pitch=.8:tempo=.85[d];[d][c]amix=inputs=2:normalize=0,aecho=0.8:0.6:90|210:0.3|0.18"
def ozel(b,af,db,ara): y=ff(np.concatenate([sik(sec(b),.05),np.zeros(SR//3)]),af); y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.11*10**(db/20); return [y,np.zeros(int(ara*SR))]
KIS=",lowpass=f=6500,acompressor=threshold=-28dB:ratio=4:makeup=2" # alcak, yakindan soylenen cumle
def ornek(ad,L,muz):
    y=np.concatenate([np.zeros(int(.25*SR))]+[q for p in L for q in p]+[np.zeros(int(1.2*SR))]); m=librosa.load(f"/home/user/video-tekrar/production-studio/assets/audio/{muz}.wav",sr=SR)[0]; m=np.tile(m,int(np.ceil(len(y)/len(m))))[:len(y)]; m=m/np.sqrt((m**2).mean())*.014; f=int(1*SR); m[-f:]*=np.linspace(1,0,f); sf.write(D+"t.wav",np.clip(y+m,-1,1),SR); subprocess.run(["ffmpeg","-v","error","-y","-i",D+"t.wav","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-b:a","192k",f"{D}{ad}.mp3"],check=True); print("==",ad,round(len(y)/SR,1))
if __name__=="__main__":
    def genc(tp,pit,dr): return [satir("g00",1.10*tp,0,.12,pit),satir("g01",1.10*tp,0,.12,pit),satir("g02",1.06*tp,-1,.45*dr,pit),satir("g03",1.04*tp,0,.35,pit),satir("g04",1.12*tp,1,.15,pit),satir("g05",1.05*tp,-2,.4*dr,pit,KIS),ozel("s",CANAVAR,1,.35),satir("g06",1.22*tp,3,.15,pit),satir("g07",1.08*tp,1,.5,pit),satir("g08",1.04*tp,-1,.35,pit),satir("g09",1.16*tp,1,.5*dr,pit),satir("g10",.95*min(tp,1.02),-4,.1,pit,KIS)]
    ornek("1_Genc_Sakin",genc(1,1,1),"MUS_013_KORKU"); ornek("2_Genc_Heyecanli",genc(1.12,1.05,.6),"MUS_013_KORKU")
    ornek("3_Yetiskin_Soguk",[satir("y00",1.0,0,.4),satir("y01",1.02,0,.35),satir("y02",1.03,0,.45),satir("y03",1.05,0,.12),ozel("a_0","anull",-1,.4),satir("y04",.98,-2,.6,1,KIS),satir("y05",1,0,.15),satir("y06",1.02,0,.35),ozel("b","rubberband=pitch=.95",0,.5),satir("y07",1.04,0,.2),satir("y08",.97,-2,.6,1,KIS),ozel("a_1","anull",-2,.1)],"MUS_001_GIZEM")
