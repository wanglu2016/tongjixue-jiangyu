'use strict';(async()=>{
const NB=9,BZ=320,BW=.049,u32=async s=>new Uint32Array((await inflate(s)).buffer),HZ=await u32(DY.hz),P3=await u32(DY.p3),F=DY.F,T=DY.tot;
$('#t-abs').textContent=fmt(T.abs);$('#t-ci').textContent=fmt(T.ci);$('#t-ok').textContent=fmt(T.ok);
let p3=new Float64Array(201);for(let i=0;i<P3.length;i++)p3[i%201]+=P3[i];
$('#t-p3').textContent=fmt(4559529);
const size=F.map((_,f)=>{let s=0;for(let i=f*NB*BZ;i<(f+1)*NB*BZ;i++)s+=HZ[i];return s});
const S={f:-1,y:9,fill:0},yn=j=>j==9?'全部':1985+5*j+'–'+Math.min(1989+5*j,2026);
const order=F.map((_,i)=>i).filter(i=>size[i]>2500&&i<26).sort((a,b)=>size[b]-size[a]);
$('#fsel').append(el('option',{value:-1},'所有学科'),...order.map(i=>el('option',{value:i},F[i]+'（'+wan(size[i])+'条）')));
const hist=(f,y)=>{const h=new Float64Array(BZ);for(let a=f<0?0:f;a<=(f<0?26:f);a++)for(let j=y==9?0:y;j<=(y==9?8:y);j++){const o=(a*NB+j)*BZ;for(let k=0;k<BZ;k++)h[k]+=HZ[o+k]}return h};
/* 倒推：只用 |z|>1.96，折叠正态混合，EM */
const MU=[...Array(13)].map((_,i)=>i/2),cache={};
function ghost(h,key){if(cache[key])return cache[key];const n=[],x=[];for(let k=0;k<BZ/2;k++){x.push((k+.5)*BW);n.push(h[BZ/2+k]+h[BZ/2-1-k])}
 const s=[];x.forEach((v,i)=>v>1.96&&v<6&&s.push(i));const d=MU.map(m=>x.map(v=>phi(v-m)+phi(v+m))),P=d.map(r=>s.reduce((a,i)=>a+r[i],0)*BW),N=s.reduce((a,i)=>a+n[i],0);let w=MU.map(()=>1/MU.length);
 for(let it=0;it<700;it++){const nw=w.map(()=>0);for(const i of s){let t=0;const r=w.map((q,j)=>{const v=q*d[j][i]/P[j];t+=v;return v});for(let j=0;j<w.length;j++)nw[j]+=r[j]/t*n[i]}w=nw.map(v=>v/N)}
 const out=x.map((_,i)=>w.reduce((a,q,j)=>a+q*N/P[j]*d[j][i],0)*BW);return cache[key]=out}
let cur=null,goal=null,unit=1,uGoal=1,gst=null,ga=0,raf=0;
const cv=$('#cliff'),B=board(cv,paint);
const XR=()=>B.w<700?5:7;
function set(){const h=hist(S.f,S.y);goal=h;gst=S.fill?ghost(h,S.f+'|'+S.y):null;{let a=0,b=0;for(let k=200;k<208;k++){a+=h[k];b+=h[319-k]}S.sh=a/(a+b||1)}
 let m=0;const K=Math.round(XR()/BW);for(let k=160-K;k<160+K;k++)m=Math.max(m,h[k]);if(gst)for(let i=0;i<K;i++)i<40&&(m=Math.max(m,gst[i]*(.5+(S.sh-.5)*i/40)));
 const cw=B.w/(2*K),rows=Math.max(20,(B.h-86)/(cw*.93));uGoal=nice(m/rows);if(!cur||still){cur=Float64Array.from(h);unit=uGoal;ga=S.fill}
 $('#yrt').textContent=yn(S.y);read(h);cancelAnimationFrame(raf);const step=()=>{let go=0;for(let k=0;k<BZ;k++){const d=goal[k]-cur[k];cur[k]+=d*.16;if(Math.abs(d)>unit*.4)go=1}const du=uGoal-unit;unit+=du*.16;if(Math.abs(du)>uGoal*.004)go=1;else unit=uGoal;ga+=(S.fill-ga)*.12;if(Math.abs(S.fill-ga)>.01)go=1;else ga=S.fill;if(!go)cur=Float64Array.from(goal);B.paint();if(go)raf=requestAnimationFrame(step)};raf=requestAnimationFrame(step);
 H.set({f:S.f<0?null:S.f,y:S.y==9?null:S.y,b:S.fill||null})}
function nice(x){const p=10**Math.floor(Math.log10(Math.max(1,x)));return Math.max(1,[1,1.2,1.5,2,2.5,3,4,5,6,8,10].map(k=>k*p).find(v=>v>=x))}
function paint(g,w,h){if(!goal){return}const K=Math.round(XR()/BW),cw=w/(2*K),y0=h-46;mm(g,0,0,w,h);
 const r=cw*.43,dh=cw*.93,X=z=>w/2+z/BW*cw;
 for(let k=160-K;k<160+K;k++){const x=(k-160+K+.5)*cw,z=Math.abs((k-160+.5)*BW),n=cur[k]/unit,full=Math.floor(n);
  g.fillStyle=z>1.96?BLUE:RED;g.beginPath();for(let i=0;i<full;i++){const y=y0-(i+.5)*dh;g.moveTo(x+r,y);g.arc(x,y,r,0,6.3)}const q=n-full;if(q>.15){const y=y0-(full+.5)*dh;g.moveTo(x+r*q,y);g.arc(x,y,r*q,0,6.3)}g.fill();
  if(gst&&ga>.02&&z<1.96){const sr=.5+(S.sh-.5)*Math.min(1,z/1.96),t=gst[Math.floor(z/BW)]*(k>=160?sr:1-sr)/unit,top=Math.floor(t);g.strokeStyle=RED;g.globalAlpha=.75*ga;g.lineWidth=.9;g.beginPath();for(let i=Math.ceil(n);i<top;i++){const y=y0-(i+.5)*dh-(1-ga)*h*.9;g.moveTo(x+r*.8,y);g.arc(x,y,r*.8,0,6.3)}g.stroke();g.globalAlpha=1}}
 g.strokeStyle=INK;g.lineWidth=1.5;g.beginPath();g.moveTo(0,y0+.5);g.lineTo(w,y0+.5);g.stroke();
 g.font='15px '+NUM;g.fillStyle=INK;g.textAlign='center';for(let z=-Math.floor(XR());z<=XR();z++){const x=X(z);if(x<14||x>w-14)continue;g.fillRect(Math.round(x),y0,1.2,7);if(Math.abs(z)!=2)g.fillText(z<0?'−'+-z:z,x,y0+23)}
 for(const s of[-1,1]){const x=X(s*1.96);g.strokeStyle=INK;g.setLineDash([5,4]);g.beginPath();g.moveTo(x,20);g.lineTo(x,y0+8);g.stroke();g.setLineDash([]);g.fillText((s<0?'−':'')+'1.96',x,y0+23)}
 g.font='13px '+TXT;g.fillStyle=INK2;g.textAlign='left';g.fillText('← 比值小于 1：少了',10,y0+40);g.textAlign='right';g.fillText('比值大于 1：多了 →',w-10,y0+40);g.textAlign='center';g.fillText('毫无差别',X(0),y0+40);
 g.textAlign='left';g.fillStyle=PAPER;g.fillRect(8,10,w<700?150:188,26);g.fillStyle=INK;g.beginPath();g.arc(20,23,4,0,7);g.fill();g.font='14px '+TXT;g.fillText('一点 = '+fmt(unit)+' 条',30,28);
 if(w>=700){g.textAlign='center';g.font='15px '+DIS;g.fillStyle=RED;g.fillText('p > 0.05，不显著',X(0),30);g.fillStyle=BLUE;g.fillText('p < 0.05，显著',X(4.6),30);g.fillText('p < 0.05，显著',X(-3.7),30)}}
function sum(h,a,b){let s=0;for(let k=0;k<BZ;k++){const z=Math.abs((k-160+.5)*BW);if(z>a&&z<b)s+=h[k]}return s}
function read(h){const n=sum(h,0,9),sg=sum(h,1.96,9),o=sum(h,1.96,2.352),i=sum(h,1.568,1.96);const c=[['',fmt(n),'条比值'],['',(sg/n*100).toFixed(1)+'%','落在显著的一边'],['r',(o/i).toFixed(1)+' 倍','刚过线的比刚没过线的多']];
 if(gst){let g=0;for(let k=0;k<40;k++)g+=gst[k];const s=sum(h,0,1.96);c.push(['r',wan(Math.max(0,g-s))+' 条','照线外的坡势接进来，大约还缺这么多（换个接法会有出入）'])}else c.push(['',fmt(sum(h,0,1.96)),'条没过线，还是写进了摘要']);
 $('#reads').replaceChildren(...c.map(([k,a,b])=>el('div',{class:k},el('b',{},a),b)))}
$('#fsel').onchange=e=>{S.f=+e.target.value;set()};$('#yr').oninput=e=>{stop();S.y=+e.target.value;set()};
$('#fill').onclick=e=>{S.fill=S.fill?0:1;e.target.setAttribute('aria-pressed',!!S.fill);e.target.textContent=S.fill?'拿掉补上的':'把没露面的补上';set()};
let tm=0;const stop=()=>{clearInterval(tm);tm=0;$('#play').textContent='一档一档看'};$('#play').onclick=()=>{if(tm)return stop();S.y=0;$('#yr').value=0;set();$('#play').textContent='停';tm=setInterval(()=>{S.y++;$('#yr').value=S.y;set();if(S.y>=9)stop()},1300)};
cv.onpointermove=e=>{const b=cv.getBoundingClientRect(),K=Math.round(XR()/BW),k=Math.floor((e.clientX-b.left)/B.w*2*K)+160-K,z=(k-160)*BW;if(k<0||k>=BZ)return tip();const p=2*(1-Phi(Math.abs(z+BW/2)));tip(e,`z 在 ${z.toFixed(2)} 到 ${(z+BW).toFixed(2)} 之间<br>${fmt(goal[k])} 条，p 约 ${p<.0001?'小于 0.0001':p.toFixed(p<.01?4:3)}`)};cv.onpointerleave=()=>tip();
const q=H.get();if(q.f)S.f=+q.f;if(q.y)S.y=+q.y;if(q.b){S.fill=1;$('#fill').textContent='拿掉补上的'}$('#fsel').value=S.f;$('#yr').value=S.y;set();new ResizeObserver(()=>{if(goal)set()}).observe(cv);
/* p 值 */
const pv=$('#pv'),PB=board(pv,(g,w,h)=>{const L=w<700?8:58,R=12,y0=h-34,bw=(w-L-R)/91;let m=0;for(let k=10;k<=100;k++)m=Math.max(m,p3[k]);const Y=v=>y0-v/m*(y0-34);
 g.font='13px '+NUM;g.fillStyle=INK3;g.textAlign='right';if(w>=700)for(let v=0;v<=m;v+=20000){g.fillText(v?fmt(v):'0',L-8,Y(v)+4);g.fillRect(L-4,Y(v),4,1)}
 for(let k=10;k<=100;k++){const x=L+(k-10)*bw,y=Y(p3[k]);g.fillStyle=k<50?BLUE:RED;g.fillRect(x+.6,y,bw-1.2,y0-y)}
 g.fillStyle=INK;g.fillRect(L,y0,w-L-R,1.5);g.textAlign='center';g.font='14px '+NUM;for(let k=10;k<=100;k+=10){const x=L+(k-9.5)*bw;g.fillRect(x,y0,1.2,6);if(w>=700||k%20==0)g.fillText((k/1000).toFixed(2),Math.min(x,w-18),y0+22)}
 const x=L+40*bw;g.strokeStyle=INK;g.setLineDash([5,4]);g.beginPath();g.moveTo(x,26);g.lineTo(x,y0);g.stroke();g.setLineDash([]);g.textAlign='left';g.fillStyle=PAPER;const n=w<700;g.fillRect(x+8,22,n?160:250,48);g.fillStyle=INK;g.font=(n?'13px ':'15px ')+NUM;g.fillText('0.049　'+fmt(p3[49])+' 次',x+14,41);g.fillText('0.051　'+fmt(p3[51])+' 次',x+14,62)});
pv.onpointermove=e=>{const b=pv.getBoundingClientRect(),L=PB.w<700?8:58,k=Math.floor((e.clientX-b.left-L)/((PB.w-L-12)/91))+10;k>=10&&k<=100?tip(e,`p = ${(k/1000).toFixed(3)}<br>${fmt(p3[k])} 次`):tip()};pv.onpointerleave=()=>tip();
/* 陡度 */
const LN=[{f:-1,n:'所有学科'},...order.slice(0,14).map(f=>({f,n:F[f]}))].map(o=>({...o,v:[...Array(NB)].map((_,j)=>{const h=hist(o.f,j),a=sum(h,1.96,2.352),b=sum(h,1.568,1.96);return a+b>=300&&b>=25?a/b:null})})).filter(o=>o.v.filter(x=>x).length>=3);
let hot=null,o_;const sc=$('#steep'),SB=board(sc,(g,w,h)=>{const L=44,R=w<700?84:128,y0=h-34,T0=22,mx=Math.max(...LN.flatMap(o=>o.v.filter(x=>x)))*1.05,X=j=>L+20+(w-L-R-20)*j/8,Y=v=>y0-(v)/mx*(y0-T0);
 g.font='14px '+NUM;g.textAlign='right';for(let v=1;v<mx;v++){g.fillStyle=v==1?INK:L5;g.fillRect(L,Math.round(Y(v)),w-L-R,v==1?1.2:1);g.fillStyle=INK2;if(v%2||w>700)g.fillText(v+' 倍',L-5,Y(v)+5)}g.fillStyle=INK;g.fillRect(L,y0,w-L-R,1.5);g.textAlign='center';for(let j=0;j<9;j+=w<700?2:1)g.fillText(w<700?1985+5*j:yn(j),X(j),y0+21);
 const lab=[];for(const o of LN){const on=o==hot||(!hot&&o.f<0);g.strokeStyle=on?RED:INK;g.globalAlpha=on?1:hot?.14:.34;g.lineWidth=on?3:1.3;g.beginPath();let pen=0;o.v.forEach((v,j)=>{if(v){pen?g.lineTo(X(j),Y(v)):g.moveTo(X(j),Y(v));pen=1}});g.stroke();g.globalAlpha=1;for(let j=8;j>=0;j--)if(o.v[j]){lab.push({o,y:Y(o.v[j]),on});if(on)o.v.forEach((v,j)=>{if(v){g.fillStyle=RED;g.beginPath();g.arc(X(j),Y(v),4,0,7);g.fill()}});break}}
 lab.sort((a,b)=>a.y-b.y);for(let k=0;k<60;k++)for(let i=1;i<lab.length;i++){const d=15-(lab[i].y-lab[i-1].y);if(d>0){lab[i].y+=d/2;lab[i-1].y-=d/2}}
 g.textAlign='left';for(const l of lab){g.font=(l.on?'700 ':'')+'12.5px '+TXT;g.fillStyle=l.on?RED:hot?INK3:INK2;g.fillText(l.o.n,w-R+8,l.y+4);l.o.ly=l.y}o_=[X,Y]});
sc.onpointermove=e=>{const b=sc.getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;let best=null,bd=22,bj=0;for(const o of LN){if(x>SB.w-(SB.w<700?84:128)&&Math.abs(o.ly-y)<8){best=o;bj=8;while(!o.v[bj])bj--;break}o.v.forEach((v,j)=>{if(v){const d=Math.hypot(o_[0](j)-x,o_[1](v)-y);if(d<bd){bd=d;best=o;bj=j}}})}if(best!=hot){hot=best;SB.paint()}best?tip(e,`${best.n}，${yn(bj)} 年<br>线外是线内的 ${best.v[bj].toFixed(1)} 倍`):tip()};sc.onpointerleave=()=>{hot=null;SB.paint();tip()};
document.fonts.ready.then(()=>{B.paint();PB.paint();SB.paint()});
})();
