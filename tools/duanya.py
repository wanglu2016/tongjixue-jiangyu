"""断崖与数目两页的数据。raw/agg1.npz（第一遍普查的合计）→ assets/d-duanya.js、assets/d-shumu.js、data/*.csv"""
import numpy as np,json,sys,os,base64,zlib,csv
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));a=dict(np.load(sys.argv[1]+'/agg1.npz'))
F='农学,艺术与人文,生化与分子,商学,化学工程,化学,计算机,决策科学,地球科学,经济与金融,能源,工程,环境科学,免疫与微生物,材料,数学与统计,医学,神经科学,护理,药理,物理,心理学,社会科学,兽医,牙科,健康职业,未分'.split(',')
z64=lambda x,t:base64.b64encode(zlib.compress(x.astype(t).tobytes(),9)).decode()
ci,cv=a['ci'],a['cv'];e,l,h=cv.T.astype(float);w=np.log(np.maximum(h,1e-9))-np.log(np.maximum(l,1e-9))
ok=(l>0)&(e>0)&(h>l)&(np.abs(np.log(np.maximum(e,1e-9))-(np.log(np.maximum(h,1e-9))+np.log(np.maximum(l,1e-9)))/2)<np.maximum(.12*w,.02))
z=np.log(np.maximum(e,1e-9))/np.where(ok,w/3.919928,1);f=ci[:,2];y=ci[:,1];yb=np.clip((y-1985)//5,0,8)   # 1985–89 … 2025–26；1985 以前并入第一档
ok&=y>=1980
NB=9;BZ=320;BW=.049;Hz=np.zeros((27,NB,BZ),np.uint32);b=np.floor(np.clip(z,-7.8399,7.8399)/BW+160).astype(int)   # 每格 0.049，1.96 恰好是格子的边
np.add.at(Hz,(f[ok],yb[ok],b[ok]),1)
print('比值',len(z),'合格',ok.sum(),'|z|>1.96',(np.abs(z[ok])>1.96).mean().round(4))
# p 值：a.p3 27×16×1000（1950 起五年一档）→ 取 1985 起九档
p3=a['p3'][:,7:16];p2=a['p2'][:,7:16];p3=p3.copy();p2=p2.copy();p3[:,0]+=a['p3'][:,:7].sum(1);p2[:,0]+=a['p2'][:,:7].sum(1)
print('p',a['p2'].sum(),a['p3'].sum(),a['p4'].sum())
tot=dict(abs=int(a['abs'].sum()),works=int(a['works'].sum()),p=int(a['p2'].sum()+a['p3'].sum()+a['p4'].sum()),ci=int(len(z)),ok=int(ok.sum()),n=int(a['ns'][:,3].sum()),num=int(a['num'].sum()),pct=int(a['pct'].sum()))
withp=[[int(a['withp'][:,j].sum()),int(a['abs'][:,j].sum())] for j in range(77)]
open(R+'/assets/d-duanya.js','w').write('window.DY='+json.dumps(dict(F=F,tot=tot,hz=z64(Hz,'<u4'),p3=z64(p3[:,:,:201],'<u4'),p2=z64(p2[:,:,:21],'<u4'),withp=withp),ensure_ascii=False,separators=(',',':'))+'\n')
with open(R+'/data/zhi-z.csv','w',newline='') as g:
    c=csv.writer(g);c.writerow(['领域','年份档','z 下端','条数'])
    for i in range(27):
        for j in range(NB):
            for k in range(BZ):
                if Hz[i,j,k]:c.writerow([F[i],f'{1985+5*j}–{min(1989+5*j,2026)}',round((k-160)*BW,3),int(Hz[i,j,k])])
with open(R+'/data/zhi-p.csv','w',newline='') as g:
    c=csv.writer(g);c.writerow(['领域','p（三位小数）','次数'])
    for i in range(27):
        for k in range(1000):
            if a['p3'][i,:,k].sum():c.writerow([F[i],f'{k/1000:.3f}',int(a['p3'][i,:,k].sum())])
# 数目
num=a['num'][:,:1000];pct=a['pct'];ns=a['ns'];nn=np.zeros((27,1001),np.int64);m=ns[:,2]<=1000;np.add.at(nn,(ns[m,0],ns[m,2]),ns[m,3])
big=a['num'].sum(0)
med=[]
for i in range(27):
    q=ns[:,0]==i;v,k=ns[q,2],ns[q,3];o=np.argsort(v);cs=np.cumsum(k[o]);med.append([int(cs[-1]) if len(cs) else 0]+[int(v[o][np.searchsorted(cs,cs[-1]*t)]) for t in(.25,.5,.75)] if len(cs) else [0,0,0,0])
# 逐档中位数
yr=[]
for b_ in range(5,16):
    q=(ns[:,1]==b_)&np.isin(ns[:,0],[16]);v,k=ns[q,2],ns[q,3];o=np.argsort(v);cs=np.cumsum(k[o]);yr.append([1950+5*b_]+[int(v[o][np.searchsorted(cs,cs[-1]*t)]) for t in(.25,.5,.75)])
print(med,yr)
open(R+'/assets/d-shumu.js','w').write('window.SM='+json.dumps(dict(F=F,tot=tot,num=z64(num,'<u4'),pct=z64(pct,'<u4'),n=z64(nn,'<u4'),big=z64(big,'<u4'),med=med,yr=yr),ensure_ascii=False,separators=(',',':'))+'\n')
with open(R+'/data/shumu.csv','w',newline='') as g:
    c=csv.writer(g);c.writerow(['整数','出现次数']);[c.writerow([i,int(big[i])]) for i in range(10000)]
# z 曲线：只看显著的那些，倒推没显示出来的有多少
def zcurve(H):
    x=np.arange(BZ//2)*BW+BW/2;a_=H[BZ//2:]+H[:BZ//2][::-1];from scipy.stats import norm
    sel=(x>1.96)&(x<6);mu=np.arange(0,6.1,.5);d=np.array([norm.pdf(x-m_)+norm.pdf(x+m_) for m_ in mu]);P=d[:,sel].sum(1)*.05
    D=d[:,sel]/P[:,None]/1;n=a_[sel];w_=np.ones(len(mu))/len(mu)
    for _ in range(4000):
        r=w_[:,None]*D;r/=r.sum(0);w_=(r*n).sum(1)/n.sum()
    pw=np.array([norm.sf(1.96-m_)+norm.cdf(-1.96-m_) for m_ in mu]);S=np.array([norm.cdf(6-m_)-norm.cdf(1.985-m_) for m_ in mu])
    N=n.sum()*w_/P;exp=(N[:,None]*d).sum(0)*BW
    ns_obs=a_[x<1.96].sum();ns_exp=exp[x<1.96].sum();return ns_obs,ns_exp,w_.round(3)
print('z 曲线：没过线的，见到',*zcurve(Hz.sum((0,1)).astype(float)))
for j in range(NB):print(1985+5*j,*zcurve(Hz[:,j].sum(0).astype(float))[:2])
