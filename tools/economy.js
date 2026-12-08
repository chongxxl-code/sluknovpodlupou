const eco=__ECONOMY_DATA__;
const ecoWords={
 cs:{title:'Ekonomika a život ve městě',tag:'06 / Místní ekonomika',lead:'Kolik podniků tu má sídlo? Jak se mění nájemné a co město investuje? Projděte obecní údaje po jednotlivých letech až k původním výkazům.',business:'Podnikání',work:'Práce',housing:'Bydlení',services:'Služby',finance:'Finance města',transport:'Doprava',metric:'Ukazatel',period:'Období',source:'Zdroj hodnoty',notes:'Jak číst údaje',table:'Tabulka hodnot a pramenů',value:'Hodnota',missing:'Údaj není k dispozici',count:'počet',people:'osob',places:'míst',flats:'bytů',money:'mil. Kč',pct:'%',rent:'Kč/m² za měsíc',rank:'V čem subjekty podnikají?',chart:'Vývoj v čase',active:'Se zjištěnou aktivitou',registered:'Registrované',sectorNote:'Hlavní činnost subjektů se sídlem v obci. Odvětví jsou řazena podle četnosti v daném čtvrtletí.',area:'Obec Šluknov · 562858',checked:'Kontrola',gap:'Mezery označují roky bez zveřejněné číselné hodnoty.',rentHint:'Modelové rozmezí',coverage:'Pokrytí nabídkami',route:'Kam se dojede ze zastávky?',routeIntro:'Linka U28, ze stanoviště Šluknov zastávka směrem k Děčínu. Minuty podle vytištěného jízdního řádu. Některé spoje končí dříve.',routeDate:'Platnost listu 14. 12. 2025 – 12. 12. 2026. Výluky a zpoždění zde nejsou zohledněny.',station:'Stanoviště',map:'Zastávky uvnitř hranice města',mapNote:'Body znázorňují jednotlivá stanoviště krajského registru CIS. Více stanovišť může patřit jedné zastávce. Pozadí tvoří hranice a ulice z RÚIAN.',post:'Uzel / sloupek',coords:'Zeměpisná šířka / délka',stops:'stanovišť',measure:'Jednotka a rozsah',update:'Obnova',quarter:'čtvrtletí',original:'Poskytovatel',balanceNote:'U rozpočtu za rok 2025 odpovídají hodnoty skutečnosti ve výkazu FIN 2-12 M. Souhrnná tabulka města uvádí u salda odlišnou částku.',hold:'Roční řezy se srovnávají vždy ve stejném období.'},
 de:{title:'Wirtschaft und Stadtleben',tag:'06 / Lokale Wirtschaft',lead:'Wie viele Unternehmen haben hier ihren Sitz? Wie entwickeln sich die Mieten und wie viel investiert die Stadt? Die Gemeindedaten führen von einzelnen Jahren bis zu den Originalquellen.',business:'Unternehmen',work:'Arbeit',housing:'Wohnen',services:'Versorgung',finance:'Stadtfinanzen',transport:'Verkehr',metric:'Indikator',period:'Zeitraum',source:'Wert im Original',notes:'Daten und Methode',table:'Wertetabelle und Quellen',value:'Wert',missing:'Keine Angabe verfügbar',count:'Anzahl',people:'Personen',places:'Plätze',flats:'Wohnungen',money:'Mio. CZK',pct:'%',rent:'CZK/m² im Monat',rank:'In welchen Branchen sind die Einheiten tätig?',chart:'Zeitlicher Verlauf',active:'Mit festgestellter Tätigkeit',registered:'Registriert',sectorNote:'Haupttätigkeit der Einheiten mit Sitz in der Gemeinde. Die Branchen sind nach ihrer Häufigkeit im gewählten Quartal sortiert.',area:'Gemeinde Šluknov · 562858',checked:'Geprüft',gap:'Lücken kennzeichnen Jahre ohne veröffentlichten Zahlenwert.',rentHint:'Modelliertes Intervall',coverage:'Abdeckung durch Angebote',route:'Fahrzeiten ab dem Haltepunkt',routeIntro:'Linie U28 ab Šluknov zastávka in Richtung Děčín. Minuten laut gedrucktem Fahrplan. Einzelne Fahrten enden früher.',routeDate:'Fahrplan gültig vom 14.12.2025 bis 12.12.2026. Baustellen und Verspätungen sind hier nicht berücksichtigt.',station:'Halteposition',map:'Haltepositionen im Stadtgebiet',mapNote:'Die Punkte zeigen einzelne Haltepositionen im regionalen CIS-Register. Eine Haltestelle kann mehrere Positionen haben. Gemeindegrenze und Straßen stammen aus RÚIAN.',post:'Knoten / Halteposition',coords:'Breite / Länge',stops:'Haltepositionen',measure:'Einheit und Gebiet',update:'Aktualisierung',quarter:'Quartal',original:'Datenanbieter',balanceNote:'Für 2025 entsprechen die Werte dem Ist im Nachweis FIN 2-12 M. In der städtischen Übersicht steht beim Saldo ein abweichender Betrag.',hold:'Die Jahreswerte beziehen sich jeweils auf denselben Zeitraum.'}
};
const ecoBranches={A:'Land- und Forstwirtschaft, Fischerei','05390001':'Industrie (B–E)',F:'Baugewerbe',G:'Groß- und Einzelhandel',H:'Verkehr und Lagerei',I:'Gastgewerbe',J:'Verlagswesen, Rundfunk und Inhalte',K:'Telekommunikation und Informationstechnik',L:'Finanz- und Versicherungswesen',M:'Grundstücks- und Wohnungswesen',N:'Freiberufliche, wissenschaftliche und technische Dienste',O:'Sonstige wirtschaftliche Dienstleistungen',P:'Öffentliche Verwaltung und Verteidigung',Q:'Erziehung und Unterricht',R:'Gesundheit und Soziales',S:'Kunst, Sport und Erholung',T:'Sonstige Dienstleistungen',U:'Private Haushalte',V:'Exterritoriale Organisationen',8:'Unbekannt'};
const ecoDefaults={business:'registered',work:'monthly',housing:'rent',services:'kind',finance:'cap'};
const ecoState={group:'business',metric:{...ecoDefaults},periods:{},rankMode:'4958_akt',quarter:Object.keys(eco.sectors).sort().at(-1),post:'2265/92'};
const ew=()=>ecoWords[lang];
const enode=(tag,cls='',txt)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(txt!==undefined)n.textContent=txt;return n};
function elink(url,txt){const n=enode('a','',txt);n.href=url;n.target='_blank';n.rel='noopener noreferrer';return n}
function enumfmt(x,k=2){return new Intl.NumberFormat(lang==='cs'?'cs-CZ':'de-DE',{maximumFractionDigits:k}).format(x)}
function edate(v){
 if(v.includes('-Q'))return v.slice(6)+'. '+ew().quarter+' '+v.slice(0,4);
 if(v.length===7)return v.slice(5)+' / '+v.slice(0,4);
 return v;
}
function eselect(label,id,values,selected,onchange){
 const lab=enode('label','',label),s=enode('select');s.id=id;
 for(const [key,name] of values){s.append(new Option(name,key))}
 s.value=selected;s.onchange=()=>onchange(s.value);lab.append(s);return lab;
}
function edetails(label,...children){const d=enode('details','eco-details');d.append(enode('summary','',label),...children);return d}
function efocus(id){document.getElementById(id)?.focus({preventScroll:true})}
function echart(s,idx,choose){
 const ps=s.points,w=620,h=215,left=53,right=15,base=177,top=15;
 const yearSlot=ps[0][0].length===4;
 const slots=yearSlot?Number(ps.at(-1)[0])-Number(ps[0][0])+1:ps.length;
 const step=(w-left-right)/slots;
 const x=i=>left+((yearSlot?Number(ps[i][0])-Number(ps[0][0]):i)+.5)*step;
 const vals=ps.filter(p=>p[1]!==null).map(p=>p[1]);
 const lo=Math.min(0,...vals),hi=Math.max(0,...vals),y=v=>base-(v-lo)/(hi-lo||1)*(base-top);
 const svg=svgNode('svg',{viewBox:'0 0 '+w+' '+h,class:'eco-plot',role:'group','aria-label':s.title[lang]});
 for(const v of [...new Set([lo,0,hi])]){
  svg.append(svgNode('line',{x1:left,x2:w-right,y1:y(v),y2:y(v),stroke:'var(--line)'}));
  const t=svgNode('text',{x:left-5,y:y(v)+4,'text-anchor':'end'});t.textContent=enumfmt(v,1);svg.append(t);
 }
 ps.forEach(([period,val],i)=>{
  if(val===null)return;
  const g=svgNode('g',{role:'button',tabindex:i===idx?'0':'-1','data-index':i,'aria-pressed':String(i===idx),'aria-label':edate(period)+' · '+enumfmt(val)+' '+ew()[s.unit]});
  const bw=Math.min(44,step*.65);
  g.append(svgNode('rect',{x:x(i)-step*.48,y:top,width:step*.96,height:base-top,fill:'transparent'}),svgNode('rect',{class:'eco-bar',x:x(i)-bw/2,width:bw,y:Math.min(y(val),y(0))-(val===0?1:0),height:Math.max(2,Math.abs(y(val)-y(0)))}));
  const hit=svgNode('title');hit.textContent=g.getAttribute('aria-label');g.append(hit);
  g.onclick=()=>choose(i,true);g.onkeydown=e=>{
   let j=i;
   if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const delta=e.key==='ArrowRight'?1:-1;do{j+=delta}while(ps[j]&&ps[j][1]===null);if(!ps[j])return}
   else if(e.key!=='Enter'&&e.key!==' ')return;
   e.preventDefault();choose(j,true);
  };svg.append(g);
 });
 const ticks=ps.length>8?[0,Math.floor((ps.length-1)/2),ps.length-1]:[0,ps.length-1];
 for(const i of new Set(ticks)){const t=svgNode('text',{x:x(i),y:203,'text-anchor':i===0?'start':i===ps.length-1?'end':'middle'});t.textContent=edate(ps[i][0]);svg.append(t)}
 return svg;
}
function erank(root){
 const t=ew(),aside=enode('div','eco-sector'),switches=enode('div','eco-controls');
 aside.append(enode('h3','',t.rank),enode('p','',t.sectorNote));
 switches.append(eselect(t.period,'eco-quarter',Object.keys(eco.sectors).sort().map(v=>[v,edate(v)]),ecoState.quarter,v=>{ecoState.quarter=v;renderEconomy();efocus('eco-quarter')}));
 for(const [mode,word] of [['4958_akt','active'],['4958_reg','registered']]){
  const b=enode('button','',t[word]);b.type='button';b.id='eco-rank-'+mode;b.setAttribute('aria-pressed',String(mode===ecoState.rankMode));b.onclick=()=>{ecoState.rankMode=mode;renderEconomy();efocus(b.id)};switches.append(b);
 }
 const list=enode('ol','eco-rank'),data=eco.sectors[ecoState.quarter],m=ecoState.rankMode;
 const rows=Object.entries(data).filter(([id])=>id!=='0').sort((a,b)=>b[1][m]-a[1][m]);
 const max=Math.max(...rows.map(([,v])=>v[m]));
 for(const [id,v] of rows){
  const li=enode('li'),row=enode('span'),bar=enode('i');
  row.append(enode('span','',lang==='de'?(ecoBranches[id]||v.label):v.label),enode('b','',enumfmt(v[m])));bar.style.width=100*v[m]/max+'%';li.append(row,bar);list.append(li);
 }
 aside.append(switches,list,elink(eco.sources.nace.url,'ČSÚ · CZ-NACE 2025 · '+t[ecoState.rankMode==='4958_akt'?'active':'registered']+' · '+enumfmt(data['0'][m])),enode('small','eco-caption',' · CC BY 4.0'));root.append(aside);
}
function etransport(root){
 const t=ew(),spread=enode('div','eco-spread'),panel=enode('div'),side=enode('aside','eco-reading');
 const key=p=>p.Node+'/'+p.Post,points=eco.stops;
 const point=points.find(p=>key(p)===ecoState.post)||points[0];
 function choose(id){ecoState.post=id;renderEconomy();efocus('eco-post')}
 panel.append(enode('h3','',t.map),eselect(t.station,'eco-post',[...points].sort((a,b)=>a.Name.localeCompare(b.Name,'cs')||a.Post-b.Post).map(p=>[key(p),p.Name+' · '+key(p)]),key(point),choose));
 const boundary=mapPaths(mapSnapshot.boundary[0].geometry),extent=bounds(boundary.flat()),pad=200;
 const [minX,minY,maxX,maxY]=extent,box=[minX-pad,minY-pad,maxX-minX+2*pad,maxY-minY+2*pad];
 const svg=svgNode('svg',{class:'eco-map',viewBox:box.join(' '),role:'group','aria-label':t.map});
 svg.append(svgNode('path',{d:pathD(boundary,true),fill:'#f7f4eb',stroke:'#697e79','stroke-width':20,'fill-rule':'evenodd'}));
 for(const f of mapSnapshot.streets)svg.append(svgNode('path',{d:pathD(mapPaths(f.geometry)),fill:'none',stroke:'#aeb8af','stroke-width':16}));
 for(const p of [...points.filter(p=>key(p)!==key(point)),point]){
  const selected=key(p)===key(point),[cx,cy]=project([p.Longitude,p.Latitude]);
  const g=svgNode('g',{role:'button',tabindex:selected?'0':'-1','data-point':key(p),'aria-label':p.Name+' · '+key(p),'aria-pressed':String(selected)});
  if(selected)g.append(svgNode('circle',{cx,cy,r:161,fill:'#fff9e6',stroke:'var(--accent)','stroke-width':20}));
  g.append(svgNode('circle',{cx,cy,r:selected?85:67,fill:selected?'var(--accent)':'#23464d',stroke:'white','stroke-width':13}));
  const title=svgNode('title');title.textContent=p.Name+' · '+key(p);g.append(title);
  g.onclick=()=>choose(key(p));g.onkeydown=e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();choose(key(p))}};svg.append(g);
 }
 panel.append(svg,enode('p','eco-caption',points.length+' '+t.stops+' · '+t.mapNote));
 side.append(enode('h4','',t.station),enode('h3','',point.Name),enode('p','',t.post+' · '+key(point)),enode('p','',t.coords+' · '+point.Latitude.toFixed(5)+' / '+point.Longitude.toFixed(5)));
 side.append(elink(eco.sources.stops.url,eco.sources.stops.title[lang]),enode('p','eco-mini',eco.sources.stops.license[lang]),elink(catalog.ruian_boundary.url,'ČÚZK · RÚIAN · CC BY 4.0'));
 spread.append(panel,side);root.append(spread);
 const rail=enode('div','eco-sector'),route=enode('ol','eco-route');
 const expired=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Prague'}).format(new Date())>'2026-12-12';
 rail.append(enode('h3','',t.route),enode('p','eco-caption',(expired?(lang==='cs'?'Archivní jízdní řád · ':'Archivfahrplan · '):'')+t.routeDate),enode('p','',t.routeIntro));
 for(const [place,n] of Object.entries(eco.times).sort((a,b)=>a[1]-b[1])){const li=enode('li');li.append(enode('span','',place),enode('b','',n+' min'));route.append(li)}
 rail.append(route,elink(eco.files['train.pdf'],'DÚK · U28 · Šluknov zastávka'),enode('p','eco-mini',eco.sources.train.license[lang]));root.append(rail);
}
const ecoRefresh={
 cs:{mos:'Roční soubory MOS. Obecní údaj se znovu prověří po doplnění vydavatelem.',res:'RES čtvrtletně. Roční řada vybírá čtvrté čtvrtletí.',mpsv:'Měsíčně podle data stavu v exportu MPSV.',rent:'Listopadový výstup MF za třetí čtvrtletí každého roku.',monitor:'Prosincová účetní data po uzavření roku.'},
 de:{mos:'MOS-Jahresdateien. Gemeindeangaben nach Ergänzung durch den Herausgeber erneut prüfen.',res:'RES erscheint vierteljährlich. Die Jahresreihe verwendet das vierte Quartal.',mpsv:'Monatlich anhand des Stichtags im Export des MPSV.',rent:'November-Ausgabe des MF zum dritten Quartal jedes Jahres.',monitor:'Dezemberdaten nach Jahresabschluss.'}
};
function emetric(root){
 const t=ew(),group=ecoState.group,id=ecoState.metric[group],s=eco.series[id],all=Object.entries(eco.series).filter(([,d])=>d.group===group);
 const selected=ecoState.periods[id]??s.points.filter(p=>p[1]!==null).at(-1)[0],idx=Math.max(0,s.points.findIndex(p=>p[0]===selected));
 const [period,value,file]=s.points[idx];
 const spread=enode('div','eco-spread'),panel=enode('div'),side=enode('aside','eco-reading'),controls=enode('div','eco-controls');
 function choose(j,chart){ecoState.periods[id]=s.points[j][0];renderEconomy();if(chart){el('eco-content').querySelector('.eco-plot [aria-pressed=true]')?.focus({preventScroll:true})}else efocus('eco-period')}
 controls.append(eselect(t.metric,'eco-metric',all.map(([k,d])=>[k,d.title[lang]]),id,k=>{ecoState.metric[group]=k;renderEconomy();efocus('eco-metric')}),
   eselect(t.period,'eco-period',s.points.map(p=>[p[0],edate(p[0])+(p[1]===null?' · —':'')]),period,p=>choose(s.points.findIndex(r=>r[0]===p),false)));
 panel.append(enode('h3','',s.title[lang]),controls,echart(s,idx,choose));
 const source=eco.sources[s.source],real=s.points.filter(p=>p[1]!==null);
 panel.append(enode('p','eco-caption',t.area+' · '+edate(real[0][0])+' – '+edate(real.at(-1)[0])+' · '+t[s.unit]+(s.points.some(p=>p[1]===null)?' · '+t.gap:'')));
 side.setAttribute('aria-live','polite');side.append(enode('h4','',edate(period)),enode('strong','eco-amount',value===null?'—':enumfmt(value)),enode('span','eco-unit',value===null?t.missing:t[s.unit]),enode('p','',s.method[lang]));
 if(id==='registered'||id==='active'){
   const other=id==='registered'?'active':'registered',pair=eco.series[other].points.find(p=>p[0]===period);
   if(pair){const what=other==='active'?t.active:t.registered;side.append(enode('p','eco-pair-value',what+' · '+enumfmt(pair[1])))}
 }
 if(id==='monthly'){
   const [n,total]=eco.monthly_counts[period];
   side.append(enode('p','eco-pair-value',lang==='cs'?enumfmt(n)+' dosažitelných uchazečů z '+enumfmt(total)+' obyvatel ve věku 15–64 let.':enumfmt(n)+' erreichbare Arbeitsuchende unter '+enumfmt(total)+' Einwohnern im Alter von 15 bis 64 Jahren.'));
 }
 if(id==='rent'){
   const r=eco.rents[period];side.append(enode('p','eco-mini',t.rentHint+' · '+enumfmt(r.lower)+'–'+enumfmt(r.upper)+' '+t.rent),enode('p','eco-mini',t.coverage+' · '+['','0–30','31–60','61–90','90–150','150+'][r.coverage]));
 }
 if(id==='balance'&&period==='2025'){side.append(enode('p','eco-mini',t.balanceNote),elink(eco.files['account25.pdf']+'#page=26','FIN 2-12 M · 4440'),document.createElement('br'))}
 side.append(elink(eco.files[file],t.source));spread.append(panel,side);root.append(spread);
 const notes=edetails(t.notes,elink(source.url,source.title[lang]),enode('p','',s.codes+' · '+t.area),
 enode('p','',t.update+' · '+ecoRefresh[lang][s.source]),elink(source.terms,source.license[lang]),enode('p','eco-mini',t.checked+' · '+eco.checked));root.append(notes);
 const table=enode('table'),head=table.createTHead().insertRow();for(const name of [t.period,t.value,t.original])head.append(enode('th','',name));
 const tbody=table.createTBody();for(const [p,v,f] of [...s.points].reverse()){const row=tbody.insertRow();row.insertCell().textContent=edate(p);row.insertCell().textContent=v===null?'—':enumfmt(v)+' '+t[s.unit];row.insertCell().append(elink(eco.files[f],f.startsWith('mos_data_')?eco.sources.mos.title[lang]:source.title[lang]))}
 root.append(edetails(t.table,table));
 if(group==='business')erank(root);
}
function renderEconomy(){
 const t=ew();el('naveconomy').textContent=t.title;el('eco-title').textContent=t.title;el('eco-kicker').textContent=t.tag;el('eco-lead').textContent=t.lead;
 const nav=el('eco-nav');nav.setAttribute('aria-label',t.title);nav.replaceChildren();
 for(const group of [...Object.keys(ecoDefaults),'transport']){
  const b=enode('button','',t[group]);b.type='button';b.id='eco-group-'+group;b.setAttribute('aria-pressed',String(ecoState.group===group));
  b.onclick=()=>{ecoState.group=group;renderEconomy();efocus(b.id)};nav.append(b);
 }
 const content=el('eco-content');content.replaceChildren();if(ecoState.group==='transport')etransport(content);else emetric(content);
}
