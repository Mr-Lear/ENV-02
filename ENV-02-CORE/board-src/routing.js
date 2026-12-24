const fs=require('fs'),{pads,tr,obs}=JSON.parse(fs.readFileSync('in.json','utf8'))
const N=1900,M=N*N,scale=20,G=x=>Math.round(x*scale)+950,F=x=>(x-950)/scale,idx=(x,y,l=0)=>G(y)*N+G(x)+l*M,cl=.15
const ws=[.15,.30,.5,.65],maps=ws.map(w=>new Int16Array(2*M)),via=new Int16Array(M),ground=new Int16Array(M),nets={},keys=[]
for(const p of pads)if(!nets[p.n])nets[p.n]=keys.push(p.n)
const vias=[]
function rect(x,y,w,h,r,n,l,pad=false){
 let id=nets[n]||-1
 for(let j=G(y-h/2-r-.65);j<=G(y+h/2+r+.65);j++)for(let i=G(x-w/2-r-.65);i<=G(x+w/2+r+.65);i++){
   let a=j*N+i,dx=Math.max(Math.abs(F(i)-x)-w*.5,0),dy=Math.max(Math.abs(F(j)-y)-h*.5,0),d=Math.sqrt(dx*dx+dy*dy)-r
   if(d<.25+cl){let vi=pad?-1:id;via[a]=(via[a]&&via[a]!=vi)?-1:vi}
   for(let k=0;k<ws.length;k++)if(d<ws[k]*.5+cl)for(let b=0;b<=1;b++)if(l==2||l==b){
    let m=maps[k],z=a+M*b;m[z]=m[z]&&m[z]!=id?-1:id
   }
 }
}
for(let j=0;j<N;j++)for(let i=0;i<N;i++){
 let x=F(i),y=Math.abs(F(j)),a=j*N+i
 if((x*x+y*y>41.53**2&&(Math.abs(x)>5.55||y>44.33))||(x< -38.05&&y<10.45)||(x>33.6&&Math.abs(y-3.6)<1.05)){
  via[a]=-1;for(let m of maps)m[a]=m[a+M]=-1
 }
}
for(let [x,y,r] of obs)rect(x,y,0,0,r,'',2,true)
for(let p of pads)rect(p.x,p.y,p.w,p.h,0,p.n,p.drill?2:0,true)
function segment({n,w,xy,l}){
 for(let j=1;j<xy.length;j++){
  let [x,y]=xy[j-1],[u,v]=xy[j],steps=Math.ceil(Math.hypot(x-u,y-v)/.10)||1
  if(x==u||y==v)rect((x+u)/2,(y+v)/2,Math.abs(x-u),Math.abs(y-v),w/2,n,l)
  else for(let z=0;z<=steps;z++)rect(x+(u-x)*z/steps,y+(v-y)*z/steps,0,0,w/2+.006,n,l)
 }
}
tr.forEach(segment)
const dist=new Int32Array(M*2),parent=new Int32Array(M*2),touched=new Int32Array(M*2),closed=new Uint8Array(M*2),dirs=[1,N,-1,-N,N+1,N-1,-N-1,1-N]
const heap=new Float64Array(M*2),A=2**24
let count=0
function push(z,h){
 let t=h*A+z,i=++count
 while(i>1&&heap[i>>1]>t){heap[i]=heap[i>>1];i>>=1}
 heap[i]=t
}
function pop(){
 let t=heap[1],u=heap[count--],i=1,k
 while((k=i*2)<=count){
  if(k<count&&heap[k+1]<heap[k])k++
  if(heap[k]>=u)break;heap[i]=heap[k];i=k
 }
 heap[i]=u;return t%A
}
function route(p,q,k){
 let m=maps[k],n=p.n,id=nets[n],src=idx(p.x,p.y),dst=q?idx(q.x,q.y):-1,X=dst%N,Y=(dst/N)|0
 if(!q&&p.w==1.6)src=idx(p.x,p.y-.8); if((m[src]&&m[src]!=id)||(q&&m[dst]&&m[dst]!=id))return false
 if(!q&&p.w==1.6)src=idx(p.x,p.y-.8);let len=1,end=-1;count=0
 touched[0]=src;dist[src]=1;parent[src]=-1;push(src,1)
 while(count&&len<5100000){
  let a=pop()
  if(closed[a])continue
  closed[a]=1
  if(q?a==dst:(!via[a]||ground[a]==id)){end=a;break}
  for(let j=0;j<(q?9:8);j++){
   if(j==8&&via[a%M])continue
   let b=j==8?(a<M?a+M:a-M):a+dirs[j]
   if(closed[b]||(m[b]&&m[b]!=id))continue
   let g=dist[a]+(j==8?1400:(j>3?14:10))+(parent[a]>=0&&b-a!=a-parent[a]?32:0)
   if(dist[b]&&dist[b]<=g)continue
   let x=Math.abs(b%N-X),y=Math.abs(((b%M/N)|0)-Y)
   if(!dist[b])touched[len++]=b
   dist[b]=g;parent[b]=a
   push(b,g+(q?Math.floor(1.17*(10*Math.max(x,y)+4*Math.min(x,y))):0))
  }
 }
 for(let i=0;i<len;i++){let a=touched[i];dist[a]=closed[a]=0}
 if(end<0){if(k==0)console.log(len);return false}
 let xy=[],l=0
 function addvia(a){
  let x=F(a%N),y=F((a%M/N)|0)
  vias.push({x,y,n});rect(x,y,0,0,.25,n,2,true);ground[a%M]=id
 }
 function save(){if(xy.length>1){let t={n,w:ws[k],xy,l};segment(t);tr.push(t)}xy=[]}
 if(!q&&!ground[end])addvia(end)
 for(let a=end,b=-1;a!=-1;b=a,a=parent[a]){
  if(b!=-1&&Math.abs(a-b)==M){save();addvia(a);l=1-l}
  if(b==-1||parent[a]==-1||b-a!=a-parent[a])xy.push([F(a%N),F((a%M/N)|0)])
 }
 save()
 return true
}
let jobs=[]
for(let n of keys){
 if(/^(NC_|USB_D|MCU_D)/.test(n))continue
 let arr=pads.filter(p=>p.n==n)
 if(['GND','3V3'].includes(n)){
  for(let a of arr)if(!a.drill)jobs.push([a,null,0,1])
  continue
 }
 let done=[arr.shift()]
 while(arr.length){
  let d=1e6,i,j
  done.forEach((a,ia)=>arr.forEach((b,ib)=>{
   let t=Math.hypot(a.x-b.x,a.y-b.y)
   if(t<d){i=ia;j=ib;d=t}
  }))
  let a=done[i],b=arr.splice(j,1)[0],k=({VBUS_RAW:3,SYS_5V:3,BUCK_IN:3,EXT_IN:2,EXT_5V:2,SW:3,'3V3_REG':3,BST:1,V_MIC:1,V_AHT:1})[n]||0
  if(k!=3&&((a.r+b.r).includes('TP')||(a.r+b.r).includes('R'))) k=Math.min(k,1)
  jobs.push([a,b,b.r=='U51'?(n=='SENSOR_SCL'?5:8):d,k]);done.push(b)
 }
}
let fails=[]
jobs.sort((a,b)=>(a[2]-(a[3]>1?12:0))-(b[2]-(b[3]>1?12:0)))
for(let [a,b,d,k] of jobs){
 let ok=false
 for(let i=k;i>=0&&!ok;i--)if(route(a,b,i)){
  ok=true;if(k>1&&i<k)console.log('neck',a.n,a.r,b.r,ws[i])
 }
 if(!ok){let s=[a.n,a.r,a.p,b?.r,b?.p];console.log('failed',...s);fails.push(s)}
}
fs.writeFileSync('out.json',JSON.stringify({tr,vias,fails}))
console.log(jobs.length,tr.length,vias.length,fails.length)

