/* 各页公用：画布、提示、取数、随机数、常用的统计函数 */
'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const INK='#16243a',INK2='#4a5870',INK3='#7f8a9c',RED='#d8412f',BLUE='#2456a6',GOLD='#e2a100',GREEN='#1c8a5e',PAPER='#fcfdfd',L1='rgba(228,84,44,.115)',L5='rgba(228,84,44,.26)';
const NUM='Ke,"Noto Sans SC",sans-serif',DIS='Dou,"Noto Sans SC",sans-serif',TXT='"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif';
const el=(t,a={},...c)=>{const e=document.createElement(t);for(const k in a)k=='class'?e.className=a[k]:k.startsWith('on')?e.addEventListener(k.slice(2),a[k]):a[k]!=null&&a[k]!==false&&e.setAttribute(k,a[k]===true?'':a[k]);e.append(...c.flat().filter(x=>x!=null));return e};
const fill=(e,...c)=>e.replaceChildren(...c.flat().filter(x=>x!=null));
const fmt=n=>Math.round(n).toLocaleString('en-US');
const wan=n=>n>=1e8?(n/1e8).toFixed(n>=1e9?0:1).replace(/\.0$/,'')+' 亿':n>=1e4?(n/1e4).toFixed(n>=1e6?0:1).replace(/\.0$/,'')+' 万':fmt(n);
const clamp=(x,a,b)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t;
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* 画布：按屏幕像素比开，尺寸变了就重画 */
function board(cv,draw){const g=cv.getContext('2d'),o={g,w:0,h:0,r:1,paint(){if(o.w){g.setTransform(o.r,0,0,o.r,0,0);g.clearRect(0,0,o.w,o.h);draw(g,o.w,o.h,o)}}};
 const fit=()=>{const b=cv.getBoundingClientRect(),r=Math.min(3,devicePixelRatio||1);if(!b.width)return;if(b.width!=o.w||b.height!=o.h||r!=o.r){o.w=b.width;o.h=b.height;o.r=r;cv.width=Math.round(b.width*r);cv.height=Math.round(b.height*r)}o.paint()};
 new ResizeObserver(fit).observe(cv);fit();return o}
/* 坐标纸：s=小格边长 */
function mm(g,x0,y0,x1,y1,s=10){for(const[k,c]of[[s,L1],[s*5,L5]]){g.fillStyle=c;for(let x=x0;x<=x1+.1;x+=k)g.fillRect(Math.round(x),y0,1,y1-y0);for(let y=y1;y>=y0-.1;y-=k)g.fillRect(x0,Math.round(y),x1-x0,1)}}
const tipEl=()=>$('#tip')||document.body.appendChild(el('div',{id:'tip'}));
function tip(e,h){const t=tipEl();if(!h){t.className='';return}t.innerHTML=h;t.className='on';const b=t.getBoundingClientRect(),x=e.clientX,y=e.clientY;t.style.left=clamp(x+14,6,innerWidth-b.width-6)+'px';t.style.top=(y+18+b.height>innerHeight?y-b.height-12:y+18)+'px'}
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* 压过的数据：base64(deflate) → 数组 */
const b64=s=>{const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u};
const inflate=async s=>new Uint8Array(await new Response(new Blob([b64(s)]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());
const script=src=>new Promise((ok,no)=>document.head.append(el('script',{src,onload:ok,onerror:no})));
/* 随机 */
function rng(a){let s=a>>>0;const u=()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 let z=null;u.norm=()=>{if(z!=null){const q=z;z=null;return q}let a,b,r;do{a=u()*2-1;b=u()*2-1;r=a*a+b*b}while(r>=1||!r);r=Math.sqrt(-2*Math.log(r)/r);z=b*r;return a*r};
 u.exp=()=>-Math.log(1-u());u.int=n=>Math.floor(u()*n);
 u.gamma=k=>{if(k<1)return u.gamma(k+1)*Math.pow(u(),1/k);const d=k-1/3,c=1/Math.sqrt(9*d);for(;;){let x,v;do{x=u.norm();v=1+c*x}while(v<=0);v=v*v*v;const q=u();if(Math.log(q)<.5*x*x+d-d*v+d*Math.log(v))return d*v}};
 u.pois=l=>{if(l>40)return Math.max(0,Math.round(l+Math.sqrt(l)*u.norm()));const L=Math.exp(-l);let k=0,p=1;do{k++;p*=u()}while(p>L);return k-1};
 u.shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=u.int(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};return u}
const RND=rng(Date.now()%1e9);
/* 分布函数 */
const lgam=x=>{const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,.001208650973866179,-5.395239384953e-6];let y=x,t=x+5.5;t-=(x+.5)*Math.log(t);let s=1.000000000190015;for(let i=0;i<6;i++)s+=c[i]/++y;return-t+Math.log(2.5066282746310005*s/x)};
const phi=z=>Math.exp(-z*z/2)/2.5066282746310002;
const Phi=z=>{const t=1/(1+.2316419*Math.abs(z)),d=.3989422804014327*Math.exp(-z*z/2)*t*(.31938153+t*(-.356563782+t*(1.781477937+t*(-1.821255978+t*1.330274429))));return z>0?1-d:d};
const Phinv=p=>{const a=[-39.69683028665376,220.9460984245205,-275.9285104469687,138.357751867269,-30.66479806614716,2.506628277459239],b=[-54.47609879822406,161.5858368580409,-155.6989798598866,66.80131188771972,-13.28068155288572],c=[-.007784894002430293,-.3223964580411365,-2.400758277161838,-2.549732539343734,4.374664141464968,2.938163982698783],d=[.007784695709041462,.3224671290700398,2.445134137142996,3.754408661907416];
 if(p<=0)return-Infinity;if(p>=1)return Infinity;let q;if(p<.02425){q=Math.sqrt(-2*Math.log(p));return(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)}if(p>1-.02425)return-Phinv(1-p);q=p-.5;const r=q*q;return(((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q/(((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)};
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length,sd=(a,m=mean(a))=>Math.sqrt(a.reduce((s,x)=>s+(x-m)**2,0)/(a.length-1));
const cor=(x,y)=>{const a=mean(x),b=mean(y);let p=0,q=0,r=0;for(let i=0;i<x.length;i++){const u=x[i]-a,v=y[i]-b;p+=u*v;q+=u*u;r+=v*v}return p/Math.sqrt(q*r)};
/* 单选按钮组 */
function seg(box,items,val,on){box.classList.add('seg');box.setAttribute('role','group');box.replaceChildren(...items.map(([k,t])=>el('button',{type:'button','aria-pressed':String(k==val),onclick(e){$$('button',box).forEach(b=>b.setAttribute('aria-pressed',String(b==e.currentTarget)));on(k)}},t)))}
/* 网址记住状态 */
const H={get:()=>Object.fromEntries(new URLSearchParams(location.hash.slice(1))),set(o){const p=new URLSearchParams(H.get());for(const k in o)o[k]==null||o[k]===''?p.delete(k):p.set(k,o[k]);history.replaceState(null,'','#'+p)}};
