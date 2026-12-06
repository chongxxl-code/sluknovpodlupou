const mapT={cs:{nav:'Mapa',tag:'03 / Kartografie',title:'Město na mapě.',intro:'Projděte se po skutečných definičních čarách ulic. Historické názvy jsou přiřazeny k dnešní geometrii, nikoli rekonstrukcí mapy z roku 1945.',load:'Načíst mapu',reload:'Obnovit mapu',modern:'Dnešní ulice',historic:'Stopy roku 1945',parts:'Části města',select:'Vyberte ulici',placeholder:'— Vyberte ulici —',empty:'Načtěte geografická data z ČÚZK.',loading:'Načítám data ČÚZK…',error:'Mapová služba není dostupná. Zkuste obnovit mapu nebo otevřete oficiální mapu ČÚZK.',legend:'Tmavá: dnešní ulice. Rumělková: předběžná historická vazba v režimu 1945. Šedá: ostatní ulice. Body: části města.',none:'Vyberte ulici v seznamu nebo přímo na mapě.',missing:'Geometrie této ulice není načtena nebo v odpovědi chybí.',history:'Archivní pojmenování (1945)',nohistory:'Historický název zatím nezpracován.',external:'Oficiální mapa ČÚZK',loaded:'Načtené ulice',partial:'Některé geometrie nebo doplňkové vrstvy chybějí.',show:'Zobrazit na mapě',zoom:'Mapa ulic, šipky posouvají mapu, + a − mění měřítko.'},de:{nav:'Karte',tag:'03 / Kartografie',title:'Die Stadt auf der Karte.',intro:'Erkunden Sie die tatsächlichen Straßenachsen. Historische Namen sind der heutigen Geometrie zugeordnet, keine Rekonstruktion der Karte von 1945.',load:'Karte laden',reload:'Karte aktualisieren',modern:'Heutige Straßen',historic:'Spuren von 1945',parts:'Ortsteile',select:'Straße auswählen',placeholder:'— Straße auswählen —',empty:'Geodaten von ČÚZK laden.',loading:'ČÚZK-Daten werden geladen…',error:'Der Kartendienst ist nicht verfügbar. Erneut versuchen oder die offizielle Karte öffnen.',legend:'Dunkel: heutige Straßen. Rot: vorläufige historische Zuordnung im Modus 1945. Grau: weitere Straßen. Punkte: Ortsteile.',none:'Wählen Sie eine Straße in der Liste oder auf der Karte.',missing:'Die Geometrie dieser Straße wurde nicht geladen oder fehlt.',history:'Archivname (1945)',nohistory:'Historischer Name noch nicht erfasst.',external:'Offizielle Karte ČÚZK',loaded:'Geladene Straßen',partial:'Einige Geometrien oder Zusatzebenen fehlen.',show:'Auf Karte zeigen',zoom:'Straßenkarte, Pfeiltasten zum Verschieben, + und − zum Zoomen.'}};
const mapBase='https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/MapServer';
const mapSnapshot=__GEO__;
let mapOrigin='snapshot';
let mapData=mapSnapshot,mapState='ready',mapMode='modern',mapSelected='',mapView=[0,0,800,520],mapFull=[0,0,800,520],mapGroups=new Map(),mapDrag=null,mapMoved=false;
const S='http://www.w3.org/2000/svg';const svgNode=(n,a={})=>{const x=document.createElementNS(S,n);for(const [k,v] of Object.entries(a))x.setAttribute(k,v);return x};
function mapText(){const t=mapT[lang];for(const [id,k] of Object.entries({navmap:'nav',maptag:'tag',maptitle:'title',mapintro:'intro',mapmodern:'modern',maphistoric:'historic',mappartlabel:'parts',mapselectlabel:'select',maplegend:'legend',mapexternal:'external'}))set(id,t[k]);set('mapload',mapData?t.reload:t.load);el('atlasmap').setAttribute('aria-label',t.zoom);syncPicker();el('mapload').disabled=mapState==='loading';set('mapempty',mapState==='loading'?t.loading:mapData?'':mapState==='error'?t.error:t.empty);set('mapstatus',mapState==='loading'?t.loading:mapData?`${t.loaded}: ${mapGroups.size} / ${atlas.streets.length}. ${mapOrigin==='snapshot'?(lang==='cs'?'Snímek ČÚZK':'ČÚZK-Datenstand')+' '+mapSnapshot.retrieved:(lang==='cs'?'Živá data ČÚZK':'Live-Daten des ČÚZK')}. ${mapState==='error'?(lang==='cs'?'Obnova se nezdařila. Zobrazen je poslední úplný stav.':'Aktualisierung fehlgeschlagen. Der letzte vollständige Stand bleibt sichtbar.'):''}`:'');set('mapcity',lang==='cs'?'Centrum':'Zentrum');set('mapreset',lang==='cs'?'Celé území':'Gemeindegebiet');set('map-info-title',lang==='cs'?'Podklad a aktualizace':'Kartengrundlage und Aktualisierung');set('mapintro',lang==='cs'?'Od zámku k nádraží. Vyberte ulici nebo se podívejte, jak se jmenovala dříve.':'Vom Schloss zum Bahnhof. Wählen Sie eine Straße oder entdecken Sie ihren früheren Namen.');set('maplegend',lang==='cs'?'Zelená značí lesy a zahrady, modrá vodu. Vybranou ulici poznáte podle červené linky.':'Grün zeigt Wald und Gärten, Blau das Wasser. Die gewählte Straße ist rot markiert.');applyView();mapDetail()}
function mapDetail(){const t=mapT[lang],d=el('mapdetail');d.replaceChildren();const r=atlas.streets.find(r=>r.id===mapSelected);if(!r){d.textContent=t.none;return}const h=document.createElement('h3');h.textContent=r.name;const p=document.createElement('p');p.textContent=r.history?`${t.history}: ${r.history.de_1945} → ${r.history.cs_1945}`:r.guide?.earlier?.join(' → ')||t.nohistory;const a=document.createElement('a');a.href='https://vdp.cuzk.gov.cz/vdp/ruian/ulice/'+r.id;a.target='_blank';a.rel='noopener';a.textContent='RÚIAN '+r.id;const story=document.createElement('p');story.textContent=r.guide?.text?.[lang==='cs'?0:1]||'';d.append(h,p,story,a);memMapLinks(r.id,d);if(r.history){const n=document.createElement('details');const summary=document.createElement('summary');summary.textContent=lang==='cs'?'Pramen':'Quelle';n.append(summary,historyRef(r.history));d.append(n)}if(!mapGroups.has(r.id)){const n=document.createElement('p');n.className='atlasnote';n.textContent=t.missing;d.append(n)}}
async function mapQuery(layer,where){const url=mapBase+'/'+layer+'/query?'+new URLSearchParams({where,outFields:'kod,nazev',returnGeometry:'true',outSR:'4326',f:'geojson'});const controller=new AbortController();const timeout=setTimeout(()=>controller.abort(),30000);try{const r=await fetch(url,{signal:controller.signal});if(!r.ok)throw Error('HTTP '+r.status);const j=await r.json();if(j.type!=='FeatureCollection'||!Array.isArray(j.features)||j.exceededTransferLimit)throw Error('Invalid response');return j.features}finally{clearTimeout(timeout)}}
function coordOK(c){return Array.isArray(c)&&Number.isFinite(c[0])&&Number.isFinite(c[1])&&c[0]>14&&c[0]<15&&c[1]>50.5&&c[1]<51.5}
function mapPaths(g){if(!g)return [];let a=g.type==='LineString'?[g.coordinates]:g.type==='MultiLineString'||g.type==='Polygon'?g.coordinates:g.type==='MultiPolygon'?g.coordinates.flat():[];return a.filter(p=>Array.isArray(p)&&p.length>=2&&p.every(coordOK))}
const project=c=>[(c[0]-14.45258)*70000,-(c[1]-51.00369)*111000];
function pathD(paths,close=false){return paths.map(p=>p.map((c,i)=>{const [x,y]=project(c);return `${i?'L':'M'}${x.toFixed(2)} ${y.toFixed(2)}`}).join(' ')+(close?' Z':'')).join(' ')}
function bounds(coords){const p=coords.map(project);if(!p.length)return null;const xs=p.map(c=>c[0]),ys=p.map(c=>c[1]);return [Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]}
function fit(b,pad=1.2){if(!b)return;const w=Math.max(b[2]-b[0],100),h=Math.max(b[3]-b[1],100),ww=Math.max(w,h*mapRatio())*pad,hh=ww/mapRatio();mapView=[(b[0]+b[2]-ww)/2,(b[1]+b[3]-hh)/2,ww,hh];applyView()}
const poiPoints=__MAP_PLACES__;
const cityCentre=project([14.453,51.0038]);
function cityView(){
  cancelAnimationFrame(motion);
  const ratio=mapRatio(), width=Math.max(1550,1750*ratio);
  mapView=[cityCentre[0]-width/2,cityCentre[1]-width/ratio/2,width,width/ratio];
  applyView();
}
function mapRatio(){const r=el('atlasmap').getBoundingClientRect();return r.width/r.height||800/520}
let labelFrame=0;
function applyView(){
  el('atlasmap').setAttribute('viewBox',mapView.join(' '));
  if(!labelFrame)labelFrame=requestAnimationFrame(()=>{labelFrame=0;drawLabels()});
}
function drawLabels(){
  const svg=el('atlasmap'), root=el('atlas-labels'), rect=svg.getBoundingClientRect();
  if(!rect.width)return;
  root.replaceChildren();
  const scale=1/svg.getScreenCTM().a, occupied=[...el('map-section').querySelectorAll('.mapzoom,.mapnorth')].map(e=>e.getBoundingClientRect());
  function label(x,y,name,kind){
    const text=svgNode('text',{x,y,'text-anchor':'middle',class:kind,'font-size':(kind==='selected'?16:kind==='district'?14:12)*scale,'stroke-width':3.5*scale});
    text.textContent=name;root.append(text);
    const box=text.getBoundingClientRect();
    if(box.left<rect.left+3||box.right>rect.right-3||box.top<rect.top+3||box.bottom>rect.bottom-3||occupied.some(r=>box.left<r.right+5&&box.right>r.left-5&&box.top<r.bottom+3&&box.bottom>r.top-3)){text.remove();return}
    occupied.push(box);
  }
  function street(id,kind){
    const path=el('mapfeatures').querySelector('[data-street="'+id+'"]');
    if(!path)return;
    const r=atlas.streets.find(r=>r.id===id);
    const pt=path.getPointAtLength(path.getTotalLength()/2);
    const old=r.history?.de_1945||r.guide?.earlier?.[0];
    label(pt.x,pt.y-5*scale,mapMode==='historic'&&old?old:r.name,kind);
  }
  const highlighted=mapPreview||mapSelected;if(highlighted)street(highlighted,'selected');
  const near=mapView[2]<6500;
  if(near){
    const names=lang==='cs'?{castle:'Zámek',church:'Kostel',station:'Železniční stanice'}:{castle:'Schloss',church:'Kirche',station:'Bahnstation'};
    for(const [kind,points] of Object.entries(poiPoints))for(const [x,y] of points){
      if(x<mapView[0]||x>mapView[0]+mapView[2]||y<mapView[1]||y>mapView[1]+mapView[3])continue;
      root.append(svgNode('circle',{cx:x,cy:y,r:2.7*scale,fill:'#765e47'}));
      label(x,y-6*scale,names[kind],'poi');
    }
  }
  const parts=el('map-part-layer');
  if(parts)for(const dot of parts.children){
    dot.setAttribute('r',3*scale);
    if(el('mapparts').checked)label(+dot.getAttribute('cx'),+dot.getAttribute('cy')-6*scale,dot.dataset.name,'district');
  }
  if(near)for(const id of mapGroups.keys()){
    if(id===highlighted)continue;
    const path=el('mapfeatures').querySelector('[data-street="'+id+'"]');
    if(path.getTotalLength()/scale>90)street(id,'streetname');
  }
}
function renderGeometry(){const root=el('mapfeatures');root.replaceChildren();mapGroups.clear();const coords=[];const allowed=new Map(atlas.streets.map(r=>[r.id,r]));for(const f of mapData.boundary){if(String(f.properties?.kod)!=='562858')continue;const p=mapPaths(f.geometry);if(!p.length)continue;coords.push(...p.flat());root.append(svgNode('path',{d:pathD(p,true),fill:'none','fill-rule':'evenodd',stroke:'#899482','stroke-dasharray':'4 4','stroke-width':1.2,'vector-effect':'non-scaling-stroke'}))}for(const f of mapData.streets){const id=String(f.properties?.kod);if(!allowed.has(id))continue;const p=mapPaths(f.geometry);if(!p.length)continue;coords.push(...p.flat());const previous=mapGroups.get(id)||[];mapGroups.set(id,previous.concat(p))}for(const [id,p] of mapGroups){const r=allowed.get(id),path=svgNode('path',{d:pathD(p),class:'mapstreet','data-street':id,tabindex:0,role:'button','aria-label':r.name});const title=svgNode('title');title.textContent=r.name;path.append(title);path.onclick=()=>{if(!mapMoved)selectMap(id,false)};path.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();selectMap(id,false)}};root.append(path)}const parts=svgNode('g',{id:'map-part-layer'});for(const f of mapData.parts){const p=atlas.parts.find(r=>r.id===String(f.properties?.kod));if(!p||f.geometry?.type!=='Point'||!coordOK(f.geometry.coordinates))continue;const c=f.geometry.coordinates;coords.push(c);const [x,y]=project(c);parts.append(svgNode('circle',{cx:x,cy:y,r:3,fill:'#526559','data-mappoint':1,'data-name':p.name}))}root.append(parts);fit(bounds(coords));mapFull=[...mapView];cityView();styleMap();if(mapSelected)selectMap(mapSelected,true)}
function styleMap(){el('mapmodern').setAttribute('aria-pressed',String(mapMode==='modern'));el('maphistoric').setAttribute('aria-pressed',String(mapMode==='historic'));for(const p of el('mapfeatures').querySelectorAll('[data-street]')){const r=atlas.streets.find(r=>r.id===p.dataset.street),sel=r.id===(mapPreview||mapSelected);p.setAttribute('stroke',sel?'#bc452e':mapMode==='historic'?(r.history?'#bc452e':'#a3aaa1'):'#81796d');p.setAttribute('stroke-width',sel?4.5:mapMode==='historic'&&r.history?2.3:1.35);p.querySelector('title').textContent=mapMode==='historic'&&r.history?`${r.name} / ${r.history.de_1945}`:r.name;if(sel)p.parentNode.insertBefore(p,el('map-part-layer'))}applyView();if(el('map-part-layer'))el('map-part-layer').style.display=el('mapparts').checked?'':'none'}
async function loadMap(){if(mapState==='loading')return;mapState='loading';mapText();const result=await Promise.allSettled([mapQuery(4,'obec=562858'),mapQuery(11,'obec=562858'),mapQuery(12,'kod=562858')]);try {
    const [streets,parts,boundary]=result.map(response=>{
        if(response.status!=='fulfilled')throw Error('Missing layer');
        return response.value;
    });
    function checkLayer(features,register,types){
        const expected=new Map(register.map(r=>[r.id,r.name]));
        for(const f of features){
            const id=String(f.properties?.kod),g=f.geometry;
            if(!expected.has(id)||expected.get(id)!==f.properties.nazev||!types.includes(g?.type))throw Error('Register mismatch');
            if(g.type==='Point'){
                if(!coordOK(g.coordinates))throw Error('Invalid point');
            }else{
                const paths=g.type==='LineString'?[g.coordinates]:g.type==='MultiPolygon'?g.coordinates.flat():g.coordinates;
                if(!paths.length || !paths.every(p=>p.length>=2 && p.every(coordOK)))throw Error('Invalid geometry');
                if(types.includes('Polygon') && !paths.every(p=>p.length>=4 && p[0][0]===p.at(-1)[0] && p[0][1]===p.at(-1)[1]))throw Error('Open boundary');
            }
            expected.delete(id);
        }
        if(expected.size)throw Error('Partial layer');
    }
    checkLayer(streets,atlas.streets,['LineString','MultiLineString']);
    checkLayer(parts,atlas.parts,['Point']);
    checkLayer(boundary,[{id:'562858',name:'Šluknov'}],['Polygon','MultiPolygon']);
    mapData={streets,parts,boundary};
    mapOrigin='live';mapState='ready';renderGeometry();
}catch{mapState='error'}
mapText()}
const picker=el('mapselect'),choices=el('mapchoices');
let mapPreview='', motion=0;
function syncPicker(){
  picker.placeholder=lang==='cs'?'Hledat název ulice…':'Straßennamen suchen…';
  picker.value=atlas.streets.find(r=>r.id===mapSelected)?.name||'';
  picker.dataset.selected=mapSelected;
  choices.hidden=true;
  picker.setAttribute('aria-expanded','false');
  picker.removeAttribute('aria-activedescendant');
  mapPreview='';
}
function previewStreet(option,scroll=false){
  mapPreview=option?.dataset.id||'';
  for(const item of choices.children)item.setAttribute('aria-selected',String(item===option));
  if(option){
    picker.setAttribute('aria-activedescendant',option.id);
    if(scroll)option.scrollIntoView({block:'nearest'});
  }else picker.removeAttribute('aria-activedescendant');
  styleMap();
}
function showChoices(query=''){
  const fold=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/ß/g,'ss');
  choices.replaceChildren();
  for(const r of atlas.streets){
    const old=[r.history?.de_1945,r.history?.cs_1945,...(r.guide?.earlier||[])].filter(Boolean);
    if(!fold([r.name,...old].join(' ')).includes(fold(query.trim())))continue;
    const li=document.createElement('li');
    li.id='map-choice-'+r.id;li.dataset.id=r.id;li.setAttribute('role','option');li.textContent=r.name;
    if(old[0]){const small=document.createElement('small');small.textContent=old[0];li.append(small)}
    choices.append(li);
  }
  if(!choices.children.length){const empty=document.createElement('li');empty.textContent=lang==='cs'?'Žádná odpovídající ulice':'Keine passende Straße';choices.append(empty)}
  picker.setAttribute('aria-expanded','true');choices.hidden=false;choices.scrollTop=0;previewStreet(null);
}
picker.onfocus=()=>picker.select();
picker.onclick=()=>{if(choices.hidden){picker.select();showChoices()}};
picker.oninput=()=>showChoices(picker.value);
picker.onblur=()=>{syncPicker();styleMap()};
choices.onpointermove=e=>{const target=e.target.closest('[role=option]');if(e.pointerType==='mouse'&&target&&target.dataset.id!==mapPreview)previewStreet(target)};
choices.onpointerdown=e=>{e.preventDefault();const item=e.target.closest('[role=option]');if(item)previewStreet(item)};
choices.onclick=e=>{const item=e.target.closest('[role=option]');if(item)selectMap(item.dataset.id)};
picker.onkeydown=e=>{
  if(e.key==='Escape'){e.preventDefault();syncPicker();styleMap();return}
  if(!['ArrowDown','ArrowUp','Enter'].includes(e.key))return;
  e.preventDefault();if(choices.hidden)showChoices();
  const options=[...choices.querySelectorAll('[role=option]')];if(!options.length)return;
  const index=options.findIndex(o=>o.dataset.id===mapPreview);
  if(e.key==='Enter'){selectMap(options[Math.max(0,index)].dataset.id);return}
  const step=e.key==='ArrowDown'?1:-1;
  previewStreet(options[index<0?(step>0?0:options.length-1):(index+step+options.length)%options.length],true);
};
function selectMap(id,zoom=true){
  cancelAnimationFrame(motion);mapSelected=id;syncPicker();styleMap();mapDetail();
  if(!zoom||!mapGroups.has(id))return;
  const start=[...mapView];fit(bounds(mapGroups.get(id).flat()),1.45);
  if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const target=[...mapView],begin=performance.now();
  function frame(now){
    const t=Math.min(1,(now-begin)/320),f=1-(1-t)**3;
    mapView=start.map((v,i)=>v+(target[i]-v)*f);applyView();
    if(t<1)motion=requestAnimationFrame(frame);
  }
  frame(begin);
}
function openStreetMap(id){selectMap(id,true);el('map-section').scrollIntoView();if(!mapData)loadMap()}
function zoomMap(k){cancelAnimationFrame(motion);if(!mapData)return;const [x,y,w,h]=mapView,n=Math.max(mapFull[2]/35,Math.min(mapFull[2]*2,w*k)),q=n/w;mapView=[x+w*(1-q)/2,y+h*(1-q)/2,n,h*q];applyView()}
el('mapcity').onclick=cityView;el('mapload').onclick=loadMap;el('mapmodern').onclick=()=>{mapMode='modern';styleMap()};el('maphistoric').onclick=()=>{mapMode='historic';styleMap()};el('mapparts').onchange=styleMap;el('mapplus').onclick=()=>zoomMap(.65);el('mapminus').onclick=()=>zoomMap(1.55);el('mapreset').onclick=()=>{cancelAnimationFrame(motion);fit(bounds(mapData.boundary.flatMap(f=>mapPaths(f.geometry).flat())),1.08)};const mapSvg=el('atlasmap');mapSvg.addEventListener('pointerdown',e=>{if(!mapData||e.button!==0)return;cancelAnimationFrame(motion);mapMoved=false;mapDrag={x:e.clientX,y:e.clientY,v:[...mapView],id:e.pointerId}});mapSvg.addEventListener('pointermove',e=>{if(!mapDrag||mapDrag.id!==e.pointerId)return;const dx=e.clientX-mapDrag.x,dy=e.clientY-mapDrag.y;if(Math.abs(dx)+Math.abs(dy)>4){mapMoved=true;mapSvg.setPointerCapture(e.pointerId);const r=mapSvg.getBoundingClientRect(),scale=mapDrag.v[2]/r.width;mapView=[mapDrag.v[0]-dx*scale,mapDrag.v[1]-dy*scale,mapDrag.v[2],mapDrag.v[3]];applyView()}});for(const ev of ['pointerup','pointercancel','lostpointercapture'])mapSvg.addEventListener(ev,()=>{mapDrag=null});mapSvg.addEventListener('keydown',e=>{if(!mapData||!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','+','=','-'].includes(e.key))return;e.preventDefault();if(e.key==='+'||e.key==='=')zoomMap(.65);else if(e.key==='-')zoomMap(1.55);else{mapView[0]+=(e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0)*mapView[2]/8;mapView[1]+=(e.key==='ArrowDown'?1:e.key==='ArrowUp'?-1:0)*mapView[3]/8;applyView()}});

mapSvg.addEventListener('pointerup',e=>{
  if(e.pointerType!=='touch'||mapMoved||e.target.closest('[data-street]'))return;
  const matrix=mapSvg.getScreenCTM();let best=14,chosen='';
  for(const [id,lines] of mapGroups)for(const line of lines){
    let prev=null;
    for(const c of line){
      const xy=project(c),pt=new DOMPoint(...xy).matrixTransform(matrix);
      if(prev){
        const dx=pt.x-prev.x,dy=pt.y-prev.y;
        const t=Math.max(0,Math.min(1,((e.clientX-prev.x)*dx+(e.clientY-prev.y)*dy)/(dx*dx+dy*dy||1)));
        const distance=Math.hypot(e.clientX-prev.x-t*dx,e.clientY-prev.y-t*dy);
        if(distance<best){best=distance;chosen=id}
      }
      prev=pt;
    }
  }
  if(chosen)selectMap(chosen,false);
});

renderGeometry();
