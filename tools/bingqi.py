"""兵器页的数据。raw/agg2.npz（第二遍普查的合计）→ assets/d-bingqi.js、data/bingqi.csv"""
import numpy as np,json,sys,os,base64,zlib,csv
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RAW=sys.argv[1]
z=np.load(RAW+'/agg2.npz');A=z['a'].astype(np.int64);d=z['d'].astype(np.int64);nm=json.load(open(RAW+'/p2/out/names.json'));ix={n:i for i,n in enumerate(nm)}
c=json.load(open(R+'/data/cities.json'))['c'];ci={r['n']:i for i,r in enumerate(c)}
T='''t 检验|t 检验;方差分析;卡方检验;p 值;置信区间;多元回归|回归分析;相关|相关系数;秩相关;曼–惠特尼检验;威尔科克森检验;克鲁斯卡尔–沃利斯检验|克鲁斯卡尔–沃利斯;多重比较;邦费罗尼校正|邦费罗尼;费希尔精确检验|精确检验;似然比检验;逻辑斯谛回归;概率单位模型|概率单位;判别分析;因子分析;主成分分析|主成分;系统聚类|聚类分析;K 均值;典型相关;多维尺度;最大似然法|最大似然;马尔可夫链蒙特卡洛|MCMC;贝叶斯网络;分层贝叶斯;自助法;置换检验;交叉验证;EM 算法;蒙特卡洛方法|蒙特卡洛;卡普兰–迈耶曲线|卡普兰–迈耶;对数秩检验;考克斯模型;竞争风险;比值比;ROC 曲线;荟萃分析;网状荟萃分析;漏斗图;倾向评分;工具变量;两重差分;断点回归;孟德尔随机化;中介分析;因果图;双重机器学习;混合效应模型;多层模型;广义线性模型;广义估计方程;泊松回归;负二项分布|负二项;分位数回归;广义可加模型;面板数据;广义矩方法;协整;格兰杰因果;条件异方差|GARCH;博克斯–詹金斯方法|ARIMA;向量自回归;卡尔曼滤波;克里金法|克里金;空间自相关;地理加权回归;响应面法;田口方法;析因设计;随机区组;控制图;结构方程模型|结构方程;验证性因子分析|验证性因子;克龙巴赫 α;李克特量表|李克特;项目反应理论|项目反应;拉希模型|拉希;潜类别分析|潜类别;布兰德–奥特曼图|布兰德–奥特曼;科恩 κ;随机对照试验|随机试验;双盲;意向性治疗;反向传播|人工神经网络;支持向量机;分类回归树|决策树;随机森林;梯度提升;LASSO;深度学习;沙普利解释值|沙普利值;大语言模型;全基因组关联;微阵列;多基因评分;错误发现率;多重插补;效应量;决策曲线;SPSS;SAS;R 语言;+Stata|Stata;+Python|Python'''.replace('\n','').split(';')
Y0=1970;y=slice(Y0-1950,77);out=[];rows=[]
for t in T:
    k,*s=t.split('|');s=s[0] if s else k;i=ix[k];out.append([s,ci.get(k,-1),c[ci[k]]['g'] if k in ci else 17]);rows.append(A[i][:,y])
rows=np.stack(rows)   # 工具×领域×年
X='显著|显著（significant）;统计上显著|统计上显著;高度显著|高度显著;勉强显著|勉强显著;接近显著|接近显著;显著的趋势|“有显著的趋势”;未达显著|没有显著差别;稳健|稳健（robust）;新颖|新颖（novel）;有待进一步研究|有待进一步研究;功效不足|功效不足;样本量小|样本量小;证明|证明（prove）;可能|可能（may, might, could）'.split(';')
ex=[[x.split('|')[1],A[ix['+'+x.split('|')[0]]].sum(0)[y].tolist()] for x in X if '+'+x.split('|')[0] in ix]
b64=lambda a,t:base64.b64encode(zlib.compress(a.astype(t).tobytes(),9)).decode()
from lingyu import F
s='window.BQ='+json.dumps(dict(F=F,Y0=Y0,t=out,v=b64(rows,'<u4'),d=b64(d[:,y],'<u4'),ex=ex),ensure_ascii=False,separators=(',',':'))+'\n';open(R+'/assets/d-bingqi.js','w').write(s);print(len(out),'样',len(s)//1024,'KB')
with open(R+'/data/bingqi.csv','w',newline='',encoding='utf-8-sig') as g:
    w=csv.writer(g);w.writerow(['工具','检索词','年份','提到它的摘要','当年摘要总数'])
    for j,t in enumerate(T):
        k=t.split('|')[0];ph=';'.join(c[ci[k]]['ph']) if k in ci else k[1:]
        for q in range(77-(Y0-1950)):w.writerow([out[j][0],ph,Y0+q,int(rows[j][:,q].sum()),int(d[:,Y0-1950+q].sum())])
