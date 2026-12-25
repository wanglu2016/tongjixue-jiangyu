"""第一遍。① 把统计学期刊的论文整篇捞出来；② 读遍所有学科的摘要，数里面的 p 值、比值与置信区间、样本量、整数、百分数。"""
import sys,random
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from common import *
NF=27;NY=Y1-Y0+1;NB=16   # 26 个领域 + 其他；逐年；五年一档
P=re.compile(r'\bp(?:\s*[- ]?\s*values?)?\s*(=|<|>|≤|≥|<=|>=|&lt;|&gt;)\s*(0?[.·]\d{1,6})(?![\d.])')
N=re.compile(r'\bn\s*=\s*(\d{1,3}(?:,\d{3})+|\d{1,7})(?![\d.,]*\d)')
RT=re.compile(r"\b(odds ratios?|a?ors?|relative risks?|risk ratios?|rate ratios?|a?rrs?|irr|hazards? ratios?|a?hrs?)\b[^.\d]{0,30}?(\d{1,3}(?:\.\d+)?)\s*[\(\[;,:]*\s*(?:95\s*%\s*)?(?:ci|c\.i\.|confidence intervals?|confidence limits?)?s?\s*[:=,\[\(]*\s*(?:95\s*%\s*)?(?:ci\s*)?[:=,\[\(\]\)]*\s*(\d{1,3}\.\d+)\s*(?:-|–|—|−|‐|‑|to|,|;)\s*(\d{1,4}\.\d+)")
I=re.compile(r'(?<![\w.,/:+=\-–])(\d{1,4})(?![\w/:%–\-]|[.,]\d|\s?%)')
PC=re.compile(r'(?<![\w.,\-–])(\d{1,2}(?:\.\d)?|100)\s?%')
def one(u):
    c=connect();rng=random.Random(u)
    a={'works':np.zeros((NF,NY),np.int64),'abs':np.zeros((NF,NY),np.int64),'num':np.zeros((NF,10000),np.int64),'pct':np.zeros((NF,1001),np.int64),
       'p2':np.zeros((NF,NB,100),np.int32),'p3':np.zeros((NF,NB,1000),np.int32),'p4':np.zeros((NB,10000),np.int32),
       'withp':np.zeros((NF,NY),np.int64),'withci':np.zeros((NF,NY),np.int64),'withn':np.zeros((NF,NY),np.int64)}
    pi=Counter();ns=Counter();ci=[];ex=[]
    src=','.join(f"'https://openalex.org/{s}'" for s in QIKAN);nm=','.join("'"+x.replace("'","''")+"'" for x in QNAMES)
    base=f"type in {TYPES} and not coalesce(is_xpac,false) and publication_year is not null"
    q=c.execute(f"""select cast(substr(id,23) as ubigint) w,publication_year y,try_cast(split_part(primary_topic.field.id,'/',-1) as int) f,title,
        case when publication_year between {Y0} and {Y1} then abstract_inverted_index end inv
        from read_parquet('{u}') where {base} and publication_year between {Y0} and {Y1} and coalesce(primary_location.source.display_name,'') not ilike 'zenodo%'""")
    while True:
        rows=q.fetchmany(4000)
        if not rows:break
        for w,y,f,t,inv in rows:
            f=f-11 if f and 11<=f<=36 else 26;yi=y-Y0;b=yi//5;a['works'][f,yi]+=1
            if not inv:continue
            a['abs'][f,yi]+=1;s=text(t,inv).lower().replace('·','.')
            if '.' in s:
                hit=0
                for m in P.finditer(s):
                    hit=1;op,v=m[1],m[2].replace('0.','.',1) if m[2][0]=='0' else m[2]
                    if op=='=':
                        d=len(v)-1;k=int(v[1:])
                        if d==2:a['p2'][f,b,k]+=1
                        elif d==3:a['p3'][f,b,k]+=1
                        elif d==4:a['p4'][b,k]+=1
                        else:pi[(f,b,'=%d位'%d)]+=1
                    else:
                        op={'&lt;':'<','&gt;':'>','≤':'<','<=':'<','≥':'>','>=':'>'}.get(op,op)
                        pi[(f,b,op+(v if v.strip('.0') and len(v)<=6 else v))]+=1
                    if rng.random()<.0002:ex.append(('p',w,y,s[max(0,m.start()-60):m.end()+30]))
                a['withp'][f,yi]+=hit
                if '95' in s or 'confidence' in s or ' ci' in s:
                    hit=0
                    for m in RT.finditer(s):
                        e,l,h=float(m[2]),float(m[3]),float(m[4]);k=m[1];z=m[0]
                        if not('ci' in z or 'confid' in z or '95' in z):continue
                        if 0<l<=e<=h<2000 and l<h:
                            hit=1;ci.append((w,y,f,0 if 'od' in k or 'or' in k else 2 if 'h' in k else 1,e,l,h,len(m[3].split('.')[1])))
                            if rng.random()<.002:ex.append(('ci',w,y,s[max(0,m.start()-30):m.end()+20]))
                    a['withci'][f,yi]+=hit
            hit=0
            for m in N.finditer(s):
                v=int(m[1].replace(',',''))
                if v:
                    hit=1;ns[(f,b,min(v,2000000))]+=1
                    if rng.random()<.0002:ex.append(('n',w,y,s[max(0,m.start()-60):m.end()+30]))
            a['withn'][f,yi]+=hit
            for x in I.findall(s):
                if x[0]!='0' or x=='0':a['num'][f,int(x)]+=1
            for x in PC.findall(s):a['pct'][f,round(float(x)*10)]+=1
    corp=c.execute(f"""select cast(substr(id,23) as ubigint) w,publication_year y,title,split_part(primary_location.source.id,'/',-1) src,primary_location.source.display_name sn,
        coalesce(cited_by_count,0) c,type,language lang,doi,try_cast(split_part(primary_topic.field.id,'/',-1) as int) f,primary_topic.display_name topic,
        [x.author.display_name for x in authorships[1:12]] au,list_distinct([x.country_code for x in institutions]) cc,
        [cast(substr(x,23) as ubigint) for x in referenced_works] refs,abstract_inverted_index inv,coalesce(is_paratext,false) para,coalesce(is_retracted,false) retr
        from read_parquet('{u}') where {base} and (primary_location.source.id in ({src}) or lower(primary_location.source.display_name) in ({nm}))""").fetchall()
    corp=[r[:14]+(text('',r[14])[3:] if r[14] else None,)+r[15:] for r in corp]
    return a,pi,ns,ci,ex,corp
if __name__=='__main__':
    i,n=int(sys.argv[1]),int(sys.argv[2]);lim=int(os.environ.get('LIMIT') or 0);os.makedirs('out',exist_ok=True)
    fs=shard(i,n,lim);A=None;pi=Counter();ns=Counter();ci=[];ex=[];corp=[];t0=time.time()
    with ProcessPoolExecutor(4) as pool:
        for k,r in enumerate(as_completed([pool.submit(retry,one,u) for u in fs])):
            a,b,c_,d,e,f=r.result()
            A=a if A is None else {x:A[x]+a[x] for x in A};pi+=b;ns+=c_;ci+=d;ex+=e;corp+=f
            print(k+1,len(fs),int(A['abs'].sum()),len(ci),len(corp),f'{time.time()-t0:.0f}s',flush=True)
    np.savez_compressed(f'out/a{i}.npz',**A,ns=np.array([(*k,v) for k,v in ns.items()],np.int64).reshape(-1,4),
        ci=np.array([x[:4]+(x[7],) for x in ci],np.int64).reshape(-1,5),cv=np.array([x[4:7] for x in ci],np.float32).reshape(-1,3))
    json.dump({'pi':[[*k,v] for k,v in pi.items()],'ex':ex},open(f'out/t{i}.json','w'),ensure_ascii=False)
    import pyarrow as pa,pyarrow.parquet as pq
    N_=['w','y','title','src','sn','c','type','lang','doi','f','topic','au','cc','refs','abstract','para','retr']
    T_=[pa.uint64(),pa.int32(),pa.string(),pa.string(),pa.string(),pa.int32(),pa.string(),pa.string(),pa.string(),pa.int32(),pa.string(),pa.list_(pa.string()),pa.list_(pa.string()),pa.list_(pa.uint64()),pa.string(),pa.bool_(),pa.bool_()]
    pq.write_table(pa.table([pa.array([r[j] for r in corp],type=T_[j]) for j in range(len(N_))],names=N_),f'out/c{i}.parquet',compression='zstd',compression_level=12)
    print('完成',f'{time.time()-t0:.0f}s')
