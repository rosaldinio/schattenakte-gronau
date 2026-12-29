# Bedienung: Kopfleiste statt schwebender Knöpfe, Meldungen ohne Verdecken, Schritt-für-Schritt-Rätsel
def svg(d): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
BOOK=svg('<path d="M6 3h12v18H6a2 2 0 0 1 0-4h12"/><path d="M9 7h6M9 11h4"/>')
SPK=svg('<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 9q3 3 0 6M19 6q5 6 0 12"/>')
MUTE=svg('<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 9l6 6M22 9l-6 6"/>')
DOC=svg('<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>')
NAV=svg('<path d="M21 3L3 10l8 3 3 8z"/>')

# Kopfleiste
rep('<button id="snd" aria-label="Ton an oder aus">🔊</button>','<header id="hud"><span id="pts"></span><button id="nb" hidden>'+BOOK+'<span>Notizbuch</span></button><button id="snd" aria-label="Ton an oder aus">'+SPK+'</button></header>')
rep('<button id="nb" hidden>📓 Notizbuch</button>\n','')
rep('<p id="pts">★ ${points()} Punkte</p>`:""}${h}</section>`;$("#nb").hidden=title||!S}','`:""}${h}</section>`;$("#nb").hidden=title||!S;$("#pts").textContent=S&&!title?"★ "+points()+" Punkte":"";document.body.classList.toggle("home",title)}')
rep('$("#snd").textContent=muted?"🔇":"🔊";if(muted)',"$(\"#snd\").innerHTML=muted?'"+MUTE+"':'"+SPK+"';if(muted)")
rep('$("#snd").textContent=muted?"🔇":"🔊";\n',"$(\"#snd\").innerHTML=muted?'"+MUTE+"':'"+SPK+"';\n")
rep('$("#nb").onclick=()=>notebook();','$("#nb").onclick=()=>{$("#nb").classList.remove("new");notebook()};')
rep('S.notes.push(e);save();','S.notes.push(e);save();$("#nb").classList.add("new");')

# "Neu in euren Akten" steht im Textfluss und verdeckt nichts
a=h.index('let newsTimer;'); b=h.index('function render(){',a)
h=h[:a]+'''function announce(){const scrn=$(".scr");S.seen=S.seen||[];const neu=DOCS().filter(d=>S.i>=d[3]&&!S.seen.includes(d[0]));if(!neu.length||!scrn)return;neu.forEach(d=>S.seen.push(d[0]));save();
 const el=document.createElement("button");el.className="news";el.innerHTML=`'''+DOC+'''<span><small>Neu in euren Akten · antippen</small>${neu.map(d=>d[2]).join(" · ")}</span>`;el.onclick=()=>openDoc(neu[0][0]);
 (scrn.querySelector(".bar")||scrn.firstChild).insertAdjacentElement(scrn.querySelector(".bar")?"afterend":"beforebegin",el);$("#nb").classList.add("new");sound(880,.18,"triangle",.07);sound(1175,.3,"triangle",.07,.13);navigator.vibrate?.(60)}
'''+h[b:]
rep('if(STEPS[S.i])setTimeout(()=>!title&&S&&announce(),500);','')
rep('p:x=>{PZ[x.f](x);think(x.f)}})[s.k](s)}','p:x=>{PZ[x.f](x);think(x.f)}})[s.k](s);announce()}')
rep('$("#news").hidden=true;cleanup();','cleanup();')

# Startseite: Titel in einer Zeile, Knöpfe ohne Scrollen
rep('<h1>SCHATTEN<br>AKTE</h1>','<h1 class="title">SCHATTENAKTE</h1>')
a=h.index('<p class="ctr local">'); b=h.index('\n${S?`<button id="cont">',a); c=h.index('id="demo">',b); c=h.index('</button>',c)+9
h=h[:a]+h[b:c]+h[a:b]+h[c:]

# Anrede durchgehend "ihr"
for x,y in [('Dein bisheriger Spielstand','Euer bisheriger Spielstand'),('Deine gespeicherten Orte','Eure gespeicherten Orte'),('Deine Entscheidung','Eure Entscheidung'),
 ('Du liest die Quittung laut vor.','Ihr lest die Quittung laut vor.'),('Die Quittung schiebst du Elias','Die Quittung schiebt ihr Elias'),('wirst du nie erfahren','werdet ihr nie erfahren')]: rep(x,y)

# Symbole
rep('>👥 Personen</button>','>Personen</button>'); rep('>🔎 Hinweise</button>','>Hinweise</button>'); rep('>🗂️ Akten</button','>Akten</button')
rep('👥 Wer ist wer?','Wer ist wer?')
rep('🧭 Fußweg in Google Maps öffnen',NAV+' Fußweg in Google Maps öffnen')
rep('data-doc="${d[0]}">${d[1]} ${d[2]}','data-doc="${d[0]}">'+DOC+' ${d[2]}')

# Anklage: eine Frage pro Bildschirm
rep('''${Q.map((q,i)=>`<div class="card"><b>${q[0]}</b>${q[1].map((o,j)=>`<button class="opt" data-q="${i}" data-a="${j}">${o}</button>`).join("")}</div>`).join("")}<button id="ok">Anklage erheben</button>`);''',
'''<p class="kick" id="stepn"></p>${Q.map((q,i)=>`<div class="card" data-s="${i}"><b>${q[0]}</b>${q[1].map((o,j)=>`<button class="opt" data-q="${i}" data-a="${j}">${o}</button>`).join("")}</div>`).join("")}<div id="sumq"></div><button id="ok">Anklage erheben</button><button class="ghost" id="back">Zurück</button>`);
 let cur=0;const show=n=>{cur=n;const end=n===Q.length;$$("[data-s]").forEach((c,i)=>c.hidden=i!==n);$$(".scr .think,.scr .docs,.scr>.mut").forEach(e=>e.hidden=n>0);$("#stepn").textContent=end?"Antippen zum Ändern":`Frage ${n+1} von ${Q.length}`;$("#sumq").hidden=$("#ok").hidden=!end;$("#back").hidden=n===0;
  $("#sumq").innerHTML=end?Q.map((q,i)=>`<button class="opt" data-go="${i}"><span class="mut">${q[0]}</span><br><b>${q[1][pick[i]]}</b></button>`).join(""):"";$$("[data-go]").forEach(b=>b.onclick=()=>show(+b.dataset.go));window.scrollTo(0,0)};
 $("#back").onclick=()=>show(cur-1);later(()=>show(0),0);''')
rep('x.classList.toggle("sel",x===b));sound(480,.08)});','x.classList.toggle("sel",x===b));sound(480,.08);later(()=>{let n=0;while(n<Q.length&&pick[n]!==undefined)n++;show(n)},220)});')

# Konfrontation: erst Aussage, dann Beweis
rep('<div class="card"><b>So geht’s:</b><br>1. Wählt eine Aussage, die nicht stimmen kann.<br>2. Wählt darunter den Beweis dagegen.</div>','<div id="s1"><p class="mut ctr">Erst die Aussage wählen, die nicht stimmen kann. Danach den Beweis.</p>')
rep('<p class="kick" style="margin-top:22px">Schritt 2 · Womit widerlegt ihr das?</p>','</div><div id="s2" hidden><div class="card" id="sum" aria-live="polite"></div><button class="ghost" id="chg">Andere Aussage wählen</button><p class="kick" style="margin-top:22px">Schritt 2 · Womit widerlegt ihr das?</p>')
rep('<div class="card" id="sum" aria-live="polite"></div><button id="ok" disabled>Konfrontieren</button>`);','<button id="ok" class="sticky" disabled>Konfrontieren</button></div>`);const step=two=>{$("#s1").hidden=two;$("#s2").hidden=!two;window.scrollTo(0,0)};$("#chg").onclick=()=>step(false);')
rep('o.classList.toggle("sel",o===e));sound(480,.08);sum()});','o.classList.toggle("sel",o===e));sound(480,.08);sum();e.dataset.g==="a"&&later(()=>step(true),220)});')

# Sortieren durch Ziehen (Pfeile bleiben als Alternative)
rep('<div class="card row"><span>${items[k]}</span>','<div class="card row"><span class="grip" data-grip="${i}" aria-hidden="true"></span><span class="tx">${items[k]}</span>')
rep('sound(700,.04,"square",.02);draw()})};','''sound(700,.04,"square",.02);draw()});
 $$("[data-grip]").forEach(g=>g.onpointerdown=e=>{e.preventDefault();let i=+g.dataset.grip;const item=o[i];
  const row=g.closest(".row"),box=row.parentNode;
  const move=ev=>{const rows=$$("#ord .row");let j=rows.findIndex(r=>ev.clientY<r.getBoundingClientRect().bottom);if(j<0)j=rows.length-1;if(j===i)return;
   o.splice(i,1);o.splice(j,0,item);
   while(i<j){box.insertBefore(row.nextElementSibling,row);i++}while(i>j){box.insertBefore(row.previousElementSibling,row.nextSibling);i--}
   navigator.vibrate?.(15);sound(700,.04,"square",.02)};
  const up=()=>{removeEventListener("pointermove",move);removeEventListener("pointerup",up);removeEventListener("pointercancel",up);draw()};
  row.classList.add("drag");addEventListener("pointermove",move);addEventListener("pointerup",up);addEventListener("pointercancel",up)})};''')

CSS='''<style>
[hidden]{display:none!important}
.ic{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;vertical-align:-4px;flex:none}
#hud{position:fixed;top:0;left:0;right:0;z-index:4;display:flex;align-items:center;gap:8px;padding:calc(8px + env(safe-area-inset-top)) max(14px,calc(50% - 226px)) 8px;background:linear-gradient(#090c16 86%,#090c1600)}
#hud #pts{flex:1;margin:0;text-align:left;font:600 14px system-ui;color:var(--gold2)}
#nb,#snd{position:relative;inset:auto;width:auto;min-height:44px;min-width:44px;margin:0;padding:10px 12px;display:flex;align-items:center;justify-content:center;gap:7px;background:#141a2ae6;color:var(--gold2);border:1px solid var(--line);box-shadow:none;font-size:14px}
#nb.new:after{content:"";position:absolute;top:-3px;right:-3px;width:11px;height:11px;border-radius:50%;background:#e0454c;box-shadow:0 0 8px #e0454c}
body.home #hud{background:none;justify-content:flex-end;pointer-events:none}body.home #hud>*{pointer-events:auto}body.home #pts{display:none}
#app{padding-top:calc(68px + env(safe-area-inset-top));padding-bottom:32px}.scr{padding-bottom:12px!important}
body.home #app{padding-top:calc(60px + env(safe-area-inset-top))}
.docs{margin-bottom:14px}#stepn{margin-top:16px}
#toast{top:calc(8px + env(safe-area-inset-top));bottom:auto;transform:translate(-50%,-180%);font-size:14px;width:min(calc(100% - 20px),460px);min-height:48px;display:flex;align-items:center;justify-content:center}#toast.on{transform:translate(-50%,0)}
.news{display:flex;align-items:center;gap:12px;text-align:left;margin:0 0 14px;padding:11px 14px;background:#1b2133;color:var(--txt);border:1px solid var(--gold);box-shadow:0 0 20px #d4af6a44;font-size:14px}.news small{display:block;color:var(--gold2)}.news .ic{color:var(--gold2)}
.mut{color:#c3c9d8}.scr>.mut,.scr>.kick{text-shadow:0 1px 3px #000,0 0 10px #000}
button.ghost{background:#10162ad9}.docs button{display:flex;align-items:center;gap:8px;min-height:44px;border-color:var(--gold)}.route .ic{margin-right:4px}.route{background:#10162ad9}
h1.title{font-size:clamp(28px,9.4vw,44px)!important;letter-spacing:1px!important;white-space:nowrap;background:none!important;-webkit-text-fill-color:#f3dca6!important;color:#f3dca6!important;text-shadow:0 2px 16px #000,0 0 30px #ffc46b55;margin:6px 0!important}
body.home .wappen{width:88px;margin:12px auto}body.home #snd{opacity:.9}
.map{height:min(44vh,380px)}.map~.radar{zoom:1;width:auto;height:auto;margin:0;border:0;background:none;overflow:visible}.map~.radar:before{display:none}.map~.radar .dist{position:static;padding:4px 0}
.sticky:not(:disabled){position:sticky;bottom:calc(12px + env(safe-area-inset-bottom));z-index:3}
.row{gap:10px}.row .tx{flex:1}.row .grip{flex:0 0 30px!important;max-width:30px;min-width:30px;padding:0;margin:0;width:30px;height:44px;cursor:grab;touch-action:none;background:radial-gradient(circle,var(--gold2) 2px,transparent 2.6px) center/10px 10px;opacity:.75}
.row.drag{border-color:var(--gold2);box-shadow:0 0 18px #d4af6a88;transform:scale(1.02)}
.row .mv button{color:var(--gold2)!important;background:#141a2a!important}
</style>
'''
rep('<main id="app"></main>',CSS+'<main id="app"></main>')

# Vorlage: blasses Frontalfoto über dem Livebild zum Ausrichten
FRONT='{0:0,1:2,2:0,3:0,5:0,6:1}'  # je Ort das frontalste Referenzfoto
rep('<img src="${REFS[key][0]}" alt=""><span>Gesucht</span>`;cam.before(thumb);',
 '<img src="${REFS[key][front]}" alt=""><span>Gesucht</span>`;cam.before(thumb);\n const guide=document.createElement("img");guide.className="overlay";guide.alt="";guide.src=REFS[key][front];guide.hidden=true;cam.append(guide);\n const tog=document.createElement("button");tog.className="ghost";tog.id="tog";tog.hidden=true;tog.textContent="Vorlage ausblenden";shot.after(tog);tog.onclick=()=>{guide.hidden=!guide.hidden;thumb.hidden=!guide.hidden;tog.textContent=guide.hidden?"Vorlage einblenden":"Vorlage ausblenden"};\n v.addEventListener("playing",()=>{if(done)return;guide.hidden=tog.hidden=false;thumb.hidden=true;info.textContent="Haltet das Handy so, dass sich die blasse Vorlage mit eurem Ziel deckt. Bitte keine Personen aufnehmen."},{once:true});')
rep('info=shot.parentElement.querySelector("p.mut");','info=shot.parentElement.querySelector("p.mut"),front=('+FRONT+')[key]||0;')
rep('done=true;shot.disabled=true;','done=true;guide.hidden=tog.hidden=true;shot.disabled=true;')
rep('<main id="app"></main>','<style>.cam img.overlay{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:.3;pointer-events:none;z-index:1}.cam b{z-index:2}.cam{max-height:60vh;width:100%}</style>\n<main id="app"></main>')
