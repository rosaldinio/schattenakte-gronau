// ---------- Spielstatistik (nur mit Einwilligung) und Highscoreliste. Ohne config.js passiert nichts. ----------
const CFG=window.SA_CONFIG||{};
const secretKey=k=>{if(/^sb_secret/.test(k))return true;try{return JSON.parse(atob(k.split(".")[1])).role==="service_role"}catch(e){return false}};
const ONLINE=!!(CFG.url&&CFG.key)&&!secretKey(CFG.key);
const BASE=String(CFG.url||"").replace(/\/+$/,"")+"/rest/v1/";
const uuid=()=>crypto.randomUUID?crypto.randomUUID():"10000000-1000-4000-8000-100000000000".replace(/[018]/g,c=>(c^crypto.getRandomValues(new Uint8Array(1))[0]&15>>c/4).toString(16));
const api=(path,body,extra)=>fetch(BASE+path,{method:"POST",keepalive:true,headers:{apikey:CFG.key,"Content-Type":"application/json",...(CFG.key.startsWith("eyJ")?{Authorization:"Bearer "+CFG.key}:{}),...extra},body:JSON.stringify(body)});
const consent=()=>store.get("sa_consent",null);
let sending=false,since=Date.now();
async function flush(){if(sending||!ONLINE||!consent()?.ok)return;const q=store.get("sa_q",[]);if(!q.length)return;sending=true;let done=false;
 try{const batch=q.slice(0,50),r=await api("events",batch,{Prefer:"return=minimal"});
  // 400 = Datensatz ungültig: verwerfen, sonst bliebe die Schlange hängen
  if(r.ok||r.status===400){store.set("sa_q",store.get("sa_q",[]).slice(batch.length));done=true}}catch(e){}
 sending=false;if(done)flush()}
function ST(type,data={}){const c=consent();if(!ONLINE||!c?.ok)return;if(S&&!S.run){S.run=uuid();save()}
 const q=store.get("sa_q",[]);q.push({ts:new Date().toISOString(),player:c.id,run:S?.run||null,team:c.team||null,type,step:S?S.i:null,demo:!!S?.demo,data});store.set("sa_q",q.slice(-300));flush()}
addEventListener("online",flush);
const waited=()=>Math.round((Date.now()-since)/1000);
const esc=t=>String(t).replace(/[&<>"']/g,c=>"&#"+c.charCodeAt(0)+";");

async function drain(){for(let i=0;i<60;i++){if(!store.get("sa_q",[]).length)return true;flush();await new Promise(r=>setTimeout(r,200))}return false}
function privacyHTML(){return `<details><summary>Datenschutz</summary><div class="card mut">Verantwortlich: ${esc(CFG.kontakt||"(Kontakt fehlt noch)")}<br><br><b>Statistik (nur mit eurem Ja):</b> eine zufällige Spieler-ID, der freiwillige Teamname und Spielereignisse mit Uhrzeit (Start, Orte erreicht und gescannt, Rätsel, Hinweise, Ende). Keine Standortkoordinaten, keine Fotos. Zweck: das Spiel verbessern. Löschung spätestens nach 12 Monaten.<br><br><b>Highscore (nur wenn ihr euch eintragt):</b> Name, Punkte und Spielzeit sind für alle Spieler sichtbar. Zur Prüfung wertet der Server eure Spielereignisse aus; dafür braucht es das Ja zur Statistik.<br><br>Gespeichert wird bei Supabase als Dienstleister; dabei fällt technisch eure IP-Adresse an. Die Einwilligung könnt ihr jederzeit auf der Startseite widerrufen. Löschen lassen: Nachricht an den Kontakt${consent()?.id?` mit eurer ID <b style="word-break:break-all">${consent().id}</b>`:""}.</div></details>`}
function askConsent(go,force){if(!ONLINE||(consent()&&!force))return go();const el=$("#book");
 el.innerHTML=`<h2>Spielstatistik teilen?</h2><div class="card">Damit wir das Spiel verbessern können, würden wir gern erfassen, wie weit ihr kommt und wo es hakt. Keine Standortdaten, keine Fotos. Ihr könnt auch ohne spielen, nur mit Ja geht aber ein Eintrag in die Highscoreliste.</div><input id="team" maxlength="20" placeholder="TEAMNAME (FREIWILLIG)" autocomplete="off" value="${esc(consent()?.team||"")}"><button class="ghost" id="cyes">Ja, teilen</button><button class="ghost" id="cno">Nein, nicht teilen</button>${privacyHTML()}`;
 el.oncancel=e=>e.preventDefault();el.showModal();el.scrollTop=0;
 const set=ok=>{const id=consent()?.id||uuid();store.set("sa_consent",ok?{ok,id,team:$("#team").value.trim()}:{ok});if(!ok)store.set("sa_q",[]);el.oncancel=null;el.close();go()};
 $("#cyes").onclick=()=>set(true);$("#cno").onclick=()=>set(false)}

async function scoreList(box){box.innerHTML='<p class="mut ctr">Lade Liste …</p>';
 try{const r=await api("rpc/top_scores",{n:20});if(!r.ok)throw 0;const l=await r.json();
  box.innerHTML=l.length?`<ol class="hs">${l.map(x=>`<li${x.run===S?.run?' class="me"':""}><span>${esc(x.name)}</span><b>${x.points}</b>${x.minutes?`<small>${x.minutes} Min.</small>`:""}</li>`).join("")}</ol>`:'<p class="mut ctr">Noch steht niemand auf der Liste.</p>'}
 catch(e){box.innerHTML='<p class="mut ctr">Liste gerade nicht erreichbar.</p>'}}
function showScores(){const el=$("#book");el.innerHTML='<h2>Die besten Detektive</h2><div id="hsl"></div><button id="x">Schließen</button>';el.showModal();el.scrollTop=0;$("#x").onclick=()=>el.close();scoreList($("#hsl"))}
function highscoreEnd(){if(!ONLINE)return;const btn=$("#n"),box=document.createElement("div");box.className="card";btn.before(box);
 if(S.demo){box.innerHTML='<p class="mut ctr">Probeläufe vom Sofa zählen nicht für die Highscoreliste.</p><div id="hsl"></div>';return scoreList($("#hsl"))}
 if(!consent()?.ok){box.innerHTML='<p class="mut ctr">Eintragen geht nur, wenn ihr das Spiel mit geteilter Statistik spielt.</p><div id="hsl"></div>';return scoreList($("#hsl"))}
 box.innerHTML=`<b>Highscoreliste</b>${S.scored?"":`<p class="mut">Name, Punkte und Spielzeit sind für alle sichtbar.</p><input id="pname" maxlength="20" placeholder="SPIELERNAME" autocomplete="off"><button id="send">Eintragen</button>${privacyHTML()}`}<div id="hsl"></div>`;
 scoreList($("#hsl"));const b=$("#send");if(!b)return;
 b.onclick=async()=>{const name=$("#pname").value.trim();if(name.length<2)return toast("Der Name braucht mindestens 2 Zeichen.");b.disabled=true;
  try{if(!await drain())throw 0;const r=await api("rpc/submit_score",{p_run:S.run,p_name:name});if(!r.ok)throw 0;const res=await r.json();
   const msg={ok:"Eingetragen!",pruefung:"Eingetragen. Der Eintrag wird noch geprüft.",doppelt:"Dieser Lauf steht schon drin.",unvollstaendig:"Dieser Lauf wurde nicht vollständig erfasst und kann nicht gewertet werden."}[res];if(!msg)throw 0;
   S.scored=true;save();$("#pname").remove();b.remove();toast(msg);box.querySelector(".mut").textContent=msg;scoreList($("#hsl"))}
  catch(e){b.disabled=false;toast("Hat nicht geklappt. Habt ihr Netz? Versucht es gleich noch einmal.")}}}
function homeExtras(){if(!ONLINE)return;const c=consent(),after=$("#demo"),w=document.createElement("div");
 w.innerHTML=`<button class="ghost" id="hsb">Highscores</button>`;after.after(w);$("#hsb").onclick=showScores;
 const f=document.createElement("div");f.innerHTML=`<button class="ghost" id="stat">Statistik teilen: ${c?.ok?"an":"aus"}</button>${privacyHTML()}`;$(".scr").append(f);
 $("#stat").onclick=()=>askConsent(()=>home(),true);flush()}
