# Uzun tek parca anlatim kaydini (ör. Google sesi) cumlelere boler. Kullanim: ses_bol.py PROJE CIKTI_ETIKETI kayit1.wav kayit2.wav ...
# Kayitlar hikaye.txt sirasindadir. Cikti: audio/kayit/<ozet>_<etiket>.wav, puan.json ve secim.json
import sys; from ortak import *
import librosa,numpy as np,soundfile as sf; from faster_whisper import WhisperModel; from difflib import SequenceMatcher as SM
SAYI={str(i):x for i,x in enumerate('sıfır bir iki üç dört beş altı yedi sekiz dokuz on onbir oniki onüç ondört onbeş'.split())} # yazi cozucu sayilari rakamla yazabilir
def ana(ad,et,dosya):
    P=proje(ad); S=oku(P+"/scene_data/scenes.json"); ref=ses_dosyasi(S.get("voice","VOICE_001")); L=[s["narration"] for s in S["scenes"] if s["narration"]]; W=WhisperModel(os.path.join(MODEL,"asr"),compute_type="int8",cpu_threads=4); rk=lambda t:re.sub(r"\d+",lambda m:SAYI.get(m[0],m[0]),t); n=lambda t:re.sub(r"[^\w]","",low(rk(t))); K=P+"/audio/kayit/"; os.makedirs(K,exist_ok=True); pf=K+"puan.json"; pu=oku(pf) if os.path.exists(pf) else {}; sec={}; i=0
    for f in dosya:
        y,sr=librosa.load(f,sr=None); coz=lambda y:[q for z in W.transcribe(librosa.resample(y,orig_sr=sr,target_sr=16000),language="tr",beam_size=5,word_timestamps=True)[0] for q in z.words]; w=coz(y)
        # bastaki yonerge sesli okunduysa at: ilk iki cumlenin en iyi oturdugu kelimeyi bul, oncesini kes, yeniden coz
        ilk=n("".join(L[i:i+2])); bs=max(range(min(60,len(w))),key=lambda j:SM(None,ilk,"".join(n(q.word) for q in w[j:j+25])[:len(ilk)],autojunk=False).ratio())
        if bs: a0=int((w[bs-1].end)*sr/240); b0=max(a0+1,int((w[bs].start+.05)*sr/240)); r=librosa.feature.rms(y=y,frame_length=1024,hop_length=240)[0]; y=y[(a0+int(np.argmin(r[a0:b0])))*240:]; w=coz(y)
        h="".join(n(q.word) for q in w); yer=[j for j,q in enumerate(w) for _ in n(q.word)]
        # bu kayitta kac cumle var: harf harf hizala
        m="".join(n(x) for x in L[i:])[:int(len(h)*1.08)+12]; mb=SM(None,m,h,autojunk=False).get_matching_blocks(); e={a+k:b+k for a,b,s in mb for k in range(s)}; r=librosa.feature.rms(y=y,frame_length=1024,hop_length=240)[0]; c=0; kes=[]; bitti=0
        for x in L[i:]:
            k=[e[q] for q in range(c,c+len(n(x))) if q in e]; c+=len(n(x))
            if len(k)<.6*len(n(x)): break
            kes.append((x,w[yer[k[0]]],w[yer[k[-1]]],yer[k[0]],yer[k[-1]]))
        if not kes and i<len(L) and len(w)<=len(L[i].split())+1 and len(y)/sr<5: # tek kisa cumle (ör. efektli canavar sesi) taninmadi: dosya oldugu gibi o cumledir, sureler harf payina gore
            x=L[i]; iv=librosa.effects.split(y,top_db=30); t0,t1=iv[0][0]/sr,iv[-1][1]/sr; z=x.split(); T=sum(map(len,z)); c=0; kk=[]
            for q in z: kk.append([" "+q,t0+(t1-t0)*c/T,t0+(t1-t0)*(c+len(q))/T,1.]); c+=len(q)
            ad_=f"{ozet(x,ref)}_{et}.wav"; sf.write(K+ad_,y,sr); pu[ad_]=dict(puan=1.,kelime=kk,elle=True); sec[x]=ad_; i+=1; print(f,"1 cumle (taninmadi, butun alindi); toplam",i,flush=True); continue
        assert kes,'hizalanamadi: '+" ".join(q.word for q in w)
        dip=lambda a,b:(int(a*sr/240)+int(np.argmin(r[int(a*sr/240):max(int(a*sr/240)+1,int(b*sr/240))])))*240/sr
        sinir=[max(0,kes[0][1].start-.25)]+[dip(max(p[1].start+.05,p[2].end-.12),max(q[1].start+.1,p[2].end+.05)) for p,q in zip(kes,kes[1:])]+[len(y)/sr]
        for (x,_,_,a,b),t0,t1 in zip(kes,sinir,sinir[1:]):
            kk=[[rk(q.word),max(0,q.start-t0),max(0,q.end-t0),q.probability] for q in w[a:b+1]]; ad_=f"{ozet(x,ref)}_{et}.wav"; sf.write(K+ad_,y[int(t0*sr):int(t1*sr)],sr); pu[ad_]=dict(puan=SM(None,low(" ".join(q[0].strip() for q in kk)),low(x)).ratio()+.15*float(np.mean([q[3] for q in kk])),kelime=kk); sec[x]=ad_
            if pu[ad_]["puan"]<1.08: print(" zayif %.2f %s -> %s"%(pu[ad_]["puan"],x," ".join(q[0].strip() for q in kk)))
        i+=len(kes); print(f,len(kes),"cumle; toplam",i,flush=True)
    assert i==len(L),f"eksik cumle: {L[i]}"; yaz(pf,pu); yaz(P+"/audio/secim.json",sec)
if __name__=="__main__": ana(sys.argv[1],sys.argv[2],sys.argv[3:])
