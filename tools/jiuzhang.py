"""旧账一页的历史数据。用法：jiuzhang.py <Rdatasets/csv 目录> → assets/d-jiuzhang.js"""
import csv,json,sys,os,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=sys.argv[1]
rd=lambda f:list(csv.DictReader(open(f'{D}/{f}.csv')));n=lambda x,k=3:round(float(x),k)
o={}
o['nanying']=[[int(r['Year']),int(r['Males']),int(r['Females'])] for r in rd('HistData/Arbuthnot')]
st=collections.OrderedDict()
for r in rd('HistData/Snow.streets'):st.setdefault(r['street'],[]).append([n(r['x'],2),n(r['y'],2)])
o['shuibeng']=dict(d=[[n(r['x'],2),n(r['y'],2)] for r in rd('HistData/Snow.deaths')],p=[[r['label'],n(r['x'],2),n(r['y'],2)] for r in rd('HistData/Snow.pumps')],s=list(st.values()))
o['meigui']=[[r['Date'][:7],int(r['Army']),n(r['Disease.rate'],1),n(r['Wounds.rate'],1),n(r['Other.rate'],1)] for r in rd('HistData/Nightingale')]
o['dongzheng']=dict(t=[[n(r['long'],1),n(r['lat'],1),int(r['survivors']),r['direction'],int(r['group'])] for r in rd('HistData/Minard.troops')],w=[[n(r['long'],1),int(r['temp']),r['date']] for r in rd('HistData/Minard.temp')],c=[[n(r['long'],1),n(r['lat'],1),r['city']] for r in rd('HistData/Minard.cities')])
o['guangsu']=[[int(r['Expt']),int(r['Speed'])] for r in rd('datasets/morley')]
o['shengao']=[[n(r['parent'],1),n(r['child'],1)] for r in rd('HistData/Galton')]
o['ma']=[[r['corp'],int(r['year']),int(r['y'])] for r in rd('pscl/prussian')]
o['yumi']=[[n(r['cross']),n(r['self'])] for r in rd('HistData/ZeaMays')]
sp={'setosa':0,'versicolor':1,'virginica':2}
o['yuanwei']=[[n(r['Sepal.Length'],1),n(r['Sepal.Width'],1),n(r['Petal.Length'],1),n(r['Petal.Width'],1),sp[r['Species']]] for r in rd('datasets/iris')]
o['chouqian']=[int(r['Rank']) for r in rd('vcdExtra/Draft1970')]
b=collections.defaultdict(dict)
for r in rd('datasets/UCBAdmissions'):b[r['Dept']][r['Gender'][0]+r['Admit'][0]]=int(r['Freq'])
o['luqu']=[[k,v['MA'],v['MR'],v['FA'],v['FR']] for k,v in sorted(b.items())]
o['jiqiu']=[[r['name'],int(r['r']),n(r['p'],3)] for r in rd('pscl/EfronMorris')]
o['oxing']=[[int(r['Temperature']),int(r['Total'])] for r in rd('DAAG/orings')]
k=collections.OrderedDict()
for r in rd('quartets/datasaurus_dozen'):k.setdefault(r['dataset'],[]).append([n(r['x'],2),n(r['y'],2)])
o['konglong']=k
s='window.JZ='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'\n';open(R+'/assets/d-jiuzhang.js','w').write(s);print(len(s)//1024,'KB',{a:len(b) for a,b in o.items()},list(k))
