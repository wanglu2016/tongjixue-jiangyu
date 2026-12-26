'use strict';(async()=>{
const u32=async s=>new Uint32Array((await inflate(s)).buffer),D={num:await u32(SM.num),pct:await u32(SM.pct),n:await u32(SM.n)},BIG=await u32(SM.big),F=SM.F,T=SM.tot,W={num:1000,pct:1001,n:1001};
$('#t-abs').textContent=fmt(T.abs);$('#t-num').textContent=fmt(T.num);$('#t-n').textContent=fmt(T.n);
const col=(k,f)=>{const w=W[k],a=new Float64Array(w);for(let i=f<0?0:f;i<=(f<0?26:f);i++)for(let j=0;j<w;j++)a[j]+=D[k][i*w+j];return a};
const S={k:'num',h:'c',f:-1,q:null};let A,V,rk,tot,sums={};for(const k in D)sums[k]=F.map((_,f)=>col(k,f).reduce((a,b)=>a+b,0));
const OFF=()=>0,lab=j=>S.k=='pct'?(j/10).toFixed(1)+'%':String(j);
function med(a){a.sort((x,y)=>x-y);return a[a.length>>1]}
function calc(){A=col(S.k,S.f);const n=A.length;tot=A.reduce((a,b)=>a+b,0);
 V=new Float64Array(n);if(S.h=='c')for(let j=0;j<n;j++)V[j]=Math.log10(A[j]+1);else for(let j=0;j<n;j++){const st=1,b=[];for(let d=-6;d<=6;d++)if(d&&j+d>=(S.k=='n'?1:0)&&j+d<n)b.push(A[j+d*st]);const m=med(b)||.5;V[j]=S.k=='n'&&!j?0:Math.log2((A[j]+.5)/m)}
 const o=[...A.keys()].filter(j=>j>=OFF()&&j<(S.k=='n'?1001:n)).sort((x,y)=>A[y]-A[x]);rk=new Int32Array(n);o.forEach((j,i)=>rk[j]=i+1)}
const cv=$('#grid');let C=50,cs=22,Rn=20;
const G=board(cv,(g,w,h)=>{if(!V)return;const N=S.k=='pct'?1000:1000;g.fillStyle=PAPER;g.fillRect(0,0,w,h);const vs=[...V].slice(OFF(),N).sort((a,b)=>a-b),lo=S.h=='c'?vs[Math.floor(vs.length*.02)]:0,hi=S.h=='c'?vs[Math.floor(vs.length*.985)]:S.k=='n'?2.4:3.6;
 const x0=(w-C*cs)/2;for(let i=0;i<N;i++){const j=i+OFF(),x=x0+(i%C)*cs,y=8+Math.floor(i/C)*cs,t=clamp((V[j]-lo)/(hi-lo||1),0,1);if(t>0){const neg=0,s=cs-1.4;g.fillStyle=S.h=='c'?mix(t):`rgba(216,65,47,${.06+.94*t})`;g.fillRect(x+.7,y+.7,s,s)}
  if(S.h!='c'&&V[j]<-.35){g.fillStyle=`rgba(36,86,166,${clamp(-V[j]*.5,0,.8)})`;g.fillRect(x+.7,y+.7,cs-1.4,cs-1.4)}
  const big=cs>=20;if(big){g.font=(cs>21?'10.5px ':'9px ')+NUM;g.textAlign='center';g.fillStyle=t>.55?'rgba(255,255,255,.92)':INK3;g.fillText(S.k=='pct'?(j/10).toFixed(j%10?1:0):j,x+cs/2,y+cs/2+4)}}
 g.strokeStyle=L5;g.lineWidth=1;g.beginPath();for(let c=0;c<=C;c+=5){g.moveTo(x0+c*cs+.5,8);g.lineTo(x0+c*cs+.5,8+Rn*cs)}for(let r=0;r<=Rn;r+=1){g.moveTo(x0,8+r*cs+.5);g.lineTo(x0+C*cs,8+r*cs+.5)}g.stroke();
 if(S.q!=null&&S.q>=OFF()){const i=S.q-OFF(),x=x0+(i%C)*cs,y=8+Math.floor(i/C)*cs;g.strokeStyle=RED;g.lineWidth=3;g.strokeRect(x,y,cs,cs);if(S.h!='c'){g.strokeStyle=INK;g.strokeRect(x,y,cs,cs)}}});
const mix=t=>{const a=[252,253,253],b=[126,158,206],c=[36,70,140],d=[22,36,58],k=t<.4?[a,b,t/.4]:t<.8?[b,c,(t-.4)/.4]:[c,d,(t-.8)/.2];return`rgb(${[0,1,2].map(i=>Math.round(lerp(k[0][i],k[1][i],k[2])))})`};
function lay(){const w=cv.parentElement.clientWidth;C=w<700?25:50;cs=Math.floor((w-8)/C*10)/10;if(C*cs>w-6)cs=(w-6)/C;Rn=Math.ceil(1000/C);cv.style.height=Rn*cs+16+'px'}
function card(){const j=S.q,c=$('#card');if(j==null){c.replaceChildren('点一格，或者输入一个数，看它在哪些学科里格外常见。');return}
 const all=col(S.k,-1),ta=all.reduce((a,b)=>a+b,0),r=F.map((f,i)=>({f,i,n:D[S.k][i*W[S.k]+j],x:(D[S.k][i*W[S.k]+j]/sums[S.k][i])/(all[j]/ta)})).filter(o=>o.n>=(S.k=='num'?200:20)&&o.i<26).sort((a,b)=>b.x-a.x).slice(0,4).filter(o=>o.x>1.1);
 const nb=[];for(let d=-6;d<=6;d++)if(d&&j+d>=(S.k=='n'?1:0)&&j+d<A.length)nb.push(A[j+d]);const m=med(nb)||1;
 c.replaceChildren(el('b',{},S.k=='n'?'n = '+j:lab(j)),el('span',{},el('b',{},fmt(A[j])),' 次，排第 ',el('b',{},fmt(rk[j]))),el('span',{},'是左邻右舍的 ',el('b',{},(A[j]/m).toFixed(1)),' 倍'),r.length?el('span',{},'格外常见于：'+r.map(o=>`${o.f}（${o.x.toFixed(1)} 倍）`).join('、')):null)}
const SAY={num:['<p>颜色越红，比左邻右舍高出越多。500 出现的次数是前后邻居的四十八倍，800 是四十倍。整十、整百、25 的倍数排成一道道竖线；然后是 24、36、48、60、72、96、120、180、360，那是钟点和圆周留下的。</p><p>剩下的是真有来历的：365 天，512 个字节，532 纳米的绿激光，718 号合金。千以内最没有人用的是 979。</p>'],
 pct:['<p>一亿多个百分数里，95% 占了五百多万个，比第二名 50% 多两倍，全是置信区间的功劳。整十的百分数后面多半跟着“大约”；真正量出来的，才会带着一位小数。</p>'],
 n:['<p>人做实验的时候，心里早有一个数。最常见的 n 是 10，其次是 6。从 6 到 12，双数个个比两旁的单数多：分两组，要能对半分。</p><p>30 是另一座小山，比左邻右舍多一倍半还不止，因为教科书上写过“三十个就可以当大样本”。这条规矩没有什么根据。千以内最没有人用的 n 是 983。</p>']};
function draw(){calc();lay();G.paint();card();$('#say').innerHTML=SAY[S.k][0];H.set({k:S.k=='num'?null:S.k,h:S.h=='c'?null:S.h,f:S.f<0?null:S.f,q:S.q})}
$('#fs').append(el('option',{value:-1},'所有学科'),...F.map((f,i)=>i).filter(i=>i<26).sort((a,b)=>sums.num[b]-sums.num[a]).map(i=>el('option',{value:i},F[i])));
const h=H.get();if(h.k in D)S.k=h.k;S.h=h.h||'r';if(h.f)S.f=+h.f;if(h.q)S.q=clamp(+h.q,0,999);$('#fs').value=S.f;
seg($('#what'),[['num','整数'],['pct','百分数'],['n','样本量']],S.k,k=>{S.k=k;S.q=null;$('#q').value='';draw()});seg($('#how'),[['c','出现次数'],['r','比左邻右舍多几倍']],S.h,k=>{S.h=k;draw()});
$('#fs').onchange=e=>{S.f=+e.target.value;draw()};$('#q').oninput=e=>{const v=e.target.value;S.q=v===''?null:clamp(Math.round(S.k=='pct'?+v*10:+v),OFF(),999);G.paint();card();H.set({q:S.q})};
const at=e=>{const b=cv.getBoundingClientRect(),x0=(G.w-C*cs)/2,c=Math.floor((e.clientX-b.left-x0)/cs),r=Math.floor((e.clientY-b.top-8)/cs);if(c<0||c>=C||r<0||r>=Rn)return null;const i=r*C+c;return i<1000?i+OFF():null};
cv.onpointermove=e=>{if(e.pointerType=='touch')return;const j=at(e);j==null?tip():tip(e,`<b>${lab(j)}</b>　${fmt(A[j])} 次`)};cv.onpointerleave=()=>tip();cv.onclick=e=>{const j=at(e);if(j!=null){S.q=j;G.paint();card();H.set({q:j})}};
draw();addEventListener('resize',()=>{lay();G.paint()});
/* 本福特 */
const BS={a:['全部','照字面数，2 打头的太多了：都是二〇几几年。'],y:['去掉年份','去掉 1800 到 2050，次序就对了：从 1 到 9 一级级矮下去，大体贴着红线。几千万人各写各的，没有谁商量过。只是 2 和 3 还偏多，7 以后偏少，人到底更爱写小数目。'],d:['再去掉个位数','两位以上的数，1 打头的又多出一截：10、12、15、100，人偏爱整数和小组。']};let bk='y';
const first=k=>{const r=Array(9).fill(0);for(let i=1;i<10000;i++){if(k!='a'&&i>=1800&&i<=2050)continue;if(k=='d'&&i<10)continue;r[+String(i)[0]-1]+=BIG[i]}const s=r.reduce((a,b)=>a+b);return r.map(x=>x/s)};
const BB=board($('#ben'),(g,w,h)=>{const v=first(bk),y0=h-34,L=w<700?14:52,bw=(w-L-14)/9,Y=p=>y0-p/.4*(y0-20);g.font='13px '+NUM;g.textAlign='right';g.fillStyle=INK3;if(w>=700)for(let p=.1;p<.4;p+=.1)g.fillText(Math.round(p*100)+'%',L-8,Y(p)+4);
 g.textAlign='center';v.forEach((p,i)=>{const x=L+i*bw,q=Math.log10(1+1/(i+1));g.fillStyle=BLUE;g.fillRect(x+bw*.16,Y(p),bw*.68,y0-Y(p));g.strokeStyle=RED;g.lineWidth=3;g.beginPath();g.moveTo(x+bw*.06,Y(q));g.lineTo(x+bw*.94,Y(q));g.stroke();g.fillStyle=INK;g.font='17px '+NUM;g.fillText(i+1,x+bw/2,y0+23);g.font='12.5px '+NUM;g.fillText((p*100).toFixed(1),x+bw/2,Math.min(Y(p),Y(q))-7)});g.fillStyle=INK;g.fillRect(L,y0,w-L-14,1.5);
 g.textAlign='left';g.font='13px '+TXT;g.strokeStyle=RED;g.lineWidth=3;g.beginPath();g.moveTo(w-190,26);g.lineTo(w-164,26);g.stroke();g.fillStyle=INK2;g.fillText('本福特的预言',w-156,31);g.fillStyle=BLUE;g.fillRect(w-188,42,22,12);g.fillStyle=INK2;g.fillText('摘要里的数（%）',w-156,53)});
const bs=()=>{$('#bsay').innerHTML=`<p>${BS[bk][1]}</p>`+(bk=='y'?'<p>查账的人用的就是这个道理：编出来的数，九个数字太平均了。</p>':'');BB.paint()};seg($('#bset'),Object.entries(BS).map(([k,v])=>[k,v[0]]),bk,k=>{bk=k;bs()});bs();
/* 样本量 */
const ord=F.map((_,i)=>i).filter(i=>i<26&&SM.med[i][0]>2000).sort((a,b)=>SM.med[b][2]-SM.med[a][2]||SM.med[b][3]-SM.med[a][3]);
const MB=board($('#med'),(g,w,h)=>{const L=w<700?96:150,R=w<700?40:64,y0=h-34,rh=(y0-14)/ord.length,X=v=>L+Math.log10(v)/3*(w-L-R);g.font='14px '+NUM;g.textAlign='center';for(const v of[1,2,5,10,20,50,100,200,500,1000]){g.fillStyle=L5;g.fillRect(X(v),14,1,y0-14);g.fillStyle=INK;if(w>700||[1,10,100,1000].includes(v))g.fillText(fmt(v),X(v),y0+22)}g.fillRect(L,y0,w-L-R,1.5);
 ord.forEach((f,i)=>{const[n,a,b,c]=SM.med[f],y=14+(i+.5)*rh;g.textAlign='right';g.font='14px '+TXT;g.fillStyle=INK;g.fillText(F[f],L-12,y+5);g.fillStyle=INK;g.fillRect(X(a),y-1.2,X(Math.min(c,1000))-X(a),2.4);g.fillRect(X(a),y-5,2,10);g.fillRect(X(c)-2,y-5,2,10);g.fillStyle=RED;g.beginPath();g.arc(X(b),y,5.5,0,7);g.fill();g.font='16px '+NUM;g.textAlign='right';g.fillStyle=RED;g.fillText(b,w-12,y+5)})});
document.fonts.ready.then(()=>{G.paint();BB.paint();MB.paint()});
})();
