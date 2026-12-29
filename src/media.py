import base64,io,sys,glob
from PIL import Image,ImageOps
U='bilder/'
def load(n): return ImageOps.exif_transpose(Image.open(U+n)).convert('RGB')
def uri(im,w,q=80):
    im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def crop(im,box,base): # box in Koordinaten der Vorschaugröße
    s=im.width/base; return im.crop(tuple(round(v*s) for v in box))
P=load('986b8f05-image.jpg'); D=load('d343fe58-image.jpg'); F=load('be53791d-image.jpg')
face={}
for k,(cx,cy,r) in dict(nora=(322,290,260),milan=(966,290,260),hall=(1610,295,260),hedda=(2254,295,260),elias=(322,935,265),karl=(966,935,250),gerd=(1610,935,250)).items():
    face[k]=uri(crop(P,(cx-r,cy-r,cx+r,cy+r),2576),320)
pap={k:uri(crop(D,b,2352),600,72) for k,b in dict(elias=(106,44,676,742),karl=(890,44,1464,745),quit=(1700,50,2228,738),buch=(396,872,716,1466),env=(828,905,1522,1437),holz=(1616,838,2304,1516)).items()}
foto=uri(F,1100,82)
def font(p): return 'data:font/woff2;base64,'+base64.b64encode(open(glob.glob(f'node_modules/@fontsource/{p}/files/{p}-latin-400-normal.woff2')[0],'rb').read()).decode()
css=''.join(f'@font-face{{font-family:{n};src:url({font(p)}) format("woff2");font-display:block}}' for n,p in [('hElias','homemade-apple'),('hKarl','reenie-beanie'),('hGerd','petit-formal-script'),('hRitz','caveat')])
css+=''.join(f'.p-{k}{{background-image:url({v})}}' for k,v in pap.items())
css+='''.ms{background-size:100% 100%;color:#1d2440;padding:30px 24px;margin:12px 0;border-radius:3px;box-shadow:0 12px 30px #000a;text-align:left;text-shadow:none}.ms p{margin:0 0 14px}
.p-elias{font:15px/2.1 hElias,cursive;color:#1b2550}.p-karl{font:25px/1.45 hKarl,cursive;color:#2b2015}.p-quit{font:14px/2.2 hElias,cursive;color:#241a10;padding:36px 26px}
.p-buch{font:16px/1.7 hGerd,cursive;color:#20160c;padding:30px 28px}.p-env{font:14px/1.35 hElias,cursive;text-align:center;aspect-ratio:1.3;display:flex;align-items:flex-end;justify-content:center;padding:0 20px 8px}
.p-holz{font:26px/1.4 hRitz,cursive;color:#e8c99a;text-shadow:0 -1px 1px #000,0 1px 0 #ffffff33;text-align:center;padding:34px 26px}
.pencil{font:27px/1.35 hRitz,cursive;letter-spacing:0;color:#4f4f55;opacity:.95;transform:rotate(-1.5deg);margin-top:22px;border-top:1px dashed #6b645866;padding-top:10px}.pencil small{display:block;font-size:19px}
.ms.cipher{font-size:36px;letter-spacing:3px;text-align:center;padding:44px 24px}.ms .mut,.paper .ms .mut{color:#5a4630;font-size:.85em}
.card:has(>.ms){background:none;border:0;padding:0;box-shadow:none}img.portrait{object-fit:cover;display:block}
.foto{width:100%;display:block;border-radius:4px;transform:rotate(-1.2deg);box-shadow:0 12px 30px #000a;margin:10px 0;cursor:zoom-in}'''
js='''// ========== Bilder und Handschriften ==========
const FACE=%s,FOTO="%s";
face=(w,size=64)=>`<img class="portrait" width="${size}" height="${size}" src="${FACE[w]}" alt="" style="border-color:${INFO[w][2]}">`;
const sheet=(k,h,x="")=>`<div class="ms p-${k} ${x}">${h}</div>`;
const fotoImg=()=>`<img class="foto" src="${FOTO}" alt="Elias, Karl und Gerd 1961 mit dem Ratskelch unter dem Kirchturm">`;
const DECKEL="Vier Ziffern, keine zweimal.<br>Zusammen geben sie achtzehn.<br>Die letzte ist doppelt so groß wie die erste.<br>Die zweite ist so groß wie die erste und die letzte zusammen.";
const _docs=DOCS;DOCS=()=>_docs().map(d=>{const h={
 brief:()=>sheet("elias",brief()),
 deckel:()=>sheet("holz",DECKEL),
 foto:()=>fotoImg()+`<p><i>Rückseite:</i></p>`+sheet("karl","Unter dem Turm haben wir uns geschworen,<br>nie zu lügen."),
 karl:()=>sheet("karl",vg(KARL,"KELCH",1)+(S.i>STEPS.findIndex(s=>s.f==="vigenere")?`<div class="pencil"><small>entschlüsselt (KELCH):</small>Ich war es nicht.<br>Lies das Schlüsselbuch.<br>Gerd ging zweimal.</div>`:""),"cipher")+`<p><i>„Du weißt, woraus wir nie getrunken haben.“</i></p>`,
 qu:()=>sheet("quit",d[4]),
 buch:()=>sheet("buch",d[4])}[d[0]];return h?[d[0],d[1],d[2],d[3],h()]:d});
const _text2=text;text=s=>{_text2(s);const c=$$(".scr .card");
 if(s.h==="Der Brief"){c[0].insertAdjacentHTML("beforebegin",sheet("elias",brief()));c.forEach(e=>e.remove())}
 if(s.h==="Die Werkstatt")c[c.length-1].insertAdjacentHTML("afterend",sheet("env","An die Detektei.<br>Nicht an die Polizei.<br>Noch nicht."))};
const _travel2=travel;travel=s=>{_travel2(s);if(s.h==="Die Besucher")$(".scr h2").insertAdjacentHTML("afterend",fotoImg())};
addEventListener("click",e=>{if(!e.target.matches("img.foto"))return;const d=document.createElement("dialog");d.style.cssText="max-width:100vw;max-height:100vh;width:100vw;padding:8px;background:#000;border:0";d.innerHTML=`<img src="${FOTO}" style="width:100%%" alt="">`;d.onclick=()=>{d.close();d.remove()};document.body.append(d);d.showModal()});
''' % ('{'+','.join(f'{k}:"{v}"' for k,v in face.items())+'}',foto)
h=open('v14.html').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a)); h=h.replace(a,b)
rep('const DOCS=()=>[','let DOCS=()=>[')
# Karls Brief im Rätsel
rep('<div class="card"><p class="code" style="font-size:18px">${C}</p></div>','<div class="ms p-karl cipher">${C}</div>')
rep('\nhome();\n</script>','\n'+js+'home();\n</script>')
rep('</style>',css+'\n</style>')
rep('\nhome();\n</script>','\n'+open('pz.js').read()+'home();\n</script>')
rep('</style>',""".ms.rows{padding:14px 12px}.ms.rows .opt.ledger{background:none;border:0;border-bottom:1px dashed #6b5a3a66;border-radius:0;color:#20160c;font:15px/1.6 hGerd,cursive;margin:0;padding:12px 6px}.ms.rows .opt .mut{color:#5a4630}.ms.rows .opt:active{background:#8a6a2f33}
#ord.shreds .row{background-image:url("""+pap['quit']+""");background-size:cover;color:#241a10;font:13px/2 hElias,cursive;border:0;border-radius:2px;clip-path:polygon(0 8%,9% 0,37% 6%,66% 0,100% 5%,98% 52%,100% 95%,73% 100%,41% 94%,12% 100%,0 92%,2% 48%);padding:14px 12px}
#ord.shreds .ghost{color:#3a2a14;border-color:#3a2a1455}
</style>""")
rep("Elias hat mir keine Nummer gegeben, sondern eine Rechnung.","Noras Bekannte schließt auf und sagt: „Herr Thorn war letzte Woche hier. Er hat etwas ans Regal geklebt, falls jemand nach 1962 fragt.“ Ein Zettel in seiner Handschrift. Eine Kastennummer steht nicht darauf, nur eine Rechenaufgabe.")
exec(open('chron.py').read())
rep('\nhome();\n</script>','\n'+cjs+'home();\n</script>')
rep('</style>',ccss+'\n.card:has(>.chron),.card:has(>.chron-long){background:none;border:0;padding:0;box-shadow:none}\n</style>')
exec(open('paint.py').read())
rep('\nhome();\n</script>','\n'+pjs+'home();\n</script>')
rep('#scene svg{width:100%;height:100%;display:block}','#scene canvas{width:100%;height:100%;display:block;object-fit:cover;object-position:50% 0}#scene .layer{will-change:transform,opacity;backface-visibility:hidden}')
rep('#cine svg{','#cine canvas{object-fit:cover;object-position:50% 0;will-change:transform;')
rep('addEventListener("pointermove",e=>$("#scene").style.translate=`${(e.clientX/innerWidth-.5)*-14}px ${(e.clientY/innerHeight-.5)*-8}px`);','addEventListener("pointermove",e=>e.pointerType==="mouse"&&($("#scene").style.translate=`${(e.clientX/innerWidth-.5)*-14}px ${(e.clientY/innerHeight-.5)*-8}px`));')
rep('</style>','.card{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}\n</style>')
exec(open('wappen.py').read())
rep('<p class="kick">Gronau · Die stehenden Uhren</p>${seal}','<div class="town">Gronau (Leine)</div><div class="case">Die stehenden Uhren</div><img class="wappen" src="'+wappen+'" alt="Wappen der Stadt Gronau (Leine)"><p class="ctr local">Ein Stadtkrimi an echten Orten:<br>Marktplatz · St. Matthäi · Engelbrechten’scher Hof<br>Wachturm · Bockhof II · Schäferhof</p>')
rep('Alle Personen und Ereignisse sind erfunden.','Alle Personen und Ereignisse sind erfunden.<br>Kein offizielles Angebot der Stadt Gronau (Leine).')
rep('</style>','#cine h1{animation:none!important;background:none!important;-webkit-text-fill-color:var(--gold2);color:var(--gold2);filter:none!important;text-shadow:0 2px 14px #000!important}.town{font:700 27px Georgia,serif;letter-spacing:3px;text-transform:uppercase;text-align:center;color:var(--gold2);margin:8px 0 2px;text-shadow:0 2px 12px #000}.local{font-size:14px;line-height:1.7;text-shadow:0 1px 8px #000}\n</style>')
rep('</style>','.wappen{display:block;width:120px;margin:16px auto;filter:drop-shadow(0 0 22px #ffc46b66) drop-shadow(0 10px 14px #000a)}\n</style>')
rep('</style>','.case{font:italic 700 clamp(26px,8vw,36px)/1.15 Georgia,serif;color:#fff1cf;text-align:center;margin:10px 0 0;text-shadow:0 0 18px #ffc46b66,0 2px 10px #000}\n</style>')
rep('M${x} ${y}l${-r*.5} ${-r*.3}M${x} ${y}l${r*.62} ${-r*.36}','M${x} ${y}l${-r*.47} ${-r*.17}M${x} ${y}l${-r*.65} ${r*.375}')
rep('stroke="#1b1208" stroke-width="2"/>`;','stroke="#1b1208" stroke-width="2.4" stroke-linecap="round"/><path d="M${x} ${y-r*.82}v${r*.16}M${x} ${y+r*.82}v${-r*.16}M${x-r*.82} ${y}h${r*.16}M${x+r*.82} ${y}h${-r*.16}" stroke="#5a3b1e" stroke-width="1.6"/><circle cx="${x}" cy="${y}" r="2" fill="#1b1208"/>`;')
rep('if(!muted&&curScene==="workshop"&&!document.hidden)sound(k++%2?1900:1500,.025,"square",.012)','')
h=h.replace('["Gedenkstein am Marktplatz",52.0844,9.7756]','["Gedenkstein am Marktplatz",52.0844567,9.7756628]')
rep('["Turm von St. Matthäi",52.0844,9.7756]','["Turm von St. Matthäi",52.0846221,9.7763169]')
rep('["Stadtmuseum (Engelbrechten’scher Hof)",null,null]','["Stadtmuseum (Engelbrechten’scher Hof)",52.0858200,9.7752182]')
rep('["Wachturm am Ende der Burgstraße",null,null]','["Wachturm am Ende der Burgstraße",52.0824421,9.7768819]')
for a_,b_ in [
 ('["Schäferhof, Am Schäferhof 8",null,null]','["Winckeler-Haus, Hauptstraße 15",52.0840778,9.7751307]'),
 ('"Der Schäferhof war ein Hof für Burgmannen am Südwall. Sein Name kommt von einer späteren Schäferei."','"Der Wappenstein über der alten Hofdurchfahrt nennt den Amtsschreiber Paul Winckeler und Anna Catharina Sievers. Er saß ursprünglich über der Haustür."'),
 ('ein Versteck am Schäferhof.','ein Versteck an dem alten Haus mit dem Wappenstein in der Hauptstraße.'),
 ('Aus dem Versteck am Schäferhof.','Aus dem Versteck am Winckeler-Haus.'),
 ('vom Schäferhof gefolgt','von der Hauptstraße gefolgt'),
 ('Bockhof II · Schäferhof','Bockhof II · Winckeler-Haus'),
 ('>Die Wappensteine</h2>','>Der Wappenstein</h2>'),
 ('welches Jahr die Steine tragen.</b>','welches Jahr der Stein trägt.</b>'),
 ('Schaut euch die Wappensteine am Schäferhof an. Bleibt auf öffentlichem Grund.','Sucht den Wappenstein über der alten Hofdurchfahrt, Hauptstraße 15. Nur schauen, vom Gehweg aus.'),
 ('==="1557"','==="1707"'),
 ('Hinter einem losen Stein steckt eine Blechdose, darin eine Gepäckmarke.','Das Kinderversteck gibt nach all den Jahren eine Blechdose frei, darin eine Gepäckmarke.'),
 ('"Sucht die Steine mit den Wappen.","Es ist ein Jahr aus der Mitte des 16. Jahrhunderts.","Die Steine tragen die Jahreszahl 1557."','"Schaut über die alte Hofdurchfahrt.","Es ist ein Jahr kurz nach 1700.","Der Stein trägt die Jahreszahl 1707."'),
 ('welches Jahr die Steine tragen.“','welches Jahr der Stein trägt.“')]:
    assert a_ in h,a_
    h=h.replace(a_,b_)
h=h.replace('Junkernstraße 7",52.0856,9.7769]','Junkernstraße 7",52.0855379,9.7767018]')
exec(open('map.py').read())
if mcss not in h: h=h.replace('</body>','<style>'+mcss+'</style>\n</body>',1)
exec(open('rec.py').read())
# kleiner Zielradius; Überspringen erst, wenn GPS wirklich hakt
rep('const RADIUS=40;','const RADIUS=3;')
rep('p.coords.accuracy<=80&&!hit','p.coords.accuracy<=25&&!hit')
rep('<button class="ghost" id="skip">Wir stehen davor (ohne GPS)</button>','<button class="ghost" id="skip" style="display:none">GPS hakt? Wir stehen davor</button>')
rep('n.onclick=$("#skip").onclick=()=>scan(s);','n.onclick=$("#skip").onclick=()=>scan(s);const sk=()=>{const e=$("#skip");e&&(e.style.display="")};let near=false;')
rep('return show("?","Ziel noch nicht vermessen");','return sk(),show("?","Ziel noch nicht vermessen");')
rep('return show("✕","GPS braucht HTTPS");','return sk(),show("✕","GPS braucht HTTPS");\n if(!S.demo)later(sk,180000);')
rep('if(m<=RADIUS&&','if(m<=40&&!near){near=true;later(sk,45000)}if(m<=RADIUS&&')
rep('()=>show("✕","Standort nicht freigegeben"),{enableHighAccuracy:true})','e=>{if(e.code!==1)return;sk();show("✕","Standort nicht freigegeben")},{enableHighAccuracy:true})')
assert '52.0855379,9.7767018' in h
h=h.replace('52.0855379,9.7767018','52.0855416,9.7767112')  # Bockhof II, neu vermessen
# Gedenkstein abgebaut (Bauarbeiten an der Kirche) -> Glockenspiel
assert h.count('["Gedenkstein am Marktplatz",52.0844567,9.7756628]')==2
h=h.replace('["Gedenkstein am Marktplatz",52.0844567,9.7756628]','["Glockenspiel",52.0846477,9.7752015]')
rep('"Auf dem Marktplatz an St. Matthäi erinnert ein Gedenkstein an den 700. Geburtstag der Stadt."','"Das Glockenspiel an der Ecke des Bürgerbüros stiftete das Überlandwerk Leinetal zu seinem hundertjährigen Bestehen (1903–2003)."')
rep('"Zurück am Markt, wo alles begann."','"Zurück am Glockenspiel, wo alles begann."')
rep('Nora Thorn trifft euch am Markt,','Nora Thorn trifft euch am Glockenspiel,')
rep('alle an den Gedenkstein zu rufen,','alle zum Glockenspiel zu rufen,')
rep('Marktplatz · St. Matthäi','Glockenspiel · St. Matthäi')
rep('path("M170 455l6-62q24-22 48 0l6 62z","#3b4464")+path("M176 393q24-22 48 0","none",\'stroke="#dfe8ff" stroke-width="5"\')+rect(184,406,32,3,"#111728")+rect(186,416,28,3,"#111728")',
    'rect(196,262,8,193,"#2c3450")+path("M197 262h6l-3-16z","#2c3450")+[[292,9],[332,11],[374,13]].map(([y,r])=>rect(200-r*3,y-r-9,r*6,5,"#3b4464")+[-2,0,2].map(k=>path(`M${200+k*r*1.15-r} ${y+4}q${r*.35} ${-r*.5} ${r*.35} ${-r*.9}a${r*.65} ${r*.65} 0 0 1 ${r*1.3} 0q0 ${r*.4} ${r*.35} ${r*.9}z`,"#8a7a55")).join("")).join("")')
h=h.replace('"sa_spots"','"sa_spots2"')  # alte, selbst gespeicherte Gedenkstein-Position verwerfen
exec(open('ux.py').read())
exec(open('stats.py').read())
open('../index.html','w').write(h)
print(len(h)//1024,'KB')
