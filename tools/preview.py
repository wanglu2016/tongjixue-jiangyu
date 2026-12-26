"""给每页截一张图 → assets/preview*.jpg。先在仓库根目录开 python3 -m http.server 8123"""
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J=[('index','index.html#l=g','',60000),('bingqi','bingqi.html','scrollTo(0,150)',1500),('duanya','duanya.html#b=1','scrollTo(0,230)',3500),('shumu','shumu.html','scrollTo(0,190)',1500),('fenbu','fenbu.html#n=norm&e=23','scrollTo(0,330)',9000),('jiuzhang','jiuzhang.html#d=shuibeng','scrollTo(0,170)',1500),('bawo','bawo.html','document.querySelector("#q3").scrollIntoView();scrollBy(0,-70)',1500),('dutu','dutu.html','document.querySelector("#c2").scrollIntoView();scrollBy(0,-90)',1500)]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for k,u,js,w in J:
        g=b.new_page(viewport={'width':1360,'height':850},device_scale_factor=2 if k=='index' else 1.5);g.goto('http://localhost:8123/'+u);g.wait_for_timeout(2500)
        if js:g.evaluate(js)
        if k=='index':
            for _ in range(w//1000):
                g.wait_for_timeout(1000)
                if g.evaluate("window.DT&&DT.L.boot.length>=100"):break
        else:g.wait_for_timeout(w)
        g.screenshot(path='/tmp/p.png');im=Image.open('/tmp/p.png').convert('RGB');im.thumbnail((1600,1000),Image.LANCZOS);im.save(f'{R}/assets/preview{"" if k=="index" else "-"+k}.jpg',quality=88);print(k,im.size);g.close()
    b.close()
