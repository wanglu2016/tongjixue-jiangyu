"""把捞出来的论文洗一遍：去掉启事、书评、勘误、讨论；同名同年的只留一篇。 raw/p1/out/c*.parquet → raw/corpus.pkl 与 corp/*.parquet"""
import glob,re,sys,os
import numpy as np,pandas as pd
RAW=sys.argv[1]
d=pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(RAW+'/p1/out/c*.parquet'))]).drop_duplicates('w');n0=len(d)
d['title']=d.title.fillna('').str.replace(r'<[^>]+>','',regex=True).str.replace(r'\s+',' ',regex=True).str.strip()
d['tl']=d.title.str.lower().str.replace(r'[^\w]+',' ',regex=True).str.strip()
d['sn']=d.sn.replace({'Communication in Statistics- Theory and Methods':'Communications in Statistics - Theory and Methods'})
d['abstract']=d.abstract.where(d.abstract.str.len()>120)
BAD=re.compile(r"^(erratum|errata|corrigend|corrections?\b|correction to|amendment|book reviews?|reviews? of|editorial|editors?\b|letters? to|volume information|front matter|back matter|issue information|index\b|list of|contents|preface|foreword|obituar|in memoriam|announcement|news\b|acknowledge?ment|discussion|comments?\b|rejoinder|reply|response to|author s reply|authors reply|publications? received|books? received|questions and answers|call for|conference|meeting|proceedings of|report of the (council|president|editor)|annual (report|general)|minutes|referees|reviewers|thanks|telegraphic|software (update|review)|new books|jpr volume|cover and front|teaching bits|special issue|introduction to the special|guest edit|message from|note from|retract|expression of concern|publisher|the editor|puzzle|crossword|chapter notes|abstracts? of|buchbespr|boekbespr|referate)|(front matter|back matter|book review|discussion on the paper|: discussion|corrigendum|erratum|vol(ume)? \d+ issue|by [a-z]\. ?[a-z]+ .* pp\.?)")
bad=d.tl.str.contains(BAD)|d.title.str.contains(r'\b(?:pp\.|Pp\.|ISBN|£\d|\$\d\d)',regex=True)|d.type.isin(['editorial','letter','book','book-chapter','conference-paper'])
bad|=d.tl.map(d.tl.value_counts())>=4
nw=d.tl.str.split().str.len();ab=d.abstract.notna()
bad|=(nw<3)&~ab
bad|=~d.lang.fillna('en').isin(['en'])
# 同一刊同一年多数都有摘要，它却没有，又没人引：多半是书评、启事
sh=ab.groupby([d.sn,d.y]).transform('mean')
bad|=(~ab)&(sh>.5)&(d.c<15)
bad|=(~ab)&(d.c<3)&d.sn.str.contains('American Statistic|Royal Stat|Statistician|Technometrics|Biometrics|Quality Tech|Chance|Significance')&(d.y>1935)
bad|=d.sn.str.contains('Clinical Trials')&d.title.str.contains(r'^\W?(?:[A-Z]{0,2}\d+[A-Z]?|[A-Z]?\d+\.\d+)[:\s.]',regex=True)   # 会议墙报
bad|=(d.y<1838)|(d.y>2026)|d.para|d.retr
e=d[~bad].sort_values(['tl','y','c'],ascending=[True,True,False]);e=e[~e.duplicated(['tl','y'])]
e=e.sort_values(['y','w']).reset_index(drop=True)
print(n0,'→',len(e),'有摘要',e.abstract.notna().mean().round(3))
print((e.y//10*10).value_counts().sort_index().to_dict());print(e.sn.value_counts().head(30).to_dict())
e.drop(columns=['tl','para','retr','type','lang']).to_pickle(RAW+'/corpus.pkl')
o=sys.argv[2];os.makedirs(o,exist_ok=True);e['k']=np.arange(len(e))
e[['w','k']].to_parquet(o+'/ids.parquet');N=18
for i in range(N):
    q=e.iloc[i::N];pd.DataFrame(dict(w=q.w,title=q.title,abstract=q.abstract.str[:1600])).to_parquet(f'{o}/corpus-{i:02d}.parquet',compression='zstd')
print(e[e.abstract.isna()].title.sample(40,random_state=3).to_string())
