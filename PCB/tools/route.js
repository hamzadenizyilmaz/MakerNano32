// Izgara tabanli iki katman yonlendirici (anlasmali tikaniklik / PathFinder). node route.js giris.json cikis.json
const fs=require('fs');const D=JSON.parse(fs.readFileSync(process.argv[2]));const [X0,Y0,W,H]=D.board;const G=0.1;const nx=Math.round(W/G)+1,ny=Math.round(H/G)+1,N=nx*ny;
const O=D.opt||{};const TW=O.tw||0.15,HW=TW/2,CL=O.cl||0.155,VR=(O.vd||0.5)/2,DR=(O.vh||0.3)/2,HC=0.26,EDGE=0.32;const seed=+(process.argv[4]||1);let rs=seed;const rnd=()=>{rs=(rs*1103515245+12345)&0x7fffffff;return rs/0x7fffffff};
const skip=new Set(D.skip||[]);
const ids={};const names=[''];const id=n=>ids[n]||(names.push(n),ids[n]=names.length-1);
const FREE=0,BLK=-1;const ot=[new Int16Array(N),new Int16Array(N)],ov=new Int16Array(N);
const set=(a,c,n)=>{if(a[c]===FREE)a[c]=n;else if(a[c]!==n)a[c]=BLK};
function paint(dist,x1,y1,x2,y2,r,arr,n){const i0=Math.max(0,Math.floor((x1-r-X0)/G)),i1=Math.min(nx-1,Math.ceil((x2+r-X0)/G)),j0=Math.max(0,Math.floor((y1-r-Y0)/G)),j1=Math.min(ny-1,Math.ceil((y2+r-Y0)/G));for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++)if(dist(X0+i*G,Y0+j*G)<r-1e-6)set(arr,j*nx+i,n)}
const segd=(s)=>(x,y)=>{const dx=s.x2-s.x1,dy=s.y2-s.y1,l=dx*dx+dy*dy;let t=l?((x-s.x1)*dx+(y-s.y1)*dy)/l:0;t=Math.max(0,Math.min(1,t));return Math.hypot(x-s.x1-t*dx,y-s.y1-t*dy)};
for(const s of D.shapes){const n=s.net&&s.net[0]!=='#'?id(s.net):BLK;const cx=(s.x1+s.x2)/2,cy=(s.y1+s.y2)/2;const d=s.round?((x,y)=>Math.max(0,Math.hypot(x-cx,y-cy)-(s.x2-s.x1)/2)):((x,y)=>Math.hypot(Math.max(s.x1-x,0,x-s.x2),Math.max(s.y1-y,0,y-s.y2)));
 const c=s.net[0]==='#'?0.22:CL;for(const l of s.la)paint(d,s.x1,s.y1,s.x2,s.y2,HW+c,ot[l],n);paint(d,s.x1,s.y1,s.x2,s.y2,VR+c,ov,n);
 // pad icine gecis yok (lehim emilmesi)
 paint(d,s.x1,s.y1,s.x2,s.y2,VR+0.02,ov,BLK)}
for(const s of D.segs){const n=id(s.net),d=segd(s),a=Math.min(s.x1,s.x2),b=Math.max(s.x1,s.x2),c=Math.min(s.y1,s.y2),e=Math.max(s.y1,s.y2);for(const l of s.la)paint(d,a,c,b,e,s.r+HW+CL,ot[l],n);paint(d,a,c,b,e,s.r+VR+CL,ov,n);if(s.via)paint(d,a,c,b,e,2*DR+HC,ov,BLK)}
for(const z of D.zones){const n=id(z.net),P=z.pts;const ins=(x,y)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[e,f]=P[j];if((b>y)!==(f>y)&&x<(e-a)*(y-b)/(f-b)+a)c=!c}return c};
 const d=(x,y)=>{if(ins(x,y))return 0;let m=1e9;for(let i=0,j=P.length-1;i<P.length;j=i++)m=Math.min(m,segd({x1:P[j][0],y1:P[j][1],x2:P[i][0],y2:P[i][1]})(x,y));return m};
 const xs=P.map(p=>p[0]),ys=P.map(p=>p[1]);paint(d,Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys),HW+0.21,ot[z.l],n);paint(d,Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys),VR+0.21,ov,n)}
for(const q of D.block||[])for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const x=X0+i*G,y=Y0+j*G;if(x>=q[1]&&x<=q[3]&&y>=q[2]&&y<=q[4])ot[q[0]][j*nx+i]=BLK}
// serigrafi altinda/ustunde gecis yasagi (iki yuz)
for(const q of D.novia||[])paint((x,y)=>Math.hypot(Math.max(q[0]-x,0,x-q[2]),Math.max(q[1]-y,0,y-q[3])),q[0],q[1],q[2],q[3],D.novia_clr,ov,BLK);
for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const m=Math.min(i,j,nx-1-i,ny-1-j)*G,c=j*nx+i;if(m<EDGE+HW){ot[0][c]=ot[1][c]=BLK}if(m<EDGE+VR)ov[c]=BLK}
const nets={};for(const p of D.pads){if(skip.has(p.net)||p.net.startsWith('unconnected'))continue;(nets[p.net]=nets[p.net]||[]).push(p)}
const cell=p=>Math.round((p.y-Y0)/G)*nx+Math.round((p.x-X0)/G);
// elle cizilmis LED baglantilari
for(const k of Object.keys(nets)){if(k.startsWith('/LED_')||nets[k].length<2)delete nets[k]}
const list=Object.keys(nets).map(n=>({n,id:id(n),p:nets[n]}));
const uT=[new Int16Array(N),new Int16Array(N)],uV=new Int16Array(N);const hT=[new Float32Array(N),new Float32Array(N)],hV=new Float32Array(N);
const disk=r=>{const o=[],k=Math.ceil(r/G);for(let j=-k;j<=k;j++)for(let i=-k;i<=k;i++)if(Math.hypot(i,j)*G<r-1e-6)o.push([i,j]);return o};
const dTT=disk(TW+CL),dTV=disk(HW+CL+VR),dVV=disk(2*VR+CL);
function stamp(r,s){const a=[new Set(),new Set()],v=new Set();const add=(S,c,d)=>{const x=c%nx,y=(c/nx)|0;for(const[i,j]of d){const p=x+i,q=y+j;if(p>=0&&q>=0&&p<nx&&q<ny)S.add(q*nx+p)}};
 for(const[l,c]of r.cells){add(a[l],c,dTT);add(v,c,dTV)}for(const c of r.vias){add(a[0],c,dTV);add(a[1],c,dTV);add(v,c,dVV)}for(const l of[0,1])for(const c of a[l])uT[l][c]+=s;for(const c of v)uV[c]+=s}
const g=new Float32Array(2*N),from=new Int32Array(2*N),seen=new Int32Array(2*N);let gen=0;
class Heap{constructor(){this.k=[];this.v=[]}push(k,v){const K=this.k,V=this.v;let i=K.length;K.push(k);V.push(v);while(i){const p=(i-1)>>1;if(K[p]<=k)break;K[i]=K[p];V[i]=V[p];i=p}K[i]=k;V[i]=v}pop(){const K=this.k,V=this.v,r=V[0],k=K.pop(),v=V.pop(),n=K.length;if(n){let i=0;for(;;){let c=2*i+1;if(c>=n)break;if(c+1<n&&K[c+1]<K[c])c++;if(K[c]>=k)break;K[i]=K[c];V[i]=V[c];i=c}K[i]=k;V[i]=v}return r}}
const DI=[[1,0,1],[-1,0,1],[0,1,1],[0,-1,1],[1,1,1.4143],[1,-1,1.4143],[-1,1,1.4143],[-1,-1,1.4143]];
const tlen=+(process.argv[5]||150);   // bir gecis = 15 mm iz maliyeti: sinyal gecisi son caredir
function route(o,pf){const cells=[],vias=[];const tree=[];const todo=o.p.slice();const f=todo.shift();for(const l of f.la)tree.push(l*N+cell(f));
 while(todo.length){gen++;const tgt=new Map();todo.forEach((p,i)=>{for(const l of p.la)tgt.set(l*N+cell(p),i)});const T=todo.map(p=>[Math.round((p.x-X0)/G),Math.round((p.y-Y0)/G)]);
  const h=c=>{const x=c%nx,y=((c%N)/nx)|0;let m=1e9;const xx=(c%N)%nx;for(const[a,b]of T){const dx=Math.abs(xx-a),dy=Math.abs(y-b);const d=Math.max(dx,dy)+0.4143*Math.min(dx,dy);if(d<m)m=d}return m};
  const q=new Heap();for(const s of tree){g[s]=0;seen[s]=gen;from[s]=-1;q.push(h(s),s)}const done=new Set();let hit=-1;
  while(q.k.length){const s=q.pop();if(done.has(s))continue;done.add(s);if(tgt.has(s)){hit=s;break}const l=s>=N?1:0,c=s-l*N,x=c%nx,y=(c/nx)|0;
   for(const[i,j,w]of DI){const a=x+i,b=y+j;if(a<0||b<0||a>=nx||b>=ny)continue;const d=b*nx+a,k=ot[l][d];if(k!==FREE&&k!==o.id)continue;const t=l*N+d;const e=g[s]+w*(l?1:1.15)*(1+hT[l][d])*(1+pf*uT[l][d]);if(seen[t]!==gen||e<g[t]-1e-6){seen[t]=gen;g[t]=e;from[t]=s;q.push(e+h(t),t)}}
   const k=ov[c];if(k===FREE||k===o.id){const t=(1-l)*N+c;const e=g[s]+tlen*(1+hV[c])*(1+pf*uV[c]);if(seen[t]!==gen||e<g[t]-1e-6){seen[t]=gen;g[t]=e;from[t]=s;q.push(e+h(t),t)}}}
  if(hit<0)return null;const i=tgt.get(hit);for(const l of todo[i].la)tree.push(l*N+cell(todo[i]));todo.splice(i,1);
  let s=hit,p=-1;const path=[];while(s>=0){path.push(s);s=from[s]}for(let k=0;k<path.length;k++){const s=path[k];tree.push(s);cells.push([s>=N?1:0,s%N]);if(k&&(path[k]>=N)!==(path[k-1]>=N))vias.push(s%N)}
  (o.paths=o.paths||[]).push(path)}
 return{cells,vias}}
if(process.env.DIAG){for(const o of list){for(const p of o.p){const l=p.la[0],c=cell(p),k=ot[l][c];if(k!==o.id&&k!==FREE)console.log('PAD KAPALI',o.n,p.ref,p.x,p.y,k,names[k]);const st=[l*N+c],sn=new Set(st);while(st.length){const s=st.pop(),L=s>=N?1:0,cc=s%N,x=cc%nx,y=(cc/nx)|0;for(const[i,j]of DI){const a=x+i,b=y+j;if(a<0||b<0||a>=nx||b>=ny)continue;const d=b*nx+a,kk=ot[L][d];if((kk===FREE||kk===o.id)&&!sn.has(L*N+d)){sn.add(L*N+d);st.push(L*N+d)}}const kv=ov[cc];if((kv===FREE||kv===o.id)&&!sn.has((1-L)*N+cc)){sn.add((1-L)*N+cc);st.push((1-L)*N+cc)}}const mis=o.p.filter(q=>!q.la.some(m=>sn.has(m*N+cell(q)))).map(q=>q.ref);if(mis.length)console.log('ERISIM YOK',o.n,p.ref,'->',mis.join(','),'alan',sn.size)}}process.exit()}
const t0=Date.now();let pf=0.6,best=1e9,ok=false,fail=[];
for(let it=0;it<140&&Date.now()-t0<(O.ms||40000);it++){fail=[];if(!it)list.sort((a,b)=>rnd()-0.5);
 for(const o of list){if(it&&!o.bad)continue;if(o.r)stamp(o.r,-1);o.paths=[];o.r=route(o,pf);if(o.r)stamp(o.r,1);else fail.push(o.n)}
 // cakisma: kendi damgasi 1 sayilir
 let bad=0;for(const o of list){o.bad=!o.r;if(!o.r){bad++;continue}for(const[l,c]of o.r.cells)if(uT[l][c]>1){o.bad=true;hT[l][c]+=0.25}for(const c of o.r.vias)if(uV[c]>1){o.bad=true;hV[c]+=0.4}if(o.bad)bad++}
 if(bad<best){best=bad;}if(!bad){ok=true;console.log('cozuldu iter',it);break}pf=Math.min(pf*1.25,60)}
function free(o,l,c){const k=ot[l][c];return (k===FREE||k===o.id)&&uT[l][c]<=1}
function seg(a,b){const x0=a%nx,y0=(a/nx)|0,x1=b%nx,y1=(b/nx)|0,dx=x1-x0,dy=y1-y0,sx=Math.sign(dx),sy=Math.sign(dy),d=Math.min(Math.abs(dx),Math.abs(dy)),s=Math.max(Math.abs(dx),Math.abs(dy))-d;const mk=f=>{const r=[a];let x=x0,y=y0;const D_=()=>{for(let i=0;i<d;i++){x+=sx;y+=sy;r.push(y*nx+x)}},S_=()=>{for(let i=0;i<s;i++){if(Math.abs(dx)>Math.abs(dy))x+=sx;else y+=sy;r.push(y*nx+x)}};if(f){D_();S_()}else{S_();D_()}return r};return[mk(0),mk(1)]}
if(ok)for(const o of list){stamp(o.r,-1);const own=[new Set(),new Set()];o.paths=o.paths.map(path=>{let out=[],i=0;const runs=[];while(i<path.length){const l=path[i]>=N?1:0;let j=i;while(j+1<path.length&&(path[j+1]>=N?1:0)===l)j++;runs.push([l,path.slice(i,j+1).map(s=>s%N)]);i=j+1}
 for(const[l,cs]of runs){let r=[cs[0]],a=0;while(a<cs.length-1){let z=a+1,best=[cs[a],cs[a+1]];for(let b=cs.length-1;b>a+1;b=b>a+60?b-7:b-1){let hit=null;for(const q of seg(cs[a],cs[b]))if(q.every(c=>(ot[l][c]===FREE||ot[l][c]===o.id)&&uT[l][c]<1)){hit=q;break}if(hit){z=b;best=hit;break}}r.push(...best.slice(1));a=z}out.push(...r.map(c=>l*N+c))}return out});
 const cells=[],v=[];for(const p of o.paths)for(let k=0;k<p.length;k++){cells.push([p[k]>=N?1:0,p[k]%N]);if(k&&(p[k]>=N)!==(p[k-1]>=N))v.push(p[k]%N)}o.r={cells,vias:v};stamp(o.r,1)}
const tracks=[],vias=[];const P=c=>[+(X0+(c%nx)*G).toFixed(3),+(Y0+((c/nx)|0)*G).toFixed(3)];
for(const o of list){if(!o.r)continue;for(const c of new Set(o.r.vias)){const[x,y]=P(c);vias.push({net:o.n,x,y})}
 for(const path of o.paths){let i=0;while(i<path.length-1){const l=path[i]>=N?1:0;if((path[i+1]>=N?1:0)!==l){i++;continue}const a=path[i]%N,d=path[i+1]-path[i];let j=i+1;while(j<path.length-1&&path[j+1]-path[j]===d)j++;const[x1,y1]=P(a),[x2,y2]=P(path[j]%N);tracks.push({net:o.n,l,w:TW,x1,y1,x2,y2});i=j}}
 // pad merkezine kucuk kaydirma
 for(const p of o.p){const[x,y]=P(cell(p));if(Math.hypot(x-p.x,y-p.y)>1e-3)tracks.push({net:o.n,l:p.la[0],w:TW,x1:x,y1:y,x2:p.x,y2:p.y})}}
fs.writeFileSync(process.argv[3],JSON.stringify({tracks,vias,ok}));console.log('tohum',seed,ok?'TAMAM':'EKSIK','cakismali net',list.filter(o=>o.bad).map(o=>o.n).join(' '),'basarisiz',fail.join(' '),'iz',tracks.length,'gecis',vias.length,(Date.now()-t0)+'ms');
