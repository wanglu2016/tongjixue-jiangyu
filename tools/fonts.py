"""按页面实际用字裁剪字体 → assets/fonts/。用法：fonts.py <抖音美好体.ttf> <routed-gothic.ttf> <思源黑体 SubsetOTF/SC 目录>"""
import glob,os,re,subprocess,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=R+'/assets/fonts'
ch=set(map(chr,range(32,127)))|set('　，。、；：？！“”‘’（）《》〈〉…—–·％‰°×÷±≈≤≥≠√∑∏∫∞αβγδεθκλμνπρστφχψωΓΔΘΛΣΦΨΩ←→↑↓▲▼●○■□①②③½¼²³¹₀₁₂₃')
for f in glob.glob(R+'/*.html')+glob.glob(R+'/assets/*.js')+glob.glob(R+'/assets/*.css')+glob.glob(R+'/data/cities/*.txt')+glob.glob(R+'/data/*.txt'):
    ch|=set(re.sub(r'[\x00-\x1f]','',open(f,encoding='utf8').read()))
t=O+'/_用字.txt';open(t,'w',encoding='utf8').write(''.join(sorted(ch)))
A,B,N=sys.argv[1:4]
for src,out,ext in[(A,'dou',['--drop-tables+=GSUB,GPOS,GDEF']),(B,'ke',[]),(N+'/NotoSansSC-Regular.otf','sans-400',[]),(N+'/NotoSansSC-Medium.otf','sans-500',[]),(N+'/NotoSansSC-Bold.otf','sans-700',[])]:
    subprocess.run(['pyftsubset',src,'--text-file='+t,'--flavor=woff2','--layout-features=*','--output-file=%s/%s.woff2'%(O,out)]+ext,check=True);print(out,os.path.getsize(f'{O}/{out}.woff2')//1024,'KB')
os.remove(t)
open(O+'/fonts.css','w').write(''.join('@font-face{font-family:"%s";src:url(%s.woff2) format("woff2");font-weight:%s;font-display:swap}\n'%x for x in[('Dou','dou','400 900'),('Ke','ke','400 900'),('Noto Sans SC','sans-400','400'),('Noto Sans SC','sans-500','500'),('Noto Sans SC','sans-700','700')]))
from fontTools.ttLib import TTFont
for k in('dou','ke'):   # 裁剪过的字体按许可改名
    x=TTFont(f'{O}/{k}.woff2')
    for r in x['name'].names:
        if r.nameID in(1,3,4,6,16):r.string=k.capitalize()
    x.save(f'{O}/{k}.woff2')
c=TTFont(A).getBestCmap();print('美好体缺字',''.join(sorted(x for x in ch if ord(x) not in c and '\u4e00'<=x<='\u9fff')))
