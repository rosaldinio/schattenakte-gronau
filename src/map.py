LEAF='node_modules/leaflet/dist/'
ljs=open(LEAF+'leaflet.js').read(); lcss=open(LEAF+'leaflet.css').read()
assert '</script>' not in ljs
mjs='''// ---- Karte zum Ziel (OpenStreetMap) ----
let MAP=null,ME=null,HALO=null,TARGET=null;
function onPos(p){if(!MAP)return;const ll=[p.coords.latitude,p.coords.longitude];
 if(!ME){HALO=L.circle(ll,{radius:p.coords.accuracy,stroke:false,fillColor:"#4aa3ff",fillOpacity:.15}).addTo(MAP);ME=L.circleMarker(ll,{radius:8,color:"#fff",weight:3,fillColor:"#2b8cff",fillOpacity:1}).addTo(MAP).bindTooltip("Ihr");if(TARGET)MAP.fitBounds([ll,TARGET],{padding:[40,40],maxZoom:18})}
 else{ME.setLatLng(ll);HALO.setLatLng(ll).setRadius(p.coords.accuracy)}}
const demoPos=m=>{if(TARGET)onPos({coords:{latitude:TARGET[0]-m*.0000075,longitude:TARGET[1]-m*.000009,accuracy:8}})};
const _cleanup=cleanup;cleanup=()=>{_cleanup();if(MAP){MAP.remove();MAP=ME=HALO=TARGET=null}};
const _track=track;track=s=>{_track(s);const [name,la,ln]=PL[s.c],t=spots[s.c===4?0:s.c]||(la?{lat:la,lng:ln}:null);if(!t)return;
 $(".scr h2").insertAdjacentHTML("afterend",'<div class="map" id="map"></div>');
 $("#n").insertAdjacentHTML("beforebegin",`<a class="route" target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&destination=${t.lat},${t.lng}&travelmode=walking">🧭 Fußweg in Google Maps öffnen</a>`);
 TARGET=[t.lat,t.lng];MAP=L.map("map",{zoomControl:false,zoomAnimation:false}).setView(TARGET,17);
 L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'}).once("tileerror",()=>$("#map")?.insertAdjacentHTML("beforeend",'<div class="nomap">Kartenbild lädt nicht. Internet prüfen oder Google Maps nutzen.</div>')).addTo(MAP);
 L.circle(TARGET,{radius:RADIUS,color:"#b4232a",weight:2,fillColor:"#d4af6a",fillOpacity:.25}).addTo(MAP);
 L.circleMarker(TARGET,{radius:9,color:"#fff",weight:3,fillColor:"#b4232a",fillOpacity:1}).addTo(MAP).bindTooltip("Ziel",{permanent:true,direction:"top",offset:[0,-8]});
 if(S.demo)demoPos(90)};
'''
mcss='.map{height:290px;border-radius:14px;border:1px solid var(--line);margin:10px 0;position:relative;z-index:0;isolation:isolate;background:#1a2033}.map .leaflet-tile{filter:sepia(.35) brightness(.85) contrast(1.05)}.map~.radar{zoom:.55}.route{display:block;text-align:center;color:var(--gold2);padding:12px;margin:6px 0;text-decoration:none;border:1px solid var(--line);border-radius:12px}.nomap{position:absolute;inset:auto 10px 30px 10px;z-index:999;background:#0d111eee;color:#fff;padding:10px;border-radius:8px;font-size:13px}'
rep('<script>','<style>'+lcss+'</style>\n<script>'+ljs+'</script>\n<script>')
rep('show(m+" m","Genauigkeit ±"','onPos(p),show(m+" m","Genauigkeit ±"')
rep('show(m+" m","Vom Sofa aus");','show(m+" m","Vom Sofa aus");demoPos(m);')
rep('\nhome();\n</script>','\n'+mjs+'home();\n</script>')
rep('</style>\n</head>',mcss+'\n</style>\n</head>') if h.count('</style>\n</head>')==1 else None
globals()['mcss']=mcss
