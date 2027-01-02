# uret8.py IS.json PARCA TOPLAM ; is: [kok,metin,ref,ex,tohum,sicaklik]
import sys,json,unicodedata,hashlib,numpy as np,onnxruntime as ort,librosa,soundfile as sf,os; from tokenizers import Tokenizer
M="/tmp/claude-0/s/244626074689/scratchpad/m"; J=json.load(open(sys.argv[1]))[int(sys.argv[2])::int(sys.argv[3])]; J=[j for j in J if not os.path.exists(j[0]+".wav")]
if not J: sys.exit()
so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get("T","1")); S=lambda n:ort.InferenceSession(f"{M}/{n}.onnx",so,providers=["CPUExecutionProvider"])
enc,emb,lm,dec=S("speech_encoder"),S("embed_tokens"),S("language_model"),S("conditional_decoder"); tok=Tokenizer.from_file(M+"/tokenizer.json"); SOS,EOS=6561,6562; C={}
for kok,metin,ref,ex,toh,sic in J:
    if ref not in C: C[ref]=enc.run(None,{"audio_values":librosa.load(ref,sr=24000)[0][None].astype(np.float32)})
    cond,ptok,xvec,pf=C[ref]; EX=np.array([ex],np.float32); r=np.random.default_rng(int(hashlib.md5((metin+str(toh)).encode()).hexdigest()[:8],16))
    x=np.array([tok.encode("[tr]"+unicodedata.normalize("NFKD",metin.replace("I","ı").replace("İ","i").lower())).ids],np.int64); pos=np.where(x>=SOS,0,np.arange(x.shape[1])[None]-1).astype(np.int64)
    e=np.concatenate([cond,emb.run(None,{"input_ids":x,"position_ids":pos,"exaggeration":EX})[0]],1); past={f"past_key_values.{l}.{k}":np.zeros([1,16,0,64],np.float32) for l in range(30) for k in("key","value")}; mask=np.ones((1,e.shape[1]),np.int64); g=[SOS]
    for i in range(260):
        o=lm.run(None,dict(inputs_embeds=e,attention_mask=mask,**past)); lg=o[0][0,-1].astype(np.float64); u=np.unique(g); lg[u]=np.where(lg[u]<0,lg[u]*1.3,lg[u]/1.3); p=np.exp((lg-lg.max())/sic); p/=p.sum(); p[p<.05*p.max()]=0; p/=p.sum(); k=int(r.choice(len(p),p=p)); g.append(k)
        if k==EOS: break
        e=emb.run(None,{"input_ids":np.array([[k]]),"position_ids":np.array([[i+1]]),"exaggeration":EX})[0]; mask=np.concatenate([mask,np.ones((1,1),np.int64)],1); past=dict(zip(past,o[1:]))
    w=dec.run(None,{"speech_tokens":np.concatenate([ptok,np.array([[z for z in g[1:] if z<SOS]],np.int64)],1),"speaker_embeddings":xvec,"speaker_features":pf})[0].squeeze(); sf.write(kok+".wav",w,24000); print(kok,round(len(w)/24000,1),flush=True)
