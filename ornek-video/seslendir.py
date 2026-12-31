# Chatterbox Multilingual (MIT) ile satir satir Turkce seslendirme
# kullanim: python seslendir.py MODEL_KLASORU [satir numaralari]
import sys,json,os,time,unicodedata,numpy as np,onnxruntime as ort,librosa,soundfile as sf
from tokenizers import Tokenizer
M=sys.argv[1]; lines=json.load(open("senaryo.json",encoding="utf8")); ids=[int(x) for x in sys.argv[2:]] or range(len(lines))
SOS,EOS=6561,6562
so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get("T","4"))
S=lambda n:ort.InferenceSession(f"{M}/{n}.onnx",so,providers=["CPUExecutionProvider"])
enc,emb,lm,dec=S("speech_encoder"),S("embed_tokens"),S("language_model"),S("conditional_decoder")
tok=Tokenizer.from_file(f"{M}/tokenizer.json")
ref=librosa.load(os.environ.get("REF",f"{M}/default_voice.wav"),sr=24000)[0][None].astype(np.float32)
cond,ptok,xvec,pfeat=enc.run(None,{"audio_values":ref})
EX=float(os.environ.get("EX","0.6")); TEMP=float(os.environ.get("SICAKLIK","0.7")); seeds=[int(z) for z in os.environ.get("SEED","1").split(",")]; OUT=os.environ.get("OUT","ses")
for seed in seeds:
  for n in ids:
      rng=np.random.default_rng(seed*100+n); t0=time.time()
      t="[tr]"+unicodedata.normalize("NFKD",lines[n].replace("I","ı").replace("İ","i").lower())
      x=np.array([tok.encode(t).ids],dtype=np.int64)
      pass
      pos=np.where(x>=SOS,0,np.arange(x.shape[1])[None]-1).astype(np.int64)
      e=np.concatenate([cond,emb.run(None,{"input_ids":x,"position_ids":pos,"exaggeration":np.array([EX],np.float32)})[0]],1)
      past={f"past_key_values.{l}.{k}":np.zeros([1,16,0,64],np.float32) for l in range(30) for k in("key","value")}
      mask=np.ones((1,e.shape[1]),np.int64); g=[SOS]
      for i in range(260):
          o=lm.run(None,dict(inputs_embeds=e,attention_mask=mask,**past)); lg=o[0][0,-1].astype(np.float64)
          u=np.unique(g); lg[u]=np.where(lg[u]<0,lg[u]*1.3,lg[u]/1.3)
          p=lg/TEMP; p=np.exp(p-p.max()); p/=p.sum(); p[p<0.05*p.max()]=0; p/=p.sum()
          k=int(rng.choice(len(p),p=p)); g.append(k)
          if k==EOS: break
          e=emb.run(None,{"input_ids":np.array([[k]]),"position_ids":np.array([[i+1]]),"exaggeration":np.array([EX],np.float32)})[0]
          mask=np.concatenate([mask,np.ones((1,1),np.int64)],1); past=dict(zip(past,o[1:]))
      s=np.concatenate([ptok,np.array([[z for z in g[1:] if z<SOS]],np.int64)],1)
      w=dec.run(None,{"speech_tokens":s,"speaker_embeddings":xvec,"speaker_features":pfeat})[0].squeeze()
      sf.write(f"{OUT}/{n:02d}_{seed}.wav",w,24000); print(n,round(len(w)/24000,2),"s, sure",round(time.time()-t0,1),flush=True)
