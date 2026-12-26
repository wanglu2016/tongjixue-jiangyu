"""排位置：把每篇论文的 768 个数压到平面上。raw/emb/out/e*.npz、raw/corpus.pkl → raw/pos2.npz"""
import numpy as np,glob,sys,time
RAW=sys.argv[1];t0=time.time()
W=[];E=[]
for f in sorted(glob.glob(RAW+'/emb/out/e*.npz')):
    z=np.load(f);W.append(z['w']);E.append(z['e'].astype(np.float32))
W=np.concatenate(W);E=np.concatenate(E);C=np.load(RAW+'/emb/out/cities.npz')['e'].astype(np.float32);print(E.shape,C.shape,np.isfinite(E).all())
mu=E.mean(0);X=E-mu;cov=X.T@X/len(X);w,v=np.linalg.eigh(cov);P=v[:,::-1][:,:80];print('解释',w[::-1][:80].sum()/w.sum())
Z=X@P;Zc=(C-mu)@P;Z/=np.linalg.norm(Z,axis=1,keepdims=True);Zc/=np.linalg.norm(Zc,axis=1,keepdims=True)
np.savez(RAW+'/pca.npz',w=W,z=Z.astype(np.float32),c=Zc.astype(np.float32));print(f'{time.time()-t0:.0f}s')
# 先跑 huaguo.py 得到分国概率 P，再把它也接在后面一起排，国土才成片
import os
if os.path.exists(RAW+'/guo.npz'):
    import umap,pandas as pd
    d=pd.read_pickle(RAW+'/corpus.pkl');o=np.argsort(W);X=Z[o[np.searchsorted(W[o],d.w.values.astype(np.uint64))]]
    P=np.load(RAW+'/guo.npz')['P'].astype(np.float32);F=np.concatenate([X,.55*np.sqrt(P)],1)
    xy=umap.UMAP(n_neighbors=30,min_dist=.12,n_epochs=220,negative_sample_rate=6,low_memory=True,n_jobs=2,init='pca').fit_transform(F)
    np.savez(RAW+'/pos2.npz',w=d.w.values.astype(np.uint64),xy=xy.astype(np.float32));print(f'{time.time()-t0:.0f}s')
