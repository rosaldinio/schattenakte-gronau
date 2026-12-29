// ---- Bilderkennung: Eckpunkte + Binärdeskriptoren + Perspektivprüfung, läuft komplett im Handy ----
const RC=(()=>{
let seed=1;const rn=()=>(seed=(seed*48271)%2147483647)/2147483647;
const g=()=>Math.max(-13,Math.min(13,Math.round(Math.sqrt(-2*Math.log(rn()+1e-9))*Math.cos(6.2832*rn())*5.5)));
const PAT=Array.from({length:256},()=>[g(),g(),g(),g()]);
const CIRC=[[0,-3],[1,-3],[2,-2],[3,-1],[3,0],[3,1],[2,2],[1,3],[0,3],[-1,3],[-2,2],[-3,1],[-3,0],[-3,-1],[-2,-2],[-1,-3]];
function gray(src,w,h){const c=document.createElement("canvas");c.width=w;c.height=h;const x=c.getContext("2d",{willReadFrequently:true});x.drawImage(src,0,0,w,h);const d=x.getImageData(0,0,w,h).data,o=new Uint8Array(w*h);for(let i=0;i<o.length;i++)o[i]=(d[4*i]*77+d[4*i+1]*150+d[4*i+2]*29)>>8;return o}
function blur(p,w,h){const o=new Uint8Array(p);for(let y=2;y<h-2;y++)for(let x=2;x<w-2;x++){let s=0;for(let j=-2;j<=2;j++){const r=(y+j)*w+x;s+=p[r-2]+p[r-1]+p[r]+p[r+1]+p[r+2]}o[y*w+x]=s/25}return o}
function corners(p,w,h,max){const off=CIRC.map(([x,y])=>y*w+x),sc=new Float32Array(w*h),T=14,B=18;
 for(let y=B;y<h-B;y++)for(let x=B;x<w-B;x++){const i=y*w+x,v=p[i];let br=0,dk=0,rb=0,rd=0,s=0;for(let k=0;k<25;k++){const q=p[i+off[k%16]]-v;rb=q>T?rb+1:0;rd=q<-T?rd+1:0;if(rb>br)br=rb;if(rd>dk)dk=rd;if(k<16)s+=Math.abs(q)}if(br>=9||dk>=9)sc[i]=s}
 const out=[];for(let y=B;y<h-B;y++)for(let x=B;x<w-B;x++){const i=y*w+x,v=sc[i];if(v&&v>sc[i-1]&&v>=sc[i+1]&&v>sc[i-w]&&v>=sc[i+w]&&v>=sc[i-w-1]&&v>=sc[i+w+1]&&v>sc[i-w+1]&&v>=sc[i+w-1])out.push([x,y,v])}
 return out.sort((a,b)=>b[2]-a[2]).slice(0,max)}
function describe(p,b,w,x,y){let mx=0,my=0;for(let j=-12;j<=12;j++)for(let i=-12;i<=12;i++)if(i*i+j*j<=144){const v=p[(y+j)*w+x+i];mx+=i*v;my+=j*v}
 const a=Math.atan2(my,mx),c=Math.cos(a),s=Math.sin(a),d=new Int32Array(8);
 for(let k=0;k<256;k++){const [x1,y1,x2,y2]=PAT[k];const u=b[(y+Math.round(x1*s+y1*c))*w+x+Math.round(x1*c-y1*s)],v=b[(y+Math.round(x2*s+y2*c))*w+x+Math.round(x2*c-y2*s)];if(u<v)d[k>>5]|=1<<(k&31)}return d}
// Merkmale eines Bildes, optional in mehreren Größen; Koordinaten bezogen auf die Grundgröße
function features(src,sw,sh,long,scales,per){const base=long/Math.max(sw,sh),out=[];for(const sc of scales){const w=Math.round(sw*base*sc),h=Math.round(sh*base*sc),p=gray(src,w,h),b=blur(p,w,h);for(const [x,y] of corners(p,w,h,per))out.push({x:x/sc,y:y/sc,d:describe(p,b,w,x,y)})}
 return{f:out,w:sw*base,h:sh*base}}
const pop=v=>{v-=(v>>>1)&0x55555555;v=(v&0x33333333)+((v>>>2)&0x33333333);return(((v+(v>>>4))&0x0f0f0f0f)*0x01010101)>>>24};
function match(ref,fr){const out=[],used=new Map();for(const q of fr.f){let b=999,s=999,best=null;for(const r of ref.f){let n=0;for(let k=0;k<8&&n<s;k++)n+=pop(q.d[k]^r.d[k]);if(n<b){if(!best||Math.hypot(best.x-r.x,best.y-r.y)>6)s=b;b=n;best=r}else if(n<s&&Math.hypot(best.x-r.x,best.y-r.y)>6)s=n}
  if(b<68&&b<.84*s){const old=used.get(best);if(!old||b<old[2])used.set(best,[best,q,b])}}
 return[...used.values()]}
function solve(M){const n=8;for(let c=0;c<n;c++){let p=c;for(let r=c+1;r<n;r++)if(Math.abs(M[r][c])>Math.abs(M[p][c]))p=r;if(Math.abs(M[p][c])<1e-9)return null;[M[c],M[p]]=[M[p],M[c]];for(let r=0;r<n;r++)if(r!==c){const f=M[r][c]/M[c][c];for(let k=c;k<=n;k++)M[r][k]-=f*M[c][k]}}return M.map((r,i)=>r[n]/r[i])}
const map=(H,x,y)=>{const z=H[6]*x+H[7]*y+1;return[(H[0]*x+H[1]*y+H[2])/z,(H[3]*x+H[4]*y+H[5])/z,z]};
// plausibel nur, wenn das Referenzbild als konvexes Viereck in vernünftiger Größe erscheint
function sane(H,ref,fr){const q=[[0,0],[ref.w,0],[ref.w,ref.h],[0,ref.h]].map(([x,y])=>map(H,x,y));if(q.some(p=>p[2]<=.2))return false;let area=0;for(let i=0;i<4;i++){const a=q[i],b=q[(i+1)%4],c=q[(i+2)%4];if((b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])<=0)return false;area+=a[0]*b[1]-b[0]*a[1]}area/=2;const F=fr.w*fr.h;return area>F*.08&&area<F*8}
function score(ref,fr){const m=match(ref,fr);if(m.length<10)return 0;let best=0,r=12345;const pick=()=>m[(r=(r*48271)%2147483647)%m.length];
 for(let it=0;it<1500;it++){const s=new Set([pick(),pick(),pick(),pick()]);if(s.size<4)continue;const M=[];for(const [a,b] of s){M.push([a.x,a.y,1,0,0,0,-a.x*b.x,-a.y*b.x,b.x],[0,0,0,a.x,a.y,1,-a.x*b.y,-a.y*b.y,b.y])}const H=solve(M);if(!H||!sane(H,ref,fr))continue;
  const cells=new Set();let n=0;for(const [a,b] of m){const [x,y]=map(H,a.x,a.y);if(Math.hypot(x-b.x,y-b.y)<5){n++;cells.add((b.x/32|0)+"_"+(b.y/32|0))}}if(cells.size>=6&&n>best)best=n}
 return best}
// Ausschnitt aus der Bildmitte ("digitaler Zoom"), falls das Objekt im Bild zu klein ist
function zoom(src,w,h,z){const c=document.createElement("canvas");c.width=Math.round(w*z);c.height=Math.round(h*z);c.getContext("2d").drawImage(src,(w-c.width)/2,(h-c.height)/2,c.width,c.height,0,0,c.width,c.height);return c}
return{zoom,ref:img=>features(img,img.naturalWidth||img.width,img.naturalHeight||img.height,420,[1,.75,.56,.42],350),
      frame:(src,w,h)=>features(src,w,h,480,[1,.7],350),score,NEED:16}})();

const REFC={};
async function refFor(k){if(!REFC[k]){REFC[k]=[];for(const u of REFS[k]){const i=new Image();i.src=u;await i.decode();REFC[k].push(RC.ref(i))}}return REFC[k]}
const _scan=scan;scan=s=>{_scan(s);const key=s.c===4?0:s.c;if(S.demo||!REFS[key])return;
 const cam=$("#cam"),v=cam.querySelector("video"),f=$("#file"),shot=$("#shot"),info=shot.parentElement.querySelector("p.mut");
 info.textContent="Richtet die Kamera auf euer Ziel. Bitte keine Personen aufnehmen.";
 const thumb=document.createElement("div");thumb.className="sought";thumb.innerHTML=`<img src="${REFS[key][0]}" alt=""><span>Gesucht</span>`;cam.before(thumb);
 let done=false,hits=0;const meter=document.createElement("div");meter.className="meter";meter.innerHTML="<i></i>";cam.after(meter);const bar=meter.firstChild;
 const found=()=>{if(done)return;done=true;shot.disabled=true;shot.textContent="Erkannt!";bar.style.width="100%";cam.classList.add("scan");cam.insertAdjacentHTML("beforeend",'<div class="beam"></div>');win();later(next,1600)};
 const check=async(src,w,h)=>{const refs=await refFor(key);let n=0;for(const z of [1,.55]){const c=z<1?RC.zoom(src,w,h,z):src,fr=RC.frame(c,Math.round(w*z),Math.round(h*z));for(const r of refs){n=Math.max(n,RC.score(r,fr));if(n>=RC.NEED)break}if(n>=RC.NEED)break}bar.style.width=Math.min(100,n/RC.NEED*100)+"%";return n>=RC.NEED};
 const loop=async()=>{if(done||!v.isConnected)return;if(stream&&v.videoWidth){shot.disabled=true;shot.textContent="Suche läuft …";hits=await check(v,v.videoWidth,v.videoHeight)?hits+1:0;if(!v.isConnected)return;if(hits>=2){v.pause();return found()}}later(loop,350)};
 shot.textContent="Foto aufnehmen";shot.onclick=()=>f.click();
 f.onchange=async()=>{const file=f.files[0];if(!file)return;const i=new Image();i.src=URL.createObjectURL(file);await i.decode();if(await check(i,i.naturalWidth,i.naturalHeight))found();else toast("Noch nicht erkannt. Näher ran, gerade halten.")};
 later(()=>{if(done||!shot.isConnected)return;const b=document.createElement("button");b.className="ghost";b.textContent="Klappt nicht? Trotzdem weiter";b.onclick=next;shot.after(b)},15000);
 loop()};
