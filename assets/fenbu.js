'use strict';(()=>{
const R=RND,E=Math.exp,L=Math.log,G=lgam,ch=(n,k)=>E(G(n+1)-G(k+1)-G(n-k+1)),lb=(a,b)=>G(a)+G(b)-G(a+b);
const N=(n,f)=>Array.from({length:n},f),S=a=>a.reduce((x,y)=>x+y,0),bn=(n,p)=>{let k=0;for(let i=0;i<n;i++)k+=R()<p;return k},ge=p=>Math.floor(L(1-R())/L(1-p));
/* 分布：名、位置、参数[名,小,大,步,初值]、画图范围、公式、抽样、说明 */
const D={
hyper:{n:'超几何',x:9,y:9,d:1,p:[['红球',5,40,1,14],['全部',45,100,1,50],['抽几个',5,20,1,10]],r:p=>[0,p[2]],f:(k,[K,M,n])=>k>K||n-k>M-K?0:ch(K,k)*ch(M-K,n-k)/ch(M,n),s:([K,M,n])=>{let k=0;for(let i=0;i<n;i++)if(R()<(K-k)/(M-i))k++;return k},t:'一袋球里有红有白，抽出来不放回，抽到几个红的？费希尔精确检验、抽样检验都靠它。'},
bern:{n:'伯努利',x:9,y:33,d:1,p:[['机会',.05,.95,.01,.35]],r:()=>[0,1],f:(k,[p])=>k?p:1-p,s:([p])=>+(R()<p),t:'一次抛硬币，成或者不成。最小的随机，别的都是从它搭起来的。'},
binom:{n:'二项',x:27,y:20,d:1,p:[['次数',1,60,1,12],['机会',.02,.98,.01,.35]],r:p=>[0,p[0]],f:(k,[n,p])=>ch(n,k)*p**k*(1-p)**(n-k),s:([n,p])=>bn(n,p),t:'同样的事做许多次，成了几次。民意调查、合格率、投篮，都是它。'},
geom:{n:'几何',x:9,y:58,d:1,p:[['机会',.05,.9,.01,.25]],r:([p])=>[0,Math.min(40,Math.ceil(4/p))],f:(k,[p])=>p*(1-p)**k,s:([p])=>ge(p),t:'成功以前要失败几次？它没有记性：已经输了十把，下一把的机会还是老样子。'},
nb:{n:'负二项',x:27,y:49,d:1,p:[['第几次成',1,20,1,4],['机会',.1,.9,.01,.45]],r:([r,p])=>[0,Math.ceil(r*(1-p)/p+4*Math.sqrt(r*(1-p))/p)+1],f:(k,[r,p])=>E(G(k+r)-G(k+1)-G(r)+r*L(p)+k*L(1-p)),s:([r,p])=>R.pois(R.gamma(r)*(1-p)/p),t:'比泊松散得更开的计数。事故、寄生虫、基因片段，数目总有几个大得离谱。'},
pois:{n:'泊松',x:45,y:9,d:1,p:[['平均几次',.3,30,.1,4]],r:([l])=>[0,Math.ceil(l+4*Math.sqrt(l))+1],f:(k,[l])=>E(k*L(l)-l-G(k+1)),s:([l])=>R.pois(l),t:'稀罕事在一段时间里发生几次。马踢死人、来电话、进球。'},
unif:{n:'均匀',x:27,y:78,p:[['从',-2,0,.1,0],['到',.5,3,.1,1]],r:([a,b])=>[a-.4,b+.4],f:(x,[a,b])=>x>=a&&x<=b?1/(b-a):0,s:([a,b])=>a+(b-a)*R(),t:'哪里都一样。计算机里别的随机数，全是从它变出来的。'},
tri:{n:'三角',x:43,y:93,p:[['一半的宽',.5,2,.1,1]],r:([c])=>[-.3,2*c+.3],f:(x,[c])=>x<0||x>2*c?0:(x<c?x:2*c-x)/c/c,s:([c])=>c*(R()+R()),t:'两颗骰子的点数就是它的样子：七最多，二和十二最少。'},
arc:{n:'反正弦',x:9,y:93,p:[],r:()=>[-.03,1.03],f:x=>x<=0||x>=1?0:1/(Math.PI*Math.sqrt(x*(1-x))),s:()=>Math.sin(Math.PI*R()/2)**2,t:'两个人抛硬币赌一整夜，谁领先的时间多？多半不是各一半，而是一个人从头领先到尾。'},
norm:{n:'正态',x:54,y:38,p:[['中心',-2,2,.1,0],['宽窄',.3,3,.1,1]],r:([m,s])=>[m-4*s,m+4*s],f:(x,[m,s])=>phi((x-m)/s)/s,s:([m,s])=>m+s*R.norm(),t:'许多小偶然加在一起，最后都走到这里。所以它在这张图的正中间，四面八方都有路进来。'},
exp:{n:'指数',x:46,y:66,p:[['平均多久',.3,3,.1,1]],r:([m])=>[-.1*m,6*m],f:(x,[m])=>x<0?0:E(-x/m)/m,s:([m])=>m*R.exp(),t:'下一次要等多久？等了多久都不算数，从现在重新等起。'},
gamma:{n:'伽马',x:64,y:62,p:[['个数',.5,15,.5,4],['每个多久',.3,2,.1,1]],r:([k,m])=>[0,m*(k+4.5*Math.sqrt(k))],f:(x,[k,m])=>x<=0?0:E((k-1)*L(x/m)-x/m-G(k))/m,s:([k,m])=>m*R.gamma(k),t:'等到第四次要多久。雨量、理赔的总额常借它来画。'},
chi:{n:'卡方',x:78,y:46,p:[['自由度',1,20,1,4]],r:([k])=>[0,k+5*Math.sqrt(2*k)],f:(x,[k])=>x<=0?0:E((k/2-1)*L(x)-x/2-G(k/2)-k/2*L(2)),s:([k])=>2*R.gamma(k/2),t:'误差平方加起来有多大。看理论和数据合不合，就问它。'},
F:{n:'F',x:93,y:37,p:[['上头',1,20,1,4],['下头',3,40,1,10]],r:()=>[0,6],f:(x,[a,b])=>x<=0?0:E(a/2*L(a/b)+(a/2-1)*L(x)-(a+b)/2*L(1+a*x/b)-lb(a/2,b/2)),s:([a,b])=>R.gamma(a/2)/a/(R.gamma(b/2)/b),t:'两份波动谁大谁小，差了几倍。方差分析的裁判。'},
beta:{n:'贝塔',x:45,y:52-13,hid:0,p:[['甲',.5,12,.5,2],['乙',.5,12,.5,4]],r:()=>[-.03,1.03],f:(x,[a,b])=>x<=0||x>=1?0:E((a-1)*L(x)+(b-1)*L(1-x)-lb(a,b)),s:([a,b])=>{const u=R.gamma(a);return u/(u+R.gamma(b))},t:'零到一之间的一个比例，你有多少把握。贝叶斯派拿它来装“这枚硬币有多偏”。'},
t:{n:'t',x:74,y:22,p:[['自由度',1,40,1,3]],r:()=>[-6,6],f:(x,[v])=>E(G((v+1)/2)-G(v/2)-.5*L(v*Math.PI)-(v+1)/2*L(1+x*x/v)),s:([v])=>R.norm()/Math.sqrt(2*R.gamma(v/2)/v),t:'只有四个样本，平均数的误差该照什么算？戈塞特在啤酒厂里手工抽了七百五十次签，猜出了它。'},
cau:{n:'柯西',x:90,y:9,p:[['宽窄',.3,3,.1,1]],r:([s])=>[-9*s,9*s],f:(x,[s])=>1/(Math.PI*s*(1+x*x/s/s)),s:([s])=>s*Math.tan(Math.PI*(R()-.5)),t:'没有平均数的分布。尾巴太厚，总有一个大得把前面的都淹掉。'},
logn:{n:'对数正态',x:62,y:9,p:[['散开',.2,1.4,.05,.6]],r:([s])=>[0,E(3.2*s)],f:(x,[s])=>x<=0?0:phi(L(x)/s)/s/x,s:([s])=>E(s*R.norm()),t:'小偶然不是相加，是相乘。工资、药在血里的浓度、城市的大小。'},
weib:{n:'韦布尔',x:80,y:74,p:[['越用越坏',.6,6,.1,2.5]],r:([k])=>[0,k<1?6:3.2],f:(x,[k])=>x<=0?0:k*x**(k-1)*E(-(x**k)),s:([k])=>R.exp()**(1/k),t:'零件的寿命。旋钮大于一是越用越坏，小于一是熬过新的就好了，正好一就是指数。'},
gum:{n:'耿贝尔',x:93,y:62,p:[],r:()=>[-3,8],f:x=>E(-x-E(-x)),s:()=>-L(R.exp()),t:'一年里最大的一场洪水、最高的一次气温。堤坝照它来修。'},
par:{n:'帕累托',x:64,y:90,p:[['尾巴',1,5,.1,2]],r:()=>[.8,8],f:(x,[a])=>x<1?0:a/x**(a+1),s:([a])=>E(R.exp()/a),t:'少数的几个拿走大半。财富、城市、战争的死亡。'},
lap:{n:'拉普拉斯',x:46,y:81,p:[['宽窄',.3,2,.1,1]],r:([b])=>[-6*b,6*b],f:(x,[b])=>E(-Math.abs(x)/b)/2/b,s:([b])=>b*(R.exp()-R.exp()),t:'中间一个尖，两边是指数。LASSO 的先验、差分隐私里掺的噪声。'},
logi:{n:'逻辑斯谛',x:93,y:87,p:[],r:()=>[-8,8],f:x=>E(-x)/(1+E(-x))**2,s:()=>{const u=R();return L(u/(1-u))},t:'像正态，尾巴厚一点。逻辑斯谛回归的那条 S 形，是它累起来的样子。'},
ray:{n:'瑞利',x:80,y:93,p:[['宽窄',.5,2,.1,1]],r:([s])=>[0,4.5*s],f:(x,[s])=>x<=0?0:x/s/s*E(-x*x/2/s/s),s:([s])=>s*Math.sqrt(2*R.exp()),t:'打靶时子弹离靶心多远。海浪的高低也像它。'}};
D.beta.x=36;D.beta.y=64;D.unif.y=80;D.unif.x=25;D.exp.x=48;D.lap.x=47;D.lap.y=83;D.tri.x=36;D.tri.y=94;D.arc.y=90;D.par.x=64;
/* 路：从、到、一句话、类、源参数、目标参数、取样、怎样变 */
const Z=()=>R.norm(),W=[
['bern','binom','做十次，数成了几次','加',[.35],[10,.35],()=>N(10,()=>+(R()<.35)),S],
['bern','arc','抛四百次，正面记加一，反面减一，看大于零的时间占几成','变',[.5],[],()=>N(400,()=>+(R()<.5)),a=>{let s=0,c=0;for(const v of a){const o=s;s+=v?1:-1;if(s>0||(s==0&&o>0))c++}return c/400}],
['hyper','binom','袋子大到一万个球，放不放回都一样','限',[3500,10000,10],[10,.35],()=>[D.hyper.s([3500,10000,10])],a=>a[0]],
['binom','pois','做二百次，每次机会只有百分之二','限',[200,.02],[4],()=>[bn(200,.02)],a=>a[0]],
['binom','norm','做一百次，减去平均，除以宽窄','限',[100,.5],[0,1],()=>[bn(100,.5)],a=>(a[0]-50+R()-.5)/5],
['pois','norm','平均六十次，减去平均，除以宽窄','限',[60],[0,1],()=>[(()=>{let s=0;for(let i=0;i<4;i++)s+=R.pois(15);return s})()],a=>(a[0]-60+R()-.5)/Math.sqrt(60)],
['geom','nb','连着等四回，失败的次数加起来','加',[.45],[4,.45],()=>N(4,()=>ge(.45)),S],
['geom','exp','机会小到百分之二，拿平均要等的次数当一个单位','限',[.02],[1],()=>[ge(.02)],a=>(a[0]+R())*.02],
['nb','pois','第四百次才成，每次几乎必成','限',[400,.99],[4.04],()=>[R.pois(R.gamma(400)*.01/.99)],a=>a[0]],
['unif','tri','两个相加','加',[0,1],[1],()=>N(2,R),S],
['unif','norm','十二个相加，减六','加',[0,1],[0,1],()=>N(12,R),a=>S(a)-6],
['unif','exp','取对数，添个负号','变',[0,1],[1],()=>[R()],a=>-L(a[0])],
['unif','beta','五个里挑第二小的','变',[0,1],[2,4],()=>N(5,R),a=>[...a].sort((x,y)=>x-y)[1]],
['unif','arc','转成角度，取正弦，平方','变',[0,1],[],()=>[R()],a=>Math.sin(Math.PI*a[0]/2)**2],
['exp','gamma','连着等四次，时间加起来','加',[1],[4,1],()=>N(4,R.exp),S],
['exp','lap','两个相减','变',[1],[1],()=>N(2,R.exp),a=>a[0]-a[1]],
['exp','weib','开 2.5 次方','变',[1],[2.5],()=>[R.exp()],a=>a[0]**.4],
['exp','par','除以二，取指数','变',[1],[2],()=>[R.exp()],a=>E(a[0]/2)],
['exp','gum','两百个里挑最大的，减去 ln 200','限',[1],[],()=>N(200,R.exp),a=>Math.max(...a)-L(200)],
['exp','pois','每次平均等四分之一个钟头，一个钟头里来几次','变',[.25],[4],()=>{const a=[];let s=0;while(s<1){const v=R.exp()/4;s+=v;a.push(v)}return a},a=>a.length-1],
['gamma','nb','先抽一个快慢，再照这个快慢去数','混',[3,4/3],[3,3/7],()=>[R.gamma(3)*4/3],a=>R.pois(a[0])],
['gamma','beta','两个，前一个占两个之和的几成','变',[2,1],[2,4],()=>[R.gamma(2),R.gamma(4)],a=>a[0]/(a[0]+a[1])],
['gamma','norm','等第六十次，减去平均，除以宽窄','限',[60,1],[0,1],()=>[R.gamma(60)],a=>(a[0]-60)/Math.sqrt(60)],
['norm','chi','四个，各自平方，加起来','变',[0,1],[4],()=>N(4,Z),a=>S(a.map(v=>v*v))],
['norm','logn','乘 0.6，取指数','变',[0,1],[.6],()=>[Z()],a=>E(.6*a[0])],
['norm','t','四个数的平均，除以它们自己估出来的误差','变',[0,1],[3],()=>N(4,Z),a=>mean(a)/(sd(a)/2)],
['norm','cau','两个相除','变',[0,1],[1],()=>N(2,Z),a=>a[0]/a[1]],
['norm','ray','横偏一点竖偏一点，离靶心多远','变',[0,1],[1],()=>N(2,Z),a=>Math.hypot(...a)],
['chi','F','两个各除以自由度，再相除','变',[4],[4,10],()=>[2*R.gamma(2),2*R.gamma(5)],a=>a[0]/4/(a[1]/10)],
['chi','exp','自由度是二，减半，正好就是它','特',[2],[1],()=>[2*R.gamma(1)],a=>a[0]/2],
['t','norm','自由度到一百，就分不出来了','限',[100],[0,1],()=>[D.t.s([100])],a=>a[0]],
['t','cau','自由度只剩一，正好就是它','特',[1],[1],()=>[D.t.s([1])],a=>a[0]],
['t','F','平方','变',[5],[1,5],()=>[D.t.s([5])],a=>a[0]**2],
['cau','cau','一百个取平均，还是它自己，一点没变准','加',[1],[1],()=>N(100,()=>D.cau.s([1])),mean],
['weib','gum','取对数，乘负 2.5','变',[2.5],[],()=>[D.weib.s([2.5])],a=>-2.5*L(a[0])],
['weib','ray','越用越坏的程度是二，乘 √2，正好就是它','特',[2],[1],()=>[D.weib.s([2])],a=>a[0]*Math.SQRT2],
['gum','logi','两个相减','变',[],[],()=>N(2,D.gum.s),a=>a[0]-a[1]],
['unif','logi','除以一减它自己，取对数','变',[0,1],[],()=>[R()],a=>L(a[0]/(1-a[0]))],
['beta','arc','两个旋钮都拧到二分之一，正好就是它','特',[.5,.5],[],()=>[D.beta.s([.5,.5])],a=>a[0]],
['unif','logn','四十个略多略少的倍数连乘','加',[.8,1.2],[.6],()=>N(40,()=>.8+.4*R()),a=>E((S(a.map(L))+40*.00676)/(.1163*Math.sqrt(40))*.6)]];
const KC={加:BLUE,变:INK2,限:RED,特:GREEN,混:GOLD},KN={加:'加起来',变:'变个样',限:'推到极处',特:'本来就是',混:'掺着来'},ks=Object.keys(D);
window.FB={D,W};let node='norm',road=-1,hov=null,P=null,par={};
/* 地图 */
const mc=$('#map'),M=board(mc,(g,w,h)=>{mm(g,0,0,w,h);const X=n=>w*(.03+.94*D[n].x/100),Y=n=>h*(.05+.9*D[n].y/100),bw=92,bh=60;
 const cur=hov&&hov.n||node,act=e=>e[0]==cur||e[1]==cur;
 W.forEach((e,i)=>{if(e[0]==e[1]){const x=X(e[0])+bw/2-8,y=Y(e[0])-bh/2-2;g.strokeStyle=KC[e[3]];g.lineWidth=i==road?4:1.6;g.globalAlpha=i==road||act(e)?1:.35;g.beginPath();g.arc(x,y,13,2.4,6.9);g.stroke();g.globalAlpha=1;e.q=[x+6,y-13];return}
  const x0=X(e[0]),y0=Y(e[0]),x1=X(e[1]),y1=Y(e[1]),dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy),k=.12,mx=(x0+x1)/2-dy*k,my=(y0+y1)/2+dx*k,on=i==road||hov&&hov.e==i;g.globalAlpha=on||act(e)?1:.28;g.strokeStyle=g.fillStyle=KC[e[3]];g.lineWidth=on?4:1.6;
  let t=1;for(let u=1;u>.4;u-=.01){const x=(1-u)**2*x0+2*u*(1-u)*mx+u*u*x1,y=(1-u)**2*y0+2*u*(1-u)*my+u*u*y1;if(Math.abs(x-x1)>bw/2+5||Math.abs(y-y1)>bh/2+5){t=u;break}}
  const q=u=>[(1-u)**2*x0+2*u*(1-u)*mx+u*u*x1,(1-u)**2*y0+2*u*(1-u)*my+u*u*y1],[ax,ay]=q(t),[bx,by]=q(t-.03),a=Math.atan2(ay-by,ax-bx);g.beginPath();for(let u=0;u<=t-.01;u+=.02){const p=q(u);u?g.lineTo(...p):g.moveTo(...p)}g.stroke();const z=on?13:9;g.beginPath();g.moveTo(ax,ay);g.lineTo(ax-z*Math.cos(a-.42),ay-z*Math.sin(a-.42));g.lineTo(ax-z*Math.cos(a+.42),ay-z*Math.sin(a+.42));g.fill();e.q=q(.5);e.c=[x0,y0,mx,my,x1,y1];g.globalAlpha=1});
 for(const k of ks){const d=D[k],x=X(k)-bw/2,y=Y(k)-bh/2,on=k==node,p=d.p.map(v=>v[4]),r=d.r(p);g.fillStyle=PAPER;g.fillRect(x,y,bw,bh);let m=0,v=[];if(d.d){for(let i=r[0];i<=r[1];i++)v.push(d.f(i,p))}else for(let i=0;i<=60;i++)v.push(Math.min(d.f(r[0]+(r[1]-r[0])*i/60,p),k=='arc'?2.6:9));m=Math.max(...v);g.fillStyle=on?RED:BLUE;const y1=y+bh-19,hh=bh-25;
  if(d.d){const s=bw/(v.length+1);v.forEach((q,i)=>g.fillRect(x+s*(i+.5)+s*.12,y1-q/m*hh,Math.max(1.2,s*.76),q/m*hh))}else{g.beginPath();g.moveTo(x+4,y1);v.forEach((q,i)=>g.lineTo(x+4+(bw-8)*i/60,y1-q/m*hh));g.lineTo(x+bw-4,y1);g.fill()}
  g.strokeStyle=on?RED:INK;g.lineWidth=on?2.5:hov&&hov.n==k?2:1.1;g.strokeRect(x,y,bw,bh);g.font='14px '+DIS;g.textAlign='center';g.fillStyle=on?RED:INK;g.fillText(d.n,X(k),y+bh-5);d.b=[x,y,bw,bh]}
 g.textAlign='left';let lx=14;for(const k in KC){g.fillStyle=KC[k];g.fillRect(lx,h-18,20,3);g.font='13px '+TXT;g.fillStyle=INK2;g.fillText(KN[k],lx+26,h-12);lx+=102}});
const ctr=()=>{const m=$('#mapbox');if(m.scrollWidth>m.clientWidth)m.scrollTo({left:M.w*(.03+.94*D[node].x/100)-m.clientWidth/2,behavior:'smooth'})};const hit=e=>{const b=mc.getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;for(const k of ks){const q=D[k].b;if(q&&x>q[0]&&x<q[0]+q[2]&&y>q[1]&&y<q[1]+q[3])return{n:k}}let best=null,bd=11;W.forEach((w,i)=>{if(w.c){const c=w.c;for(let u=.08;u<.95;u+=.03){const d=Math.hypot((1-u)**2*c[0]+2*u*(1-u)*c[2]+u*u*c[4]-x,(1-u)**2*c[1]+2*u*(1-u)*c[3]+u*u*c[5]-y);if(d<bd){bd=d;best={e:i}}}}else if(w.q&&Math.hypot(w.q[0]-6-x,w.q[1]+13-y)<18)best={e:i}});return best};
mc.onpointermove=e=>{const h=hit(e);if(JSON.stringify(h)!=JSON.stringify(hov)){hov=h;M.paint()}h?tip(e,h.n?`<b>${D[h.n].n}</b><br>${D[h.n].t.split('。')[0]}。`:`${D[W[h.e][0]].n} → ${D[W[h.e][1]].n}<br>${W[h.e][2]}`):tip()};mc.onpointerleave=()=>{hov=null;M.paint();tip()};mc.onclick=e=>{const h=hit(e);if(!h)return;tip();h.n?show(h.n):go(h.e);$('#stage').scrollIntoView({behavior:still?'auto':'smooth',block:'nearest'})};
/* 台面 */
let T=null,raf=0;
function fig(g,b,k,p,a,hot,ttl){const d=D[k],[x0,y0,x1,y1]=b,r=d.r(p),lo=d.d?r[0]-.6:r[0],hi=d.d?r[1]+.6:r[1],X=x=>x0+(x-lo)/(hi-lo)*(x1-x0),nb=d.d?0:Math.max(24,Math.min(60,Math.round((x1-x0)/9))),bwv=d.d?1:(hi-lo)/nb;let v=[],m=0;if(d.d)for(let i=r[0];i<=r[1];i++){const q=d.f(i,p);v.push(q);m=Math.max(m,q)}else for(let i=0;i<=240;i++){const q=d.f(lo+(hi-lo)*i/240,p);v.push(q)}if(!d.d)m=k=='arc'||k=='beta'&&p[0]<1?3.2:Math.max(...v.filter(isFinite));
 mm(g,x0,y0,x1,y1);const Y=q=>y1-q/(m*1.18)*(y1-y0);
 if(a&&a.n){const H=a.h,n=a.n;g.fillStyle='rgba(36,86,166,.62)';for(const q in H){const c=d.d?+q:lo+(+q+.5)*bwv,dn=H[q]/n/bwv;if(c<lo||c>hi)continue;const u=X(c-bwv/2),w_=X(c+bwv/2);g.fillRect(u+(d.d?(w_-u)*.14:.4),Math.max(y0,Y(dn)),(w_-u)*(d.d?.72:1)-.8,y1-Math.max(y0,Y(dn)))}}
 g.strokeStyle=RED;g.lineWidth=2.6;if(d.d)v.forEach((q,i)=>{const c=r[0]+i;g.beginPath();g.moveTo(X(c-.44),Y(q));g.lineTo(X(c+.44),Y(q));g.stroke()});else{g.beginPath();v.forEach((q,i)=>{const x=x0+(x1-x0)*i/240,y=clamp(Y(isFinite(q)?q:9),y0,y1);i?g.lineTo(x,y):g.moveTo(x,y)});g.stroke()}
 g.fillStyle=INK;g.fillRect(x0,y1,x1-x0,1.5);g.font='14px '+NUM;g.textAlign='center';const st=[.1,.2,.5,1,2,5,10,20,50,100,500,1000].find(s=>(hi-lo)/s<=((x1-x0)<300?6:11));for(let t=Math.ceil(lo/st)*st;t<=hi+1e-9;t+=st){g.fillRect(X(t),y1,1.2,5);g.fillText(String(+t.toFixed(2)).replace('-','−'),X(t),y1+20)}
 if(hot)for(const q of hot){if(q>=lo&&q<=hi){g.fillStyle=INK;g.beginPath();g.arc(X(q),y1-7,5,0,7);g.fill()}}g.textAlign='left';g.font='17px '+DIS;g.fillStyle=INK;g.fillText(ttl,x0,y0-10);return{lo,bwv,d:d.d}}
const sv=$('#sv'),B=board(sv,(g,w,h)=>{if(!T)return;const s=w<700;if(T.e==null){fig(g,[s?16:60,38,w-(s?16:60),h-38],node,par[node],T.a,null,'')}else{const e=W[T.e],a=s?[16,36,w-16,h/2-36]:[44,40,w*.42,h-38],b=s?[16,h/2+36,w-16,h-30]:[w*.56,40,w-44,h-38];fig(g,a,e[0],e[4],T.src,T.hot,D[e[0]].n);T.q=fig(g,b,e[1],e[5],T.a,T.res==null?null:[T.res],D[e[1]].n);const x0=s?w/2:a[2]+14,x1=s?w/2:b[0]-16,y0=s?a[3]+24:h/2,y1=s?b[1]-26:h/2;g.strokeStyle=g.fillStyle=KC[e[3]];g.lineWidth=3;if(!s){g.beginPath();g.moveTo(x0,y0);g.lineTo(x1-10,y1);g.stroke();g.beginPath();g.moveTo(x1,y1);g.lineTo(x1-13,y1-7);g.lineTo(x1-13,y1+7);g.fill();g.font='15px '+DIS;g.textAlign='center';g.fillText(KN[e[3]],(x0+x1)/2,y0-14);g.font='14px '+NUM;g.fillStyle=INK2;g.fillText('抽了 '+fmt(T.a.n),(x0+x1)/2,y0+24)}}});
const add=(a,k,p,v)=>{const d=D[k];if(d.d)a.h[v]=(a.h[v]||0)+1;else{const r=d.r(p),w=k==T.k0?T.w0:T.w1,nb=Math.max(24,Math.min(60,Math.round(w/9))),i=Math.floor((v-r[0])/(r[1]-r[0])*nb);a.h[i]=(a.h[i]||0)+1}a.n++};
function roads(){const out=W.map((e,i)=>[e,i]).filter(([e])=>e[0]==node),inn=W.map((e,i)=>[e,i]).filter(([e])=>e[1]==node&&e[0]!=node),b=([e,i],o)=>el('button',{type:'button','aria-pressed':String(i==road),onclick:()=>go(i)},o?`${D[e[1]].n}：${e[2]}`:`${D[e[0]].n}：${e[2]}`);$('#roads').replaceChildren(...(out.length?[el('span',{},'从这里走到'),...out.map(x=>b(x,1))]:[]),el('i',{style:'flex-basis:100%;height:0'}),...(inn.length?[el('span',{},'从哪里走到这里'),...inn.map(x=>b(x,0))]:[]))}
function show(k){node=k;road=-1;cancelAnimationFrame(raf);const d=D[k];par[k]=par[k]||d.p.map(v=>v[4]);T={a:{h:{},n:0},k0:k};const wd=()=>{T.w0=B.w-(B.w<700?32:120)};wd();$('#st').textContent=d.n+'分布';$('#sd').textContent=d.t;const c=$('#sc');c.replaceChildren(...d.p.map((v,i)=>{const o=el('span',{class:'n',style:'min-width:2.6em'},String(par[k][i]));return el('label',{},v[0],el('input',{type:'range',min:v[1],max:v[2],step:v[3],value:par[k][i],'aria-label':v[0],oninput:e=>{par[k][i]=+e.target.value;o.textContent=e.target.value;cancelAnimationFrame(raf);T.a={h:{},n:0};B.paint()}}),o)}),el('button',{class:'btn go',type:'button',onclick(){cancelAnimationFrame(raf);wd();T.a={h:{},n:0};const s=()=>{for(let i=0;i<60;i++)add(T.a,k,par[k],d.s(par[k]));B.paint();if(T.a.n<12000)raf=requestAnimationFrame(s)};s()}},'抽一万二千个'));roads();M.paint();B.paint();ctr();H.set({n:k,e:null})}
function go(i){road=i;const e=W[i];if(node!=e[0]&&node!=e[1])node=e[0];cancelAnimationFrame(raf);T={e:i,a:{h:{},n:0},src:{h:{},n:0},hot:null,res:null,k0:e[0]};const w=B.w,s=w<700;T.w0=s?w-32:w*.42-44;T.w1=s?w-32:w*.44-44;if(e[0]==e[1]){T.w1=T.w0}$('#st').textContent=`${D[e[0]].n} → ${D[e[1]].n}`;$('#sd').textContent=e[2]+'。';$('#sc').replaceChildren(el('button',{class:'btn go',type:'button',onclick:()=>go(i)},'重来'));roads();M.paint();H.set({n:node,e:i});
 let f=0,last=0;const one=()=>{const a=e[6](),v=e[7](a);if(T.src.n<20000)for(const q of a.length>12?a.slice(0,12):a)addS(q);const k=T.k0;T.k0=null;add(T.a,e[1],e[5],v);T.k0=k;return[a,v]},addS=q=>{T.k0=e[0];add(T.src,e[0],e[4],q)};
 const st=t=>{f++;if(f<150&&!still){if(t-last>Math.max(60,520-f*28)){last=t;[T.hot,T.res]=one();if(T.hot.length>12)T.hot=T.hot.slice(0,12)}}else{T.hot=null;T.res=null;const n=Math.min(120,4+(f-150)>>0);for(let j=0;j<Math.max(4,n);j++)one()}B.paint();if(T.a.n<12000)raf=requestAnimationFrame(st)};raf=requestAnimationFrame(st)}
new ResizeObserver(()=>{if(T){T.w0=0||(B.w<700?B.w-32:T.e==null?B.w-120:B.w*.42-44);T.w1=B.w<700?B.w-32:B.w*.44-44}}).observe(sv);
const h=H.get();document.fonts.ready.then(()=>{h.e&&W[+h.e]?(node=h.n||W[+h.e][0],go(+h.e)):show(D[h.n]?h.n:'norm')});
})();
