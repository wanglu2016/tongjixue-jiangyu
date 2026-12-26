"""把每篇论文的标题和摘要变成 768 个数（SPECTER2，按论文互相引用学出来的），留作排位置用。"""
import sys,os,json,time,glob
import numpy as np,pyarrow.parquet as pq,torch
from transformers import AutoTokenizer,AutoModel
i,n=int(sys.argv[1]),int(sys.argv[2]);lim=int(os.environ.get('LIMIT') or 0);os.makedirs('out',exist_ok=True)
H=os.path.dirname(os.path.abspath(__file__))+'/../../'
t=pq.read_table(H+f'corp/corpus-{i:02d}.parquet').to_pydict()
torch.set_num_threads(4)
tok=AutoTokenizer.from_pretrained('allenai/specter2_base');m=AutoModel.from_pretrained('allenai/specter2_base').eval()
m=torch.ao.quantization.quantize_dynamic(m,{torch.nn.Linear},dtype=torch.qint8)
def enc(tx,L=224,B=32):
    o=np.argsort([len(x) for x in tx]);E=np.zeros((len(tx),768),np.float32);t0=time.time()
    with torch.inference_mode():
        for k in range(0,len(tx),B):
            j=o[k:k+B];x=tok([tx[q] for q in j],padding=True,truncation=True,max_length=L,return_tensors='pt')
            E[j]=m(**x).last_hidden_state[:,0].numpy()
            if k//B%50==0:print(k,len(tx),f'{time.time()-t0:.0f}s',flush=True)
    return E
tx=[a+tok.sep_token+(b or '') for a,b in zip(t['title'],t['abstract'])]
if lim:tx=tx[:lim]
np.savez(f'out/e{i:02d}.npz',w=np.array(t['w'][:len(tx)],np.uint64),e=enc(tx).astype(np.float16))
if i==0:
    c=json.load(open(H+'data/cities.json'))['c'];np.savez('out/cities.npz',e=enc([r['en']+tok.sep_token+'; '.join(p.replace('*','') for p in r['ph']) for r in c]).astype(np.float32))
