const memoryData=__MEMORY_DATA__;
const memoryRecords=new Map(memoryData.records.map(r=>[r.id,r]));
const memoryImages=memoryData.records.filter(r=>r.image);
let memoryMode='gallery', memorySelected='view';
const memWords={
 cs:{title:'Paměť města',kicker:'05 / Historické sbírky',intro:'Co se vešlo na jednu pohlednici? Prohlédněte si Šluknov očima vydavatelů, kartografů a lidí, kteří odtud psali domů.',gallery:'Galerie',timeline:'Časová osa',stories:'Příběhy míst',pair:'Tehdy a dnes',credit:'Původ a ověření',close:'Zavřít',open:'Zvětšit',detail:'Detail v plném rozlišení',fit:'Celý obraz',street:'Na mapě',source:'Prameny',mark:'Doklad ve sbírce',image:'Obraz',link:'Odkaz na pramen',postcard:'Pohlednice',map:'Mapa',photo:'Fotografie',study:'Odborná práce',chronicle:'Kronika',document:'Archivní dokument',pd:'Volné dílo',anon:'Anonymní autor',format:'Webová reprodukce v původním výřezu, převedená do WebP.',noLicense:'Licence reprodukce nedoložena. Materiál zpřístupňuje odkaz na zdroj.',years:'Seřazeno podle roku pramene nebo popisovaného ročníku. U map a pohlednic rozlišujeme dataci vydání a pořízení záběru.'},
 de:{title:'Stadtgedächtnis',kicker:'05 / Historische Sammlung',intro:'Was passte auf eine Ansichtskarte? Entdecken Sie Schluckenau mit den Augen der Verleger, Kartografen und Menschen, die von hier nach Hause schrieben.',gallery:'Galerie',timeline:'Zeitleiste',stories:'Ortsgeschichten',pair:'Damals und heute',credit:'Herkunft und Prüfung',close:'Schließen',open:'Vergrößern',detail:'Detail in voller Auflösung',fit:'Ganzes Bild',street:'Auf der Karte',source:'Quellen',mark:'Sammlungsbeleg',image:'Bild',link:'Quellennachweis',postcard:'Ansichtskarte',map:'Karte',photo:'Fotografie',study:'Facharbeit',chronicle:'Chronik',document:'Archivdokument',pd:'Gemeinfrei',anon:'Urheber unbekannt',format:'Webreproduktion im ursprünglichen Bildausschnitt, ins WebP-Format konvertiert.',noLicense:'Keine Bildlizenz nachgewiesen. Der Link führt zum Material beim Anbieter.',years:'Nach Quellenjahr oder Berichtsjahr geordnet. Bei Karten und Ansichten wird zwischen Ausgabe und Aufnahme unterschieden.'}
};
const mw=()=>memWords[lang];
function memNode(tag,cls='',text){
 const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;
}
function memButton(text,fn,cls='mem-link'){
 const b=memNode('button',cls,text);b.type='button';b.onclick=fn;return b;
}
function memAnchor(url,text){
 const a=memNode('a','',text);a.href=url;a.target='_blank';a.rel='noopener noreferrer';return a;
}
function memRefs(ids){
 const p=memNode('p','mem-refs');
 for(const id of ids){
   const s=memoryData.references[id];
   if(id==='ujep'){
     p.append(memNode('span','',s.title[lang]+(lang==='cs'?' · odkaz při kontrole nedostupný':' · Link bei der Prüfung nicht erreichbar')));
   }else p.append(memAnchor(s.url,s.title[lang]));
 }
 return p;
}
function memCredit(r){
 const name=r.creator.replace('Anonymous',mw().anon);
 return name+' · '+(r.license==='Public domain'?mw().pd:r.license||mw().link);
}
function memStreet(id){
 const r=atlas.streets.find(s=>s.id===id);
 return memButton(mw().street+' · '+r.name,()=>{
    if(el('mem-dialog').open)el('mem-dialog').close();
    openStreetMap(id);el('mapselect').focus({preventScroll:true});
 });
}
function memInfo(r,expanded=false){
 const details=memNode('details','mem-meta');details.open=expanded;
 details.append(memNode('summary','',mw().credit),memNode('p','',r.dating[lang]),memNode('p','',r.verification[lang]));
 const rights=memNode('p');
 if(r.image){rights.append(r.creator.replace('Anonymous',mw().anon)+' · ',memAnchor(r.license_url,r.license==='Public domain'?mw().pd:r.license),' · '+mw().format);
 if(r.license==='CC BY-SA 4.0')rights.append(lang==='cs'?' Tato reprodukce je rovněž pod CC BY-SA 4.0.':'Auch diese Reproduktion steht unter CC BY-SA 4.0.');}
 else{rights.textContent=r.creator+' · '+mw().noLicense;}
 details.append(rights,memRefs(r.references));return details;
}
function memImg(r){
 const img=new Image();img.loading='lazy';img.decoding='async';img.width=r.image.width;img.height=r.image.height;img.alt=r.title[lang]+' · '+r.place[lang];img.src=r.image.src;return img;
}
function memShow(id){
 const r=memoryRecords.get(id), dlg=el('mem-dialog'), body=el('mem-modal-body');body.replaceChildren();
 el('mem-modal-title').textContent=r.year+' · '+r.title[lang];el('mem-close').textContent=mw().close;
 if(r.image){
   const area=memNode('div','mem-large'), img=memImg(r);area.append(img);
   const toggle=()=>{
     const z=area.dataset.zoom!=='true';area.dataset.zoom=String(z);
     button.textContent=z?mw().fit:mw().detail;button.setAttribute('aria-pressed',String(z));
   };
   const button=memButton(mw().detail,toggle);button.setAttribute('aria-pressed','false');
   img.onclick=toggle;body.append(area,button);
 }
 body.append(memNode('p','mem-type',mw()[r.kind]+' · '+r.place[lang]),memNode('p','mem-note',r.description[lang]),memInfo(r,true));
 if(r.street_ids.length){const actions=memNode('div','mem-actions');actions.append(...r.street_ids.map(memStreet));body.append(actions);}
 if(!dlg.open)dlg.showModal();dlg.scrollTop=0;el('mem-close').focus({preventScroll:true});
}
function memFigure(r){
 const fig=memNode('figure','mem-plate'), zoom=memButton('',()=>memShow(r.id),'mem-zoom');
 zoom.setAttribute('aria-label',mw().open+' · '+r.title[lang]);zoom.append(memImg(r));
 fig.append(zoom,memNode('figcaption','mem-credit',memCredit(r)));return fig;
}
function memGallery(root){
 const r=memoryRecords.get(memorySelected),spread=memNode('div','mem-spread'),copy=memNode('div','mem-copy');
 copy.setAttribute('aria-live','polite');
 copy.append(memNode('span','mem-year',r.year),memNode('span','mem-type',mw()[r.kind]+' · '+r.place[lang]),memNode('h3','',r.title[lang]),memNode('p','',r.description[lang]));
 const actions=memNode('div','mem-actions');actions.append(memButton(mw().open,()=>memShow(r.id)),...r.street_ids.map(memStreet));
 copy.append(actions,memInfo(r));spread.append(memFigure(r),copy);
 const list=memNode('div','mem-list');
 for(const item of memoryImages){
   const button=memButton('',()=>{
     memorySelected=item.id;renderMemory();
     const active=el('mem-body').querySelector('.mem-thumb[aria-pressed=true]');active.focus({preventScroll:true});
     active.parentElement.scrollLeft=Math.max(0,active.offsetLeft-active.parentElement.offsetLeft-30);
   },'mem-thumb');
   button.dataset.item=item.id;button.setAttribute('aria-pressed',String(item.id===r.id));button.setAttribute('aria-label',item.year+' · '+item.title[lang]);button.title=item.title[lang];
   const img=memImg(item);img.alt='';button.append(img,document.createTextNode(item.year));list.append(button);
 }
 root.append(spread,list);
}
function memTimeline(root){
 root.append(memNode('p','mem-note',mw().years));const list=memNode('ol','mem-time');
 for(const r of [...memoryRecords.values()].sort((a,b)=>a.year-b.year)){
   const li=memNode('li'),b=memButton('',()=>memShow(r.id),'');b.dataset.item=r.id;
   b.append(memNode('span','',r.year),memNode('span','',r.title[lang]),memNode('small','',mw()[r.kind]+' · '+(r.image?mw().image:mw().link)));li.append(b);list.append(li);
 }root.append(list);
}
function memStories(root){
 for(const story of memoryData.stories){
   const a=memNode('article','mem-story'),copy=memNode('div','mem-text');
   a.id='mem-story-'+story.id;a.tabIndex=-1;
   copy.append(memNode('span','mem-type',story.place[lang]),memNode('h3','',story.title[lang]));
   for(const p of story.paragraphs[lang])copy.append(memNode('p','',p));
   const links=memNode('div','mem-actions');links.append(...story.street_ids.map(memStreet));
   for(const id of story.related){
     const r=memoryRecords.get(id);links.append(memButton(r.year+' · '+r.title[lang],()=>memShow(id)));
   }
   copy.append(links,memRefs(story.references));a.append(memFigure(memoryRecords.get(story.image)),copy);root.append(a);
 }
}
function memPair(root){
 const ids=['church','recent'],pair=memNode('div','mem-pair');
 const cs=lang==='cs';
 root.append(memNode('h3','',cs?'Kostel sv. Václava ve dvou pohledech':'Zwei Ansichten der Wenzelskirche'),
 memNode('p','mem-note',cs?'Na pohlednici z roku 1916 stojí věž nalevo od dlouhé střechy. Na fotografii z roku 2014 ji vidíme téměř v ose ulice. Snímky dělí 98 let a vznikly z různých stanovišť.':'Auf der Ansichtskarte von 1916 steht der Turm links vom langen Kirchendach. Auf der Aufnahme von 2014 erscheint er fast in der Achse der Gasse. Die Bilder entstanden im Abstand von 98 Jahren an unterschiedlichen Standorten.'));
 for(const id of ids){
    const r=memoryRecords.get(id),col=memNode('div');
    col.append(memNode('b','',r.year),memNode('p','',r.title[lang]),memFigure(r),memInfo(r));pair.append(col);
 }
 root.append(pair,memStreet('94498'),memRefs(['npu']));
}
function memMapLinks(id,container){
 const rows=memoryData.records.filter(r=>r.street_ids.includes(id));
 const stories=memoryData.stories.filter(story=>story.street_ids.includes(id));
 if(!rows.length&&!stories.length)return;
 const div=memNode('div','mem-linked');div.append(memNode('span','mem-type',mw().title));
 for(const r of rows)div.append(memButton(r.year+' · '+r.title[lang],()=>memShow(r.id)));
 for(const story of stories){
   const b=memButton(story.title[lang],()=>{
     memoryMode='stories';renderMemory();
     const entry=el('mem-story-'+story.id);entry.focus({preventScroll:true});entry.scrollIntoView({block:'start'});
   });b.dataset.story=story.id;div.append(b);
 }
 container.append(div);
}
function renderMemory(){
 const t=mw();el('navmemory').textContent=t.title;el('mem-title').textContent=t.title;el('mem-kicker').textContent=t.kicker;el('mem-intro').textContent=t.intro;
 const nav=el('mem-nav');nav.setAttribute('aria-label',t.title);nav.replaceChildren();
 for(const mode of ['gallery','timeline','stories','pair']){
   const b=memButton(t[mode],()=>{memoryMode=mode;renderMemory();nav.querySelector('[aria-pressed=true]').focus({preventScroll:true});},'');
   b.dataset.mode=mode;b.setAttribute('aria-pressed',String(memoryMode===mode));nav.append(b);
 }
 const body=el('mem-body');body.replaceChildren();({gallery:memGallery,timeline:memTimeline,stories:memStories,pair:memPair})[memoryMode](body);
}
el('mem-close').onclick=()=>el('mem-dialog').close();
