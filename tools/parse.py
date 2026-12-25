"""data/cities/*.txt → 校验 → data/cities.json、data/cities.csv。
一行一条：名称|英文|年份|人物|类|检索词（英文分号隔开，* 表示后面随便）|承|驳|说明"""
import csv,json,glob,os,re,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));G=[l.rstrip('\n').split('|') for l in open(R+'/data/guo.txt',encoding='utf8') if l.strip()]
KIND='理法念图数型具谬';out=[];bad=0
for gi,f in enumerate(sorted(glob.glob(R+'/data/cities/*.txt'))):
    assert os.path.basename(f)[3:-4]==G[gi][0],f
    for l in open(f,encoding='utf8'):
        if not l.strip():continue
        p=l.rstrip('\n').split('|')
        if len(p)!=9:print('栏数',len(p),f,l[:40]);bad+=1;continue
        n,en,y,who,k,ph,c,b,t=p
        if k not in KIND:print('类',l[:40]);bad+=1
        out.append(dict(n=n,en=en,y=int(y),who=who,k=k,g=gi,ph=[x.strip() for x in ph.split(';') if x.strip()],cheng=[x for x in c.split(',') if x],bo=[x for x in b.split(',') if x],t=t))
ix={}
for i,r in enumerate(out):
    if r['n'] in ix:print('重名',r['n']);bad+=1
    ix[r['n']]=i
for r in out:
    for k in('cheng','bo'):
        for x in r[k]:
            if x not in ix:print('找不到',r['n'],k,x);bad+=1
            elif out[ix[x]]['y']>r['y']:print('先后',r['n'],r['y'],'←',x,out[ix[x]]['y']);
        r[k]=[ix[x] for x in r[k] if x in ix]
print(len(out),'条',sum(len(r['cheng']) for r in out),'承',sum(len(r['bo']) for r in out),'驳',bad,'处错')
if '-n' not in sys.argv:
    json.dump(dict(guo=G,c=out),open(R+'/data/cities.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    with open(R+'/data/cities.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow('名称 英文 年份 人物 类 国 承 驳 说明'.split())
        for r in out:w.writerow([r['n'],r['en'],r['y'],r['who'],r['k'],G[r['g']][1],'、'.join(out[i]['n'] for i in r['cheng']),'、'.join(out[i]['n'] for i in r['bo']),r['t']])
