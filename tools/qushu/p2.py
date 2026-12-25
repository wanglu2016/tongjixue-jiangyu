"""第二遍。每一条思想：每个领域、每一年有多少篇摘要提到；统计学期刊的每篇论文：被哪些领域引用。"""
import sys
from concurrent.futures import ProcessPoolExecutor,as_completed
from common import *
from cizu import Finder,words,load
NF=27;NY=Y1-Y0+1
NM,PH=load();K=len(NM)
def one(u):
    c=connect();F=Finder(PH);a=np.zeros((K,NF,NY),np.int32);d=np.zeros((NF,NY),np.int64);co=np.zeros((60,60),np.int64)
    base=f"type in {TYPES} and not coalesce(is_xpac,false) and publication_year between {Y0} and {Y1} and coalesce(primary_location.source.display_name,'') not ilike 'zenodo%'"
    q=c.execute(f"""select publication_year y,try_cast(split_part(primary_topic.field.id,'/',-1) as int) f,title,abstract_inverted_index inv from read_parquet('{u}') where {base} and abstract_inverted_index is not null""")
    while True:
        rows=q.fetchmany(4000)
        if not rows:break
        for y,f,t,inv in rows:
            f=f-11 if f and 11<=f<=36 else 26;y-=Y0;d[f,y]+=1
            for i in F.find(words(text(t,inv))):a[i,f,y]+=1
    c.execute(f"create table ids as select w,k from read_parquet('{HERE}/../../corp/ids.parquet')")
    r=c.execute(f"""select cast(z.w as bigint) w,cast(z.y as bigint) y,cast(coalesce(z.f,0) as bigint) f,cast(ids.k as bigint) k from (select cast(substr(id,23) as ubigint) w,publication_year y,try_cast(split_part(primary_topic.field.id,'/',-1) as int) f,cast(substr(unnest(referenced_works),23) as ubigint) z
        from read_parquet('{u}') where publication_year is not null and not coalesce(is_xpac,false) and len(referenced_works)>0) z join ids on z.z=ids.w""").fetchnumpy()
    f=np.asarray(r['f']);hit=np.stack([np.asarray(r['w']),np.asarray(r['y']),np.where((f>=11)&(f<=36),f-11,26),np.asarray(r['k'])],1)
    return a,d,hit.astype(np.int64)
if __name__=='__main__':
    i,n=int(sys.argv[1]),int(sys.argv[2]);lim=int(os.environ.get('LIMIT') or 0);os.makedirs('out',exist_ok=True)
    fs=shard(i,n,lim);A=D=None;H=[];t0=time.time()
    with ProcessPoolExecutor(4) as pool:
        for k,r in enumerate(as_completed([pool.submit(retry,one,u) for u in fs])):
            a,d,h=r.result();A=a.astype(np.int64) if A is None else A+a;D=d if D is None else D+d;H.append(h)
            print(k+1,len(fs),int(D.sum()),int(A.sum()),sum(map(len,H)),f'{time.time()-t0:.0f}s',flush=True)
    np.savez_compressed(f'out/b{i}.npz',a=A.astype(np.int32),d=D,h=np.concatenate(H))
    if i==0:json.dump(NM,open('out/names.json','w'),ensure_ascii=False)
