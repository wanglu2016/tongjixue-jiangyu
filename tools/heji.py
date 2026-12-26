"""十八片合计：raw/p1 → raw/agg1.npz；raw/p2 → raw/agg2.npz"""
import numpy as np,glob,sys
R=sys.argv[1];A=None;X={'ns':[],'ci':[],'cv':[]}
for f in sorted(glob.glob(R+'/p1/out/a*.npz')):
    z=dict(np.load(f))
    for k in X:X[k].append(z.pop(k))
    A=z if A is None else {k:A[k]+z[k] for k in A}
if A:np.savez(R+'/agg1.npz',**A,**{k:np.concatenate(v) for k,v in X.items()});print('p1',int(A['abs'].sum()))
A=D=None;H=[]
for f in sorted(glob.glob(R+'/p2/out/b*.npz')):
    z=np.load(f);A=z['a'].astype(np.int64) if A is None else A+z['a'];D=z['d'] if D is None else D+z['d'];H.append(z['h'])
if H:np.savez_compressed(R+'/agg2.npz',a=A.astype(np.int32),d=D,h=np.concatenate(H));print('p2',A.shape,int(D.sum()),sum(map(len,H)))
