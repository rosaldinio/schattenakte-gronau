pjs='''// ---- Hintergründe einmal rastern, damit beim Zoomen nichts neu gezeichnet wird ----
const TOP=k=>k==="title"?40:["workshop","kitchen","archive"].includes(String(k))?0:110;
const IMGS={};
function img(k,top){const key=k+"_"+top;if(!IMGS[key]){const i=new Image();i.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(art(k,top).replace("<svg ",'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="1400" '));i.ready=i.decode().catch(()=>new Promise(r=>i.complete?r():i.onload=r));IMGS[key]=i}return IMGS[key]}
async function painted(k,top){const i=img(k,top);await i.ready;const c=document.createElement("canvas");c.width=800;c.height=1400;c.getContext("2d").drawImage(i,0,0,800,1400);return c}
setScene=()=>{const k=sceneKey();if(k===curScene)return;curScene=k;painted(k,TOP(k)).then(c=>{if(curScene!==k)return;const box=$("#scene"),el=document.createElement("div");el.className="layer";el.append(c);box.append(el);while(box.children.length>2)box.firstChild.remove()})};
chapterCard=s=>{if(lastCard===S.i)return;lastCard=S.i;const n=S.i,el=$("#cine"),k=s.c===4?0:s.c,no=chapter();el.innerHTML="";el.className="on";bell();
 const off=()=>{el.className="";el.onclick=null};el.onclick=off;clearTimeout(el.t);el.t=setTimeout(off,3400);
 painted(k,0).then(c=>{if(lastCard!==n)return;el.innerHTML=`<div><p class="kick">Kapitel ${no} von 7</p><h1>${s.h}</h1><p class="kick">${PL[s.c][0].split(",")[0].split(" (")[0]}</p></div>`;el.prepend(c)})};
["title","workshop","kitchen","archive",0,1,2,3,5,6].forEach(k=>{img(k,TOP(k));if(typeof k==="number")img(k,0)});
'''
