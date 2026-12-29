const swap=(txt,html)=>{const c=$$(".scr .card").find(e=>e.textContent.includes(txt));c.outerHTML=html};
const lead=t=>`<p class="mut ctr">${t}</p>`;
const wrapPZ=(k,fn)=>{const o=PZ[k];PZ[k]=s=>{o(s);fn()}};
wrapPZ("drawer",()=>swap("In den Deckel ist geritzt",lead("In den Deckel ist geritzt:")+sheet("holz",DECKEL)));
wrapPZ("archive",()=>swap("Elias’ Zettel klebt",lead("Elias’ Zettel klebt am Regal:")+sheet("elias","„Unser Jahr liegt im Kasten mit dieser Nummer: das Baujahr des ältesten Hauses der Stadt minus das Jahr, in dem Gronau Hansestadt wurde.“")));
wrapPZ("stones",()=>swap("Kinderzettel",lead("In Karls Brief lag ein Kinderzettel:")+sheet("karl","„Das Versteck öffnet sich für den, der weiß, welches Jahr die Steine tragen.“")));
wrapPZ("ledger",()=>{const b=$$(".scr .ledger"),d=document.createElement("div");d.className="ms p-buch rows";b[0].before(d);b.forEach(x=>d.append(x))});
wrapPZ("receipt",()=>$("#ord").classList.add("shreds"));
