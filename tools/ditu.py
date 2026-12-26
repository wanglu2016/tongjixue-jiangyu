"""疆域一页的数据。raw/{pos2,guo,agg2,pca}.npz、corpus.pkl → assets/d-dian.js（点）、assets/d-cheng.js（城）、assets/t/*.js（题目）、data/*.csv"""
import numpy as np,pandas as pd,json,sys,os,base64,zlib,csv
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,label,distance_transform_edt
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RAW=sys.argv[1];J=json.load(open(R+'/data/cities.json'));C=J['c'];G=J['guo'];K=len(G)
from lingyu import F
b64=lambda a,t=None:base64.b64encode(zlib.compress((a.astype(t) if t else a).tobytes(),9)).decode()
d=pd.read_pickle(RAW+'/corpus.pkl');n=len(d);p=np.load(RAW+'/pos2.npz')['xy'];q=np.load(RAW+'/guo.npz');g=q['g'].astype(int);cp=q['cp']
lo=np.percentile(p,.03,axis=0);hi=np.percentile(p,99.97,axis=0);m=(hi-lo)*.015;lo-=m;hi+=m;W=hi[0]-lo[0];AS=(hi[1]-lo[1])/W
xy=np.clip((p-lo)/W,[0,0],[1,AS]);xy[:,1]=AS-xy[:,1];y=d.y.values.astype(int)
# 国：分类器给的，再听听近邻的意见（十五个近邻里过半都是别国，自己又拿不准，就随近邻）
T=cKDTree(xy);nb=T.query(xy,k=26,workers=2)[1][:,1:];cnt=np.zeros((n,K),np.float32)
for j in range(25):cnt[np.arange(n),g[nb[:,j]]]+=1
top=cnt.argmax(1);sw=(cnt.max(1)>=13)&(q['marg']<.35)&(top!=g);g=np.where(sw,top,g);print('随近邻改',sw.sum())
# 近十年的热度
nb2=T.query(xy,k=201,workers=2)[1];rec=(y>=2016).astype(np.float32);hot=rec[nb2].mean(1)/rec.mean();print('热度',np.percentile(hot,[1,10,50,90,99]))
# 谁在引用：外学科四大类
h=np.load(RAW+'/agg2.npz')['h'];kid=pd.read_parquet(RAW+'/corp/ids.parquet');assert (kid.w.values==d.w.values).all()
tot_all=len(h);wi=np.sort(d.w.values.astype(np.int64));h=h[wi[np.minimum(np.searchsorted(wi,h[:,0]),n-1)]!=h[:,0]];print('引用',tot_all,'其中来自外面',len(h))
GR={}   # 领域 → 类
for i,f in enumerate(F):GR[i]=0 if f in('医学','神经科学','护理','药理','兽医','牙科','健康职业','免疫与微生物','生化与分子') else 1 if f in('商学','经济与金融','心理学','社会科学','艺术与人文') else 2 if f in('计算机','工程','材料','能源','化学工程','化学','物理') else 3 if f in('农学','环境科学','地球科学') else -1
gm=np.array([GR[i] for i in range(27)]);fc=np.zeros((n,27),np.int32);np.add.at(fc,(h[:,3],h[:,2]),1);gc=np.stack([fc[:,gm==k].sum(1) for k in range(4)],1);by=np.where(gc.sum(1)>=3,gc.argmax(1),4);print('谁在用',np.bincount(by))
tot=h.shape[0];fy=np.zeros((K,27),np.int64);np.add.at(fy,(g[h[:,3]],h[:,2]),1)
# 城的位置
pc=np.load(RAW+'/pca.npz');o=np.argsort(pc['w']);X=pc['z'][o[np.searchsorted(pc['w'][o],d.w.values.astype(np.uint64))]];Xc=pc['c']
tl=d.title.str.lower().values;byc=[[] for _ in C]
for i,j in cp:byc[j].append(i)
sys.path.insert(0,R+'/tools/qushu')
from cizu import Finder,words
FD=Finder([r['ph'] for r in C]);tset=[FD.find(words(t)) for t in d.title.values]
GW,GH=320,int(320*AS)+1;pos=[];men=[]
hg=lambda I:np.histogram2d(np.minimum(xy[I,1]*320,GH-1),np.minimum(xy[I,0]*320,319),bins=[np.arange(GH+1),np.arange(321)])[0]
TOTg=gaussian_filter(hg(np.arange(n)),2.4)+.3;SHR=[gaussian_filter(hg(np.nonzero(g==k)[0]),2.4)/TOTg for k in range(K)]   # 每一处有几成归这一国
def mode(I,w,s=2.2,k=0):
    H=np.zeros((GH,GW),np.float32);np.add.at(H,(np.minimum((xy[I,1]*320).astype(int),GH-1),np.minimum((xy[I,0]*320).astype(int),319)),w);H=gaussian_filter(H,s)*SHR[k]**1.3;a=np.unravel_index(H.argmax(),H.shape);c=np.array([(a[1]+.5)/320,(a[0]+.5)/320]);e=np.hypot(*(xy[I]-c).T)<.02;return (xy[I][e]*w[e,None]).sum(0)/w[e].sum() if e.sum()>2 else c
for j,r in enumerate(C):
    I=np.array(byc[j],int);men.append(len(I));own=I[g[I]==r['g']] if len(I) else I
    if len(own)>=8:w=np.array([4. if j in tset[i] else 1. for i in own]);pos.append(mode(own,w,2.2,r['g']))
    else:
        s=X@Xc[j];s=s+.4*(g==r['g']);b=np.argsort(-s)[:40];b=b[g[b]==r['g']] if (g[b]==r['g']).sum()>=8 else b;w=np.ones(len(b))
        I=own
        if len(I):b=np.concatenate([b,np.repeat(I,3)]);w=np.ones(len(b))
        pos.append(mode(b,w,3,r['g']))
pos=np.array(pos);men=np.array(men)
for _ in range(400):   # 挤在一处的城推开一点
    D=pos[:,None]-pos[None];L=np.hypot(D[...,0],D[...,1])+np.eye(len(pos));f=np.where(L<.0105,(.0105-L)/2,0);v=D/np.maximum(L,1e-6)[...,None]
    v[L<1e-6]=[.7,.7];pos+=(v*f[...,None]).sum(1)*.5
ch=np.zeros(len(C));[ch.__setitem__(x,ch[x]+1) for r in C for x in r['cheng']]
imp=np.log10(1+men)+.55*np.sqrt(ch);yr_=np.zeros((len(C),189),np.int32);np.add.at(yr_,(cp[:,1],y[cp[:,0]]-1838),1)
A=np.load(RAW+'/agg2.npz')['a'][:len(C)];ay=A.sum(1).astype(np.int64);af=A.sum(2).astype(np.int64)
# 国名放哪里：最大一块地的最深处
Hk=np.stack([gaussian_filter(np.histogram2d(xy[g==k,1]*320,xy[g==k,0]*320,bins=[np.arange(GH+1),np.arange(321)])[0],2.4) for k in range(K)]);S=Hk.sum(0);A_=np.where(S>.9,Hk.argmax(0),-1);lab=[]
for k in range(K):
    z,m_=label(A_==k);sz=np.bincount(z.ravel());sz[0]=0;b=z==sz.argmax();e=distance_transform_edt(np.pad(b,1))[1:-1,1:-1];a=np.unravel_index(e.argmax(),e.shape);lab.append([round((a[1]+.5)/320,4),round((a[0]+.5)/320,4),int((A_==k).sum())])
print([(G[k][1],lab[k][2]) for k in range(K)])
at_=A_[np.minimum((pos[:,1]*320).astype(int),GH-1),np.minimum((pos[:,0]*320).astype(int),319)];print('城在本国',np.mean([a==r['g'] for a,r in zip(at_,C)]).round(3))
# 上色：相邻的国不同色
adj=np.zeros((K,K),int)
for a,b in((A_[:,1:],A_[:,:-1]),(A_[1:],A_[:-1]),(A_[2:],A_[:-2]),(A_[:,2:],A_[:,:-2])):
    m_=(a!=b)&(a>=0)&(b>=0);np.add.at(adj,(a[m_],b[m_]),1);np.add.at(adj,(b[m_],a[m_]),1)
rng=np.random.default_rng(3);best=None;cen=np.array(lab)[:,:2]
NC=9
for tr in range(300):
    col=rng.integers(0,NC,K)
    for _ in range(60):
        ch_=0
        for k in rng.permutation(K):
            c_=[sum(adj[k,j]*(col[j]==c)+(col[j]==c)*(j!=k)*max(0,12-60*np.hypot(*(cen[j]-cen[k])))+(col[j]==c)*(j!=k)*2 for j in range(K)) for c in range(NC)];b=int(np.argmin(c_))
            if c_[b]<c_[col[k]]-1e-9:col[k]=b;ch_=1
        if not ch_:break
    s=sum(adj[i,j]*(col[i]==col[j]) for i in range(K) for j in range(i))+.2*sum((col[i]==col[j])*max(0,.4-np.hypot(*(cen[i]-cen[j]))) for i in range(K) for j in range(i))
    if best is None or s<best[0]:best=(s,col.copy())
print('配色',best[0],best[1].tolist())
# 打乱：前 n 个点就是一个随机样本
pm=np.random.default_rng(20261226).permutation(n);xs=np.round(xy[pm]*65535).astype(np.uint16)
c8=np.clip(np.round(np.log2(1+d.c.values[pm])*12),0,255);hz=np.clip(np.round(np.log2(np.clip(hot[pm],.05,20))*40+128),0,255)
# 题目分一百二十八包：按位置对半切七次
cut=[];pk=np.zeros(n,int);fx=xs.astype(int)
def split(I,lv,node):
    if lv==7:pk[I]=node-128;return
    a=lv%2 if AS>.6 else 0;v=int(np.median(fx[I,a]));cut.append((node,v));L=fx[I,a]<v;split(I[L],lv+1,node*2);split(I[~L],lv+1,node*2+1)
split(np.arange(n),0,1);cu=np.zeros(128,np.int32)
for a,v in cut:cu[a]=v
sn=sorted(d.sn.unique());si={s:i for i,s in enumerate(sn)};D=d.iloc[pm];ti,sj,w,yy,cc=D.title.values,D.sn.values,D.w.values,D.y.values,D.c.values;B36='0123456789abcdefghijklmnopqrstuvwxyz'
def b36(v):
    s=''
    while v:v,r=divmod(int(v),36);s=B36[r]+s
    return s
os.makedirs(R+'/assets/t',exist_ok=True);tb=0
for k in range(128):
    I=np.nonzero(pk==k)[0];s='\n'.join('\t'.join((ti[i][:150].replace('\t',' ').replace('\n',' '),str(si[sj[i]]),str(cc[i]),b36(w[i]))) for i in I);b=base64.b64encode(zlib.compress(s.encode(),9)).decode();tb+=len(b);open(f'{R}/assets/t/{k}.js','w').write(f'(window.TI=window.TI||{{}})[{k}]="{b}"')
print('题目',tb/1e6,'MB')
o=dict(n=n,as_=round(float(AS),5),xy=b64(xs),y=b64(yy-1838,np.uint8),g=b64(g[pm],np.uint8),u=b64(by[pm],np.uint8),h=b64(hz,np.uint8),c=b64(c8,np.uint8),cut=cu.tolist(),sn=sn)
s='window.DIAN='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'\n';open(R+'/assets/d-dian.js','w').write(s);print('点',len(s)/1e6,'MB')
o=dict(F=F,guo=[[*G[k][1:],int(best[1][k]),*lab[k][:2],int((g==k).sum()),np.argsort(-np.where(gm>=0,fy[k],0))[:4].tolist()] for k in range(K)],c=[[r['n'],r['en'],r['y'],r['who'],r['k'],r['g'],r['cheng'],r['bo'],r['t'],round(float(pos[i][0]),4),round(float(pos[i][1]),4),int(men[i]),round(float(imp[i]),2),int(ay[i].sum()),np.argsort(-af[i])[:3].tolist()] for i,r in enumerate(C)],my=b64(yr_,np.uint16),ay=b64(ay,np.uint32),perY=np.bincount(y-1838,minlength=189).tolist(),refs=int(tot))
s='window.CHENG='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'\n';open(R+'/assets/d-cheng.js','w').write(s);print('城',len(s)/1e3,'KB')
sh=[(yy_.mean()) for yy_ in ()];np.savez(RAW+'/final.npz',xy=xy,g=g,by=by,hot=hot,fy=fy)
with open(R+'/data/lunwen-guo.csv','w',newline='',encoding='utf-8-sig') as f:
    c=csv.writer(f);c.writerow(['国','年份','论文数']);t=np.zeros((K,189),int);np.add.at(t,(g,y-1838),1)
    for k in range(K):
        for a in range(189):
            if t[k,a]:c.writerow([G[k][1],a+1838,t[k,a]])
q_=pd.read_csv(RAW+'/qikan.csv');d.groupby('sn').agg(篇数=('w','size'),最早=('y','min'),最晚=('y','max')).sort_values('篇数',ascending=False).rename_axis('刊物').to_csv(R+'/data/qikan.csv',encoding='utf-8-sig')
