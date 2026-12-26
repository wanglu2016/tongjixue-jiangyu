"""补取：每篇论文作者所在的国家和地区。"""
import sys
from concurrent.futures import ProcessPoolExecutor,as_completed
from common import *
def one(u):
    c=connect();c.execute(f"create table ids as select w,k from read_parquet('{HERE}/../../corp/ids.parquet')")
    return c.execute(f"""select ids.k,list_distinct(flatten([x.countries for x in z.authorships])) cc from (select cast(substr(id,23) as ubigint) w,authorships from read_parquet('{u}') where primary_location.source.id is not null) z join ids on z.w=ids.w""").fetchall()
if __name__=='__main__':
    i,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('out',exist_ok=True);o=[];t0=time.time()
    with ProcessPoolExecutor(4) as p:
        for k,r in enumerate(as_completed([p.submit(retry,one,u) for u in shard(i,n,int(os.environ.get('LIMIT') or 0))])):o+=r.result();print(k+1,len(o),f'{time.time()-t0:.0f}s',flush=True)
    json.dump(o,open(f'out/c{i}.json','w'))
