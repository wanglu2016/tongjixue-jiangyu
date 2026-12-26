"""公用：列出 OpenAlex 全库快照（公开、免登录、CC0）的文件，分给各台机器。"""
import json,os,re,time,urllib.parse,urllib.request
import duckdb,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
QIKAN=json.load(open(HERE+'/qikan-ids.json'))                    # 统计学与概率期刊（OpenAlex 编号）
QNAMES=['sequential analysis','lifetime data analysis','stat','statistics surveys','survey methodology','sankhya','sankhyā','sankhyā the indian journal of statistics','chance','significance','mathematical methods of statistics','statistics and public policy','stats','the new zealand statistician','annual review of statistics and its application','journal of causal inference','the statistician','the annals of eugenics','annals of eugenics','statistical theory and related fields','foundations and trends® in machine learning','test','psychological methods']
TYPES="('article','review','conference-paper','preprint','book','book-chapter','dissertation','letter','editorial')"
Y0,Y1=1950,2026
def files():
    out,tok=[],''
    while True:
        q={'list-type':'2','prefix':'data/parquet/works/','max-keys':'1000'}
        if tok:q['continuation-token']=tok
        x=urllib.request.urlopen('https://openalex.s3.amazonaws.com/?'+urllib.parse.urlencode(q),timeout=60).read().decode()
        out+=[(int(n),k) for k,n in re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',x,re.S) if k.endswith('.parquet')]
        m=re.search(r'<NextContinuationToken>([^<]+)<',x)
        if not m:break
        tok=m[1]
    return ['s3://openalex/'+k for _,k in sorted(out,reverse=True)]
def shard(i,n,limit=0):
    f=files()[i::n];return f[len(f)//2:len(f)//2+limit] if limit else f
def connect():
    c=duckdb.connect()
    c.execute("install httpfs;load httpfs;set s3_region='us-east-1';set threads=2;set memory_limit='3GB';set preserve_insertion_order=false;set http_retries=10;set enable_progress_bar=false")
    return c
def text(title,inv):
    s=title or ''
    if inv:
        try:d=json.loads(inv)
        except ValueError:return s
        w=[]
        for k,ps in d.items():
            for p in ps:w.append((p,k))
        w.sort();s+=' . '+' '.join(k for _,k in w)
    return s
def retry(f,*a,tries=6):
    for k in range(tries):
        try:return f(*a)
        except Exception as e:
            print('重试',k,repr(e)[:200],flush=True);time.sleep(5+12*k)
    raise RuntimeError('读取失败')
