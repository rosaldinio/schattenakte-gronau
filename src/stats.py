# Statistik und Highscore einhängen
rep('\nhome();\n</script>','\n'+open('stats.js').read()+'home();\n</script>')
rep('<main id="app"></main>','<style>.hs{margin:10px 0 0 26px;padding:0}.hs li{padding:6px 0;border-bottom:1px solid var(--line)}.hs li span{display:inline-block;max-width:55%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;vertical-align:bottom}.hs li b{float:right;color:var(--gold2)}.hs li small{float:right;margin-right:12px;opacity:.65;font-weight:400}.hs li.me{color:var(--gold2);font-weight:700}</style>\n<main id="app"></main>\n<script src="config.js"></script>')
# Start: erst fragen, dann spielen
rep('const start=demo=>{S=fresh(demo);save();title=false;sound(220,.6,"triangle");render()};','const start=demo=>askConsent(()=>{S=fresh(demo);S.run=uuid();save();title=false;ST("start");sound(220,.6,"triangle");render()});')

# Ereignisse
rep('const s=STEPS[S.i];if(!s)return end();','const s=STEPS[S.i];if(!s)return end();ST("schritt",{k:s.k,f:s.f,c:s.c});')
rep('$("#n").onclick=()=>track(s)}','$("#n").onclick=()=>{since=Date.now();ST("ziel_gestartet",{c:s.c});track(s)}}')
rep('n.onclick=$("#skip").onclick=()=>scan(s);','n.onclick=()=>scan(s);$("#skip").onclick=()=>{ST("gps_uebersprungen",{c:s.c,sek:waited()});scan(s)};')
rep('hit=true;n.disabled=false;win()}','hit=true;n.disabled=false;win();ST("gps_erreicht",{c:s.c,sek:waited(),genauigkeit:Math.round(p.coords.accuracy)})}')
rep('e=>{if(e.code!==1)return;sk();','e=>{if(e.code!==1)return;ST("gps_verweigert",{c:s.c});sk();')
rep('info=shot.parentElement.querySelector("p.mut"),front=','info=shot.parentElement.querySelector("p.mut"),opened=(since=Date.now(),ST("scan_start",{c:s.c})),front=')
rep('done=true;guide.hidden=tog.hidden=true;','done=true;ST("scan_erkannt",{c:s.c,sek:waited()});guide.hidden=tog.hidden=true;')
rep('b.onclick=next;shot.after(b)','b.onclick=()=>{ST("scan_uebersprungen",{c:s.c,sek:waited()});next()};shot.after(b)')
rep('function solved(s,msg){','function solved(s,msg){ST("raetsel_geloest",{f:STEPS[S.i].f});')
rep('n===Q.length?next():','n===Q.length?(ST("raetsel_geloest",{f:"accuse"}),next()):')
rep('const fail=m=>{S.errors++;save();','const fail=m=>{S.errors++;save();ST("raetsel_fehler",{f:STEPS[S.i].f});')
rep('S.hints++;save();','S.hints++;save();ST("hinweis",{f:key,nr:n+1});')
rep('function end(){','function end(){if(!S.ended){S.ended=Date.now();save();ST("ende",{punkte:points(),hinweise:S.hints,fehler:S.errors,minuten:Math.round((S.ended-S.t0)/60000),wahl:S.end})}')
rep('$("#n").onclick=()=>{S=null;store.set("sa2",null);home()}}','$("#n").onclick=()=>{S=null;store.set("sa2",null);home()};highscoreEnd()}')
rep('$("#start").onclick=()=>begin(false);','homeExtras();$("#start").onclick=()=>begin(false);')

# Nur noch ein Modus: kein Sofa-Knopf, keine alten Sofa-Spielstände
rep('>Neuer Fall (vor Ort)</button><button class="ghost" id="demo">Neuer Fall vom Sofa aus</button>','>Neuer Fall</button>')
rep('$("#demo").onclick=()=>begin(true);','')
rep('after=$("#demo")','after=$("#start")')
rep('home();\n</script>','if(S?.demo){S=null;store.set("sa2",null)}\nhome();\n</script>')

# Startseite entrümpelt: kein "Fall neu starten", kein Spielleiter-Menü, keine selbst gesetzten Orte
rep('<button class="ghost" id="restart">↺ Fall neu starten</button>','')
a=h.index('<details><summary>Spielleiter</summary>'); b=h.index('</details>',a)+len('</details>'); h=h[:a]+h[b:]
rep('const spots=store.get("sa_spots2",{});','const spots={};')

# Titelseite: Wappen zwischen Ort und Falltitel
a=h.index('<div class="case">Die stehenden Uhren</div>'); b=h.index('<img class="wappen"',a); c=h.index('>',b)+1
h=h[:a]+h[b:c]+h[a:b]+h[c:]

# Spielzeit zählt mit (gleiche Werte wie in supabase/setup.sql)
rep('const START=1000,HINT=60,MISS=25;','const START=1000,HINT=60,MISS=25,FREI=60,PROMIN=2,ZMAX=400;\nconst zeitAbzug=m=>Math.min(ZMAX,Math.max(0,m-FREI)*PROMIN);')
rep('const min=Math.max(1,Math.round((Date.now()-S.t0)/60000)),score=points(),','const min=Math.max(1,Math.round((S.ended-S.t0)/60000)),zeit=zeitAbzug(min),score=Math.max(0,points()-zeit),')
rep('<br>Spielzeit ${min} Minuten (zählt nicht)','<br>Spielzeit ${min} Minuten = −${zeit}')
rep('jeder Fehlversuch 25. Am Ende','jeder Fehlversuch 25. Die erste Stunde ist frei, danach kostet jede Minute 2 (höchstens 400). Am Ende')
rep('Ein Stadtkrimi an echten Orten:','Ein Mini-Stadtkrimi an echten Orten:')
rep('<main id="app"></main>','<style>.case{margin-top:0!important;margin-bottom:14px!important}</style>\n<main id="app"></main>')
