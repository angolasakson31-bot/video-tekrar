# Turkce seslendirme: Chatterbox Multilingual (MIT). Metin+ses+ayar ayni ise kaydi tekrar uretmez.
import sys,unicodedata,numpy as np
from ortak import *
def uret(isler,ref,tohumlar=tuple(int(x) for x in os.environ.get('TOHUM','1,2').split(','))): # isler: [(cikti_kok, metin)]
    isler=[(k,m,s) for k,m in isler for s in tohumlar if not os.path.exists(f"{k}_{s}.wav")]
    if not isler: return
    import onnxruntime as ort,librosa,soundfile as sf; from tokenizers import Tokenizer
    M=os.path.join(MODEL,"tts"); so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get("T","4")); S=lambda n:ort.InferenceSession(f"{M}/{n}.onnx",so,providers=["CPUExecutionProvider"])
    enc,emb,lm,dec=S("speech_encoder"),S("embed_tokens"),S("language_model"),S("conditional_decoder"); tok=Tokenizer.from_file(f"{M}/tokenizer.json"); SOS,EOS=6561,6562; EX=np.array([.6],np.float32)
    cond,ptok,xvec,pf=enc.run(None,{"audio_values":librosa.load(ref,sr=24000)[0][None].astype(np.float32)})
    for kok,metin,s in isler:
        r=np.random.default_rng(int(ozet(metin,s),16)%2**32); x=np.array([tok.encode("[tr]"+unicodedata.normalize("NFKD",metin.replace("I","ı").replace("İ","i").lower())).ids],dtype=np.int64); pos=np.where(x>=SOS,0,np.arange(x.shape[1])[None]-1).astype(np.int64)
        e=np.concatenate([cond,emb.run(None,{"input_ids":x,"position_ids":pos,"exaggeration":EX})[0]],1); past={f"past_key_values.{l}.{k}":np.zeros([1,16,0,64],np.float32) for l in range(30) for k in("key","value")}; mask=np.ones((1,e.shape[1]),np.int64); g=[SOS]
        for i in range(260):
            o=lm.run(None,dict(inputs_embeds=e,attention_mask=mask,**past)); lg=o[0][0,-1].astype(np.float64); u=np.unique(g); lg[u]=np.where(lg[u]<0,lg[u]*1.3,lg[u]/1.3); p=np.exp((lg-lg.max())/.7); p/=p.sum(); p[p<.05*p.max()]=0; p/=p.sum(); k=int(r.choice(len(p),p=p)); g.append(k)
            if k==EOS: break
            e=emb.run(None,{"input_ids":np.array([[k]]),"position_ids":np.array([[i+1]]),"exaggeration":EX})[0]; mask=np.concatenate([mask,np.ones((1,1),np.int64)],1); past=dict(zip(past,o[1:]))
        w=dec.run(None,{"speech_tokens":np.concatenate([ptok,np.array([[z for z in g[1:] if z<SOS]],np.int64)],1),"speaker_embeddings":xvec,"speaker_features":pf})[0].squeeze(); sf.write(f"{kok}_{s}.wav",w,24000)
if __name__=="__main__": # calisan parca: seslendir.py REF PARCA TOPLAM <<< [[kok,metin],...]
    J=json.load(sys.stdin); uret(J[int(sys.argv[2])::int(sys.argv[3])],sys.argv[1])
