import duckdb,re,urllib.request,urllib.parse,os,json
os.makedirs('out',exist_ok=True)
def ls(prefix):
    out,tok=[],''
    while True:
        q={'list-type':'2','prefix':prefix,'max-keys':'1000'}
        if tok:q['continuation-token']=tok
        x=urllib.request.urlopen('https://openalex.s3.amazonaws.com/?'+urllib.parse.urlencode(q),timeout=60).read().decode()
        out+=[(int(n),k) for k,n in re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',x,re.S)]
        m=re.search(r'<NextContinuationToken>([^<]+)<',x)
        if not m:break
        tok=m[1]
    return out
w=ls('data/parquet/works/');s=ls('data/parquet/sources/')
print(len(w),sum(a for a,b in w)/1e9,len(s))
c=duckdb.connect();c.execute("install httpfs;load httpfs;set s3_region='us-east-1'")
fs=['s3://openalex/'+k for n,k in s if k.endswith('.parquet')]
d=c.execute(f"describe select * from read_parquet({fs[:1]})").fetchall();open('out/sources-schema.txt','w').write('\n'.join(map(str,d)))
d=c.execute(f"describe select * from read_parquet(['s3://openalex/{max(w)[1]}'])").fetchall();open('out/works-schema.txt','w').write('\n'.join(map(str,d)))
rx='statist|biometri|probab|bayes|econometri|psychometr|technometr|metrika|sankhy|environmetric|extremes|causal|survey method|sampling|chemometric|scientometric|biostatist|machine learning|stochastic|time series|forecast|multivariate|data scien|data mining|quality (technology|engineering)|classification|epidemiol.*method|clinical trials|metron|metodolo|统计|计量|概率|統計|the r journal|test$|bernoulli|markov|random|inference|information and inference|royal society of|actuari|educational and behavioral|risk analysis|reliability'
c.execute(f"copy (select id,display_name,issn_l,type,works_count,cited_by_count,summary_stats.h_index h from read_parquet({fs}) where regexp_matches(lower(display_name),'{rx}') and works_count>150 order by works_count desc) to 'out/sources.csv' (header)")
json.dump([w,s],open('out/files.json','w'))
