"""在文字里找词组。正规化：小写、去重音、去所有格、标点变空格。词组最后一个词自动认复数；* 表示后面随便。"""
import json,os,re,unicodedata
_S=re.compile(r"['’`]s\b");_W=re.compile(r'[^\W_]+')
def words(s):
    s=s.lower()
    if not s.isascii():s=''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))
    return _W.findall(_S.sub('',s))
def plural(w):return (w+'s',w+'es',w[:-1]+'ies' if w[-1]=='y' else w+'s')
class Finder:
    def __init__(s,lists):
        s.first={};s.pl={};s.wild={};s.memo={}
        for i,ph in enumerate(lists):
            for p in ph:
                w=p.lower().split();star=w[-1].endswith('*');w[-1]=w[-1].rstrip('*')
                if len(w)==1:
                    if star:s.wild.setdefault(w[0][:4],[]).append((w[0],i))
                    else:
                        for v in(w[0],*plural(w[0])):s.first.setdefault(v,[]).append((1,None,None,False,i))
                else:s.pl[w[-1]]=plural(w[-1]);s.first.setdefault(w[0],[]).append((len(w),tuple(w[1:-1]),w[-1],star,i))
    def cand(s,t):
        c=list(s.first.get(t,()))
        for p,i in s.wild.get(t[:4],()):
            if t.startswith(p):c.append((1,None,None,False,i))
        if len(s.memo)<400000:s.memo[t]=c
        return c
    def find(s,w):
        out=set();m=s.memo;n=len(w)
        for k,t in enumerate(w):
            c=m.get(t)
            if c is None:c=s.cand(t)
            for L,mid,last,star,i in c:
                if L==1:out.add(i)
                elif i not in out and k+L<=n:
                    z=w[k+L-1]
                    if (z.startswith(last) if star else (z==last or z in s.pl[last])) and tuple(w[k+1:k+L-1])==mid:out.add(i)
        return out
HERE=os.path.dirname(os.path.abspath(__file__))
def load():
    d=json.load(open(HERE+'/../../data/cities.json',encoding='utf8'));c=[r['ph'] for r in d['c']]
    x=[l.split('|') for l in open(HERE+'/ciwai.txt',encoding='utf8').read().split('\n') if l.strip()]
    return [r['n'] for r in d['c']]+['+'+a[0] for a in x],c+[[q.strip() for q in a[1].split(';')] for a in x]
