// Independent check for d=14. Node.js, no dependencies.
const d=14;
function types(n,l=1){
 if(n===1)return [[]];
 let out=[];
 for(let i=Math.max(2,l);i<=n;i+=l)if(n%i===0)for(let t of types(n/i,i))out.push([i,...t]);
 return out;
}
function test(b){
 const q=b.reduce((x,y)=>x*y,1);
 function op(i,j,s){
  let r=0,h=1;
  for(let m of b.slice().reverse()){
   r+=h*((i%m+s*(j%m)+m)%m);h*=m;i=Math.floor(i/m);j=Math.floor(j/m);
  }
  return r;
 }
 const diff=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>op(i,j,-1)));
 const f=new Int32Array(d),seen=new Int8Array(d*q),tmp=new Int32Array(d*d*2);
 let nodes=0;
 function scale(i,k){let r=0;while(k-->0)r=op(r,i,1);return r;}
 function gcd(x,y){return y?gcd(y,x%y):x;}
 const order=[0,7,1,8,2,9,3,10,4,11,5,12,6,13];
 const transforms=[];
 for(let k=1;k<q;k++)if(gcd(k,q)===1)
  for(let h=0;h<q;h++)if(scale(h,d)===0)
   transforms.push([7,1,8].map(t=>diff.map((_,y)=>op(scale(y,k),scale(h,t),1))));
 const cache=new Map();
 function canonical(a,b,c){
  const key=(a*q+b)*q+c;
  if(!cache.has(key)){
   let z=key;
   for(let [u,v,w] of transforms)z=Math.min(z,(u[a]*q+v[b])*q+w[c]);
   cache.set(key,z);
  }
  return cache.get(key);
 }
 function minimal(i){
  const ref=(f[1]*q+f[2])*q+f[3];
  for(let j=0;j<i-1;j++){
   for(let [l,r] of [[i-1,j],[j,i-1]]){
    if(gcd(Math.abs(order[l]-order[r]),14)!==1)continue;
    if(canonical(diff[f[l^1]][f[l]],diff[f[r]][f[l]],diff[f[r^1]][f[l]])<ref)return false;
   }
  }
  return true;
 }
 function dfs(i){
  nodes++;
  if(i===d)return true;
  for(let y=0;y<q;y++){
    let k=2*d*i,t=k;
   for(let j=0;j<i;j++){
    let a=(d+order[i]-order[j])%d; let u=a*q+diff[y][f[j]],v=(d-a)*q+diff[f[j]][y];
    if(u===v||seen[u]||seen[v])break;
    seen[u]=seen[v]=1;tmp[t++]=u;tmp[t++]=v;
   }
   f[i]=y;
   if(t-k===2*i&&(i<3||i%2===0||minimal(i+1))&&dfs(i+1))return true;
   while(t>k)seen[tmp[--t]]=0;
  }
  return false;
 }
 if(q-diff.filter((_,i)=>op(i,i,1)===0).length<14){console.log(b.join("x"),"involution obstruction");return false;} let ok=dfs(1);
 console.log(b.join('x'),nodes,ok?order.map((_,j)=>f[order.indexOf(j)]).join(','):'excluded');
 return ok;
}
outer:for(let q=d;q<=20;q++)for(let b of types(q))if(test(b))break outer;



