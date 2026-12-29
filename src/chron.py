C=load('a6b536fa-image.jpg'); C=C.resize((1663,round(1663*C.height/C.width)),Image.LANCZOS)
tall=Image.new('RGB',(1663,330+800+C.height-1650)); tall.paste(C.crop((0,0,1663,330)),(0,0)); tall.paste(C.crop((0,850,1663,1650)),(0,330)); tall.paste(C.crop((0,1650,1663,C.height)),(0,1130))
page=uri(C,720,80); long=uri(tall,720,80)
ccss=f'@font-face{{font-family:hChron;src:url({font("im-fell-english")}) format("woff2");font-display:block}}'
ccss+=f'.chron{{container-type:inline-size;position:relative;width:100%;aspect-ratio:1663/{C.height};background:url({page}) center/100% 100%;color:#2a1c0c;font-family:hChron,Georgia,serif;text-align:left;text-shadow:none;margin:12px 0;filter:drop-shadow(0 12px 18px #000a)}}'
ccss+='''.chron .ini{position:absolute;left:20.6%;top:19.6%;width:15.6%;height:11.6%;display:flex;align-items:center;justify-content:center;font-size:11cqw;color:#7a2a16}
.chron .hd{position:absolute;left:43%;right:10%;top:20%;font-size:5.6cqw;line-height:1.2}.chron ul{position:absolute;left:15%;right:10%;top:37%;list-style:none;margin:0;padding:0;font-size:4.2cqw;line-height:1.25}
.chron li{display:flex;gap:3cqw;margin-bottom:2cqw}.chron li b{font-weight:400;color:#7a2a16;min-width:10cqw;font-size:4.8cqw}'''
ccss+=f'.chron-long{{border-style:solid;border-width:71px 37px 121px 45px;border-image:url({long}) 143 74 243 91 fill stretch;color:#2a1c0c;font:16px/1.45 hChron,Georgia,serif;text-align:left;text-shadow:none;margin:12px 0}}.chron-long p{{margin:0 0 12px}}.chron-long b{{font-weight:400;color:#7a2a16;font-size:17px}}'
cjs='''// ---- Stadtchronik ----
const YEARS=[[1298,"Gronau wird erstmals urkundlich erwähnt."],[1427,"Beitritt zum Städtebund, Gronau wird Hansestadt."],[1590,"Bau des Engelbrechten’schen Hofs, heute das älteste erhaltene Gebäude."],[1703,"Stadtbrand."],[1795,"Abermals Stadtbrand."]];
const chronPage=()=>`<div class="chron"><span class="ini">G</span><div class="hd">Chronik der Stadt Gronau an der Leine</div><ul>${YEARS.map(y=>`<li><b>${y[0]}</b><span>${y[1]}</span></li>`).join("")}</ul></div>`;
const _docs3=DOCS;DOCS=()=>_docs3().map(d=>d[0]!=="chron"?d:[d[0],d[1],d[2],d[3],(S.i>=STEPS.findIndex(s=>s.f==="archive")?chronPage():"")+`<div class="chron-long">${d[4]}</div>`]);
wrapPZ("archive",()=>swap("Aus der Stadtchronik",chronPage()));
'''
