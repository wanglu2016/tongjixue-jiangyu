"""离线包 → download/tongjixue-jiangyu-site.zip"""
import os,zipfile,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=R+'/download/tongjixue-jiangyu-site.zip';os.makedirs(R+'/download',exist_ok=True)
N='统计学疆域图（离线版）\n\n解压到一个文件夹，双击 index.html 就能看，不用联网。\n请用较新的 Chrome、Edge、Safari 或 Firefox。\n在线版：https://wanglu2016.github.io/tongjixue-jiangyu/\n'
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    z.writestr('使用说明.txt',N.encode('utf-8-sig'))
    for f in sorted(glob.glob(R+'/*.html'))+[R+'/README.md',R+'/LICENSE']+[os.path.join(d,x) for d,_,s in os.walk(R+'/assets') for x in sorted(s)]+[R+'/data/bingqi.csv']:z.write(f,os.path.relpath(f,R))
print(os.path.getsize(O)/1e6,'MB')
