"""读图一页的数字。→ assets/d-dutu.js"""
import numpy as np,json,pandas as pd,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RAW=sys.argv[1]+'/'
from lingyu import F
d=pd.read_pickle(RAW+'corpus.pkl');f=np.load(RAW+'final.npz');g=f['g'];J=json.load(open(R+'/data/cities.json'));G=[x[1] for x in J['guo']];y=d.y.values;o={}
cnt=lambda a,b:np.bincount(g[(y>=a)&(y<=b)],minlength=23)
o['guo']=G;o['sh']=[[a,b,(cnt(a,b)/cnt(a,b).sum()).round(4).tolist(),int(cnt(a,b).sum())] for a,b in[(1838,1934)]+[(k,k+9) for k in range(1945,2015,10)]+[(2016,2026)]]
A=cnt(1975,1984)/cnt(1975,1984).sum();B=cnt(2016,2026)/cnt(2016,2026).sum();o['ab']=[[round(float(A[k]),4),round(float(B[k]),4)] for k in range(23)]
h=np.load(RAW+'agg2.npz')['h'];wi=np.sort(d.w.values.astype(np.int64));m=wi[np.minimum(np.searchsorted(wi,h[:,0]),len(wi)-1)]!=h[:,0];o['refs']=[len(h),int(m.sum())];hh=h[m];c=np.bincount(hh[:,3],minlength=len(d))
n=np.bincount(g,minlength=23);o['ex']=[round(float(c[g==k].mean()),1) for k in range(23)]
fc=np.zeros((23,27));np.add.at(fc,(g[hh[:,3]],hh[:,2]),1);o['exf']=[[F[i] for i in np.argsort(-np.where(np.arange(27)<26,fc[k],0)) if F[i] not in('数学与统计','决策科学')][:2] for k in range(23)]
q=np.sort(c)[::-1];o['top1']=round(float(q[:len(q)//100].sum()/q.sum()),4);o['zero']=round(float((c==0).mean()),4)
ord_=np.argsort(-c);BAD=('Statistical Power Analysis','Statistical Learning Theory','Content Analysis','Classification and Regression Trees');t=[]
for i in ord_:
    if not d.title.values[i].startswith(BAD):t.append([d.title.values[i],int(y[i]),d.sn.values[i],int(c[i]),G[g[i]]])
    if len(t)==12:break
o['top']=t
na=d.au.map(lambda a:len(a) if a is not None else 0).values;o['au']=[[a,round(float((na[(y>=a)&(y<a+5)&(na>0)]==1).mean()),4),round(float(na[(y>=a)&(y<a+5)&(na>0)].mean()),2)] for a in range(1945,2026,5)]
import glob;cc=[set()]*len(d)
for f_ in glob.glob(RAW+'p3/out/c*.json'):
    for k_,z in json.load(open(f_)):cc[k_]=set(x for x in z or [] if x)
L=[]
for a in range(1985,2026,5):
    I=[i for i in np.nonzero((y>=a)&(y<a+5))[0] if cc[i]]
    if len(I)>50:L.append([a,len(I),*[round(sum(x in cc[i] for i in I)/len(I),4) for x in('US','CN','GB','IN','IR')]])
o['cc']=L
A2=np.load(RAW+'agg2.npz');a2=A2['a'].astype(np.int64);dd=A2['d'].sum(0);nm=json.load(open(RAW+'p2/out/names.json'));ix={x:i for i,x in enumerate(nm)}
r=lambda k:[[1980+i,int(v),round(v/dd[30+i]*1e4,3)] for i,v in enumerate(a2[ix[k]].sum(0)[30:])]
o['robust']=r('+稳健');o['novel']=r('+新颖');o['prove']=r('+证明');o['rt']=r('随机数表');o['rtm']=round(a2[ix['随机数表']][16].sum()/a2[ix['随机数表']].sum(),3)
T=a2.sum((1,2));o['tot']={k:int(T[ix[k]]) for k in('SPSS','置信区间','贝叶斯定理','p 值','中位数与百分位','显著与 0.05','相关','深度学习','R 语言','+显著')}
a1=np.load(RAW+'agg1.npz');o['p3']=[int(a1['p3'].sum((0,1))[k]) for k in(49,50,51)]
s='window.DU='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'\n';open(R+'/assets/d-dutu.js','w').write(s);print(len(s))
for k in('sh','cc','au','top','exf','tot','rtm','zero','top1','refs','p3'):print(k,o[k])
print([x for x in o['rt'] if x[0]%4==0],[x for x in o['robust'] if x[0]>2015])
