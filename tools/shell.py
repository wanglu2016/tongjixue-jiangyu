"""tools/pages/*.html（正文）套上页头页脚 → 根目录的网页。第一行：<!-- 标题|描述 -->"""
import os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));U='https://wanglu2016.github.io/tongjixue-jiangyu/'
P=[('index','疆域'),('bingqi','兵器'),('duanya','断崖'),('shumu','数目'),('fenbu','分布'),('jiuzhang','旧账'),('bawo','把握'),('dutu','读图')]
for k,n in P:
    f=f'{R}/tools/pages/{k}.html'
    if not os.path.exists(f):print('缺',k);continue
    s=open(f,encoding='utf8').read();m=re.match(r'<!--\s*(.*?)\|(.*?)\s*-->\n',s);t,d=m[1],m[2];s=s[m.end():]
    nav=''.join(f'<a href="{a if a!="index" else "index"}.html"{" aria-current=page" if a==k else ""}>{b}</a>' for a,b in P if os.path.exists(f'{R}/tools/pages/{a}.html'))
    img=f'assets/preview{"" if k=="index" else "-"+k}.jpg'
    foot='' if k=='index' else f'''<footer class="foot"><div class="wrap"><div>《统计学疆域图》。文字和条目由 AI（Claude）编写，数字由程序从公开数据里算出，没有逐条请专家核对。发现错误请<a href="https://github.com/wanglu2016/tongjixue-jiangyu/issues">告诉我们</a>。</div><div>论文目录与摘要统计来自 <a href="https://openalex.org">OpenAlex</a> 全库快照（CC0）。源码、数据与算法见 <a href="https://github.com/wanglu2016/tongjixue-jiangyu">GitHub</a>。</div></div></footer>'''
    h=f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:url" content="{U}{'' if k=='index' else k+'.html'}"><meta property="og:image" content="{U}{img}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/site.css"></head>
<body class="p-{k}"><header class="bar"><a class="name" href="index.html">统计学疆域图</a><nav aria-label="页面">{nav}</nav><a class="src" href="https://github.com/wanglu2016/tongjixue-jiangyu">源码与数据</a></header>
<script src="assets/site.js"></script>
{s}{foot}
</body></html>
'''
    open(f'{R}/{k}.html','w',encoding='utf8').write(h)
print('好了')
