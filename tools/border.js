const borderData = __BORDER_DATA__;
const homeCode='562858', borderYears=Array.from({length:35},(_,i)=>1990+i);
let borderCode='14625560', borderYear=2024;
function renderBorder(){
  const cs=lang==='cs', t=(a,b)=>cs?a:b, f=(n,d=0)=>n==null?'—':n.toLocaleString(cs?'cs-CZ':'de-DE',{maximumFractionDigits:d});
  const towns=borderData.places, home=towns[homeCode], town=towns[borderCode];
  const title=t('Za hranicemi','Über die Grenze');
  el('navborder').textContent=el('border-title').textContent=title;
  el('border-intro').textContent=t('Jak vypadá Šluknov vedle sousedů za kopcem? Sedm obcí mezi Šluknovským výběžkem a horní Sprévou v jedné mapě.','Wie groß ist Šluknov im Vergleich zu seinen Nachbarn? Sieben Gemeinden zwischen dem Schluckenauer Zipfel und der oberen Spree auf einer Karte.');
  el('border-map-title').textContent=t('Od Šluknova ke Sprévě','Von Šluknov zur Spree');
  el('border-choose').textContent=t('Srovnat se Šluknovem','Mit Šluknov vergleichen');
  el('border-date').textContent=t('Stav na konci roku','Stand zum Jahresende');
  const select=el('border-town'), year=el('border-year');
  select.replaceChildren(...Object.entries(towns).filter(([id])=>id!==homeCode).map(([id,v])=>new Option(v.name+' · '+v.country,id)));
  select.value=borderCode;
  select.onchange=()=>{borderCode=select.value;renderBorder();};
  year.replaceChildren(...borderYears.map(y=>new Option(y,y)));year.value=borderYear;
  year.onchange=()=>{borderYear=Number(year.value);renderBorder();};
  const ink='#24382f',red='#aa402b';
  const mapRows=Object.entries(towns).map(([id,v])=>{
    const [lat,lon]=v.point,x=53+(lon-14.4)*1650,y=28+(51.07-lat)*2450;
    const offsets={'562581':[-10,15],'14626085':[-8,-10],'14626350':[10,-10],'562777':[-10,-9]};
    const [dx,dy]=offsets[id]||[9,-8];
    const short=id==='14626085'?'Ebersbach':id==='14625560'?'Sohland':v.name;
    return '<g data-town="'+id+'" '+(id===homeCode?'':'role="button" tabindex="0" aria-pressed="'+(id===borderCode)+'"')+' aria-label="'+v.name+'"><title>'+v.name+'</title><circle cx="'+x+'" cy="'+y+'" r="13" fill="transparent"/><circle cx="'+x+'" cy="'+y+'" r="'+(id===borderCode?8:4)+'" fill="'+(id===homeCode?ink:red)+'" stroke="white"/><text x="'+(x+dx)+'" y="'+(y+dy)+'" text-anchor="'+(dx<0?'end':'start')+'" font-size="12">'+short+'</text></g>';
  });
  const boundary=borderData.czechArea.map(r=>r.map(([lon,lat],i)=>(i?'L':'M')+(53+(lon-14.4)*1650).toFixed(2)+' '+(28+(51.07-lat)*2450).toFixed(2)).join('')+'Z').join('');
  el('border-map').innerHTML='<svg viewBox="0 0 425 344" aria-label="'+el('border-map-title').textContent+'"><path d="'+boundary+'" fill="#d2dfd2" fill-rule="evenodd" stroke="#6b8176" stroke-width="1"/><text x="35" y="106" font-size="12" letter-spacing="3">DE</text><text x="128" y="271" font-size="12" letter-spacing="3">CZ</text><path d="M22 64V28l-4 8m4-8 4 8" stroke="'+ink+'" fill="none"/><text x="17" y="21" font-size="10">N</text><path d="M18 199.5H407" stroke="#bab8a8" stroke-dasharray="3 5"/><text x="14" y="213" font-size="9">51° N</text>'+mapRows.join('')+'</svg>';
  el('border-map').querySelectorAll('[role=button]').forEach(node=>{
    const activate=()=>{borderCode=node.dataset.town;renderBorder();el('border-map').querySelector('[data-town="'+borderCode+'"]').focus();};
    node.onclick=activate;node.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();activate();}};
  });
  el('border-map-note').textContent=t('Státní hranice © ČÚZK, RÚIAN. Poloha sídel © GeoNames, CC BY 4.0. U dvojměstí značí bod Ebersbach. Statistiky zahrnují celé území obce.','Staatsgrenze © ČÚZK, RÚIAN. Ortslagen © GeoNames, CC BY 4.0. In der Doppelstadt ist Ebersbach markiert. Die Statistik umfasst das gesamte Gemeindegebiet.');
  const count=town.years[borderYear],delta=count-home.years[borderYear];
  el('border-summary').innerHTML='<strong>'+f(count)+'</strong><p>'+t('obyvatel','Einwohner')+' · '+town.name+'</p><p>'+t('Šluknov ve stejném roce','Šluknov im selben Jahr')+' <b>'+f(home.years[borderYear])+'</b><br>'+t('Rozdíl vůči Šluknovu','Differenz zu Šluknov')+' <b>'+(delta>0?'+':'')+f(delta)+'</b></p>';
  const max=Math.ceil(Math.max(...borderYears.flatMap(y=>[town.years[y],home.years[y]]))/1000)*1000;
  const x=y=>54+(y-1990)*455/34, py=n=>157-132*n/max;
  const series=(place,color)=>borderYears.map(y=>'<circle cx="'+x(y)+'" cy="'+py(place.years[y])+'" r="'+(y===borderYear?5:3.3)+'" fill="'+color+'"><title>'+place.name+' · '+y+' · '+f(place.years[y])+'</title></circle>').join('');
  const chartTitle=t('Obyvatelstvo v čase','Bevölkerung im Zeitverlauf');
  el('border-series').innerHTML='<h3>'+chartTitle+'</h3><div style="color:'+red+'">● '+town.name+' <span style="color:'+ink+'">　● Šluknov</span></div><svg role="img" aria-label="'+chartTitle+'" viewBox="0 0 548 185">'+[0,max/2,max].map(n=>'<path stroke="#c5c0b4" d="M54 '+py(n)+'h455"/><text font-size="12" x="48" text-anchor="end" y="'+(py(n)+4)+'">'+f(n)+'</text>').join('')+borderYears.filter(y=>y%5===0 || y===2024).map(y=>'<text x="'+x(y)+'" y="178" font-size="12" text-anchor="middle">'+y+'</text>').join('')+series(home,ink)+series(town,red)+'</svg><small>'+t('Stavy k 31. prosinci podle národních bilancí. Saské obce jsou přepočteny na území k 1. 1. 2026, české řady sledují dobové území. Sčítání mění základ bilance (mj. Česko 2021, Sasko 2022). Samotný rozdíl stavů neurčuje migraci.','Bestände zum 31. Dezember aus nationalen Bilanzen. Sachsen verwendet den Gebietsstand 1.1.2026, Tschechien den jeweiligen Gebietsstand. Volkszählungen ändern die Fortschreibungsbasis (u. a. Tschechien 2021, Sachsen 2022). Aus der Bestandsdifferenz allein lässt sich keine Wanderung ablesen.')+'</small>';
  const first=town.years[1990],last=town.years[2024];
  el('border-series').insertAdjacentHTML('beforeend','<p><b>'+town.name+'</b> · '+t('V roce 1990 zde bilance uvádí ','Für 1990 weist die Statistik ')+f(first)+t(' obyvatel, v roce 2024 pak ',' Einwohner aus, für 2024 ')+f(last)+'. '+t('Za stejné období se počet obyvatel Šluknova změnil z ','Im selben Zeitraum veränderte sich die Einwohnerzahl von Šluknov von ')+f(home.years[1990])+t(' na ',' auf ')+f(home.years[2024])+'.</p>');
  el('border-table-title').textContent=t('Přesné hodnoty a zdrojové tabulky','Einzelwerte und Quelltabellen');
  const row=(label,val)=>'<tr><th scope="row">'+label+'</th><td>'+val+'</td></tr>';
  const link=(url,txt)=>'<a href="'+url+'">'+txt+'</a>';
  el('border-table').innerHTML='<table><thead><tr><th>'+t('Rok','Jahr')+'</th><th>Šluknov</th><th>'+town.name+'</th></tr></thead><tbody>'+borderYears.map(y=>'<tr><th scope="row">'+y+'</th><td>'+f(home.years[y])+'</td><td>'+f(town.years[y])+'</td></tr>').join('')+'</tbody></table><small>'+link(borderData.sources[home.seriesFile].url,'Šluknov · ČSÚ XLSX')+' · '+link(borderData.sources[town.seriesFile].url,town.name+' · XLSX')+'</small>';
  const labels={age:t('Průměrný věk (roky)','Durchschnittsalter (Jahre)'),old:t('Osoby 65+ na 100 osob ve věku 20–64','Personen ab 65 je 100 Personen von 20–64'),migration:t('Migrační saldo na 1 000 obyvatel','Wanderungssaldo je 1.000 Einwohner'),work:t('Sociálně pojištění zaměstnanci podle místa práce','Sozialversicherungspflichtig Beschäftigte am Arbeitsort'),factories:t('Zpracovatelské podniky s 20 a více zaměstnanci','Betriebe im verarbeitenden Gewerbe ab 20 Beschäftigten'),homes:t('Byty včetně bytů v domovech','Wohnungen einschließlich Wohnheimen'),schools:t('Školy prvního stupně (Grundschulen)','Grundschulen'),nights:t('Přenocování v ubytovacích zařízeních','Übernachtungen in Beherbergungseinrichtungen'),senior:t('Obyvatelé ve věku 65+','Einwohner ab 65 Jahren'),net:t('Migrační saldo (osoby)','Wanderungssaldo (Personen)'),business:t('Registrované subjekty se sídlem v obci','Registrierte Wirtschaftseinheiten mit Sitz in der Gemeinde'),finished:t('Dokončené byty včetně úprav stávajících budov','Fertiggestellte Wohnungen einschließlich Umbauten'),seats:t('Místa v domovech pro seniory','Plätze in Seniorenheimen'),beds:t('Lůžka v ubytovacích zařízeních','Betten in Beherbergungsbetrieben')};
  function profile(id){
    const v=towns[id],de=v.country==='DE', keys=de?['age','old','migration','work','factories','homes','schools','nights']:['age','senior','net','business','finished','seats','beds'];
    return '<article><h4>'+v.name+' · '+v.country+'</h4><table><tbody>'+keys.map(k=>row(labels[k],f(v.profile[k],1))).join('')+'</tbody></table><small>'+link(borderData.sources[de?id+'.pdf':'mos.csv'].url,de?'Statistisches Landesamt Sachsen · SKI':'ČSÚ · MOS')+'</small></article>';
  }
  el('border-profile').innerHTML='<h3>'+t('Dvě obce zblízka','Zwei Gemeinden im Detail')+' · 2024</h3><p>'+t('Každá země sleduje práci, výstavbu a služby jinak. Čtěte popis a jednotku u každé hodnoty. Pomlčka označuje nedostupný číselný údaj.','Arbeit, Wohnungsbau und Versorgung werden national unterschiedlich erfasst. Definition und Einheit stehen bei jedem Wert. Ein Strich bezeichnet einen nicht verfügbaren Zahlenwert.')+'</p><div class="border-grid">'+profile(homeCode)+profile(borderCode)+'</div>';
  const project='https://www.sn-cz2027.eu/cz/projekty/priorita-3-vzdelavani-celozivotni-vzdelavani-kultura-a-cestovni-ruch/100736634_fukovsky-vybezek';
  const ages=v=>{
    const total=v.years[2024], child=v.profile.child, senior=v.profile.senior;
    const detailed=town.profile.child!=null;
    const groups=detailed?[child,total-child-senior,senior]:[total-senior,senior];
    const bands=detailed?['0–14','15–64','65+']:['0–64','65+'];
    const colors=detailed?['#9ca68b','#374c41','#ad4a34']:['#374c41','#ad4a34'];
    return '<div><b>'+v.name+'</b><div style="display:flex;height:19px;margin:6px 0">'+groups.map((n,i)=>'<span style="background:'+colors[i]+';width:'+n/total*100+'%"></span>').join('')+'</div><small>'+groups.map((n,i)=>bands[i]+' · '+f(100*n/total,1)+' % ('+f(n)+')').join('　')+'</small></div>';
  };
  el('border-profile').insertAdjacentHTML('afterbegin','<h3>'+t('Věk obyvatel','Altersstruktur')+' · 2024</h3><div class="border-grid">'+ages(home)+ages(town)+'</div><p><small>'+t('Podíly na celkovém počtu obyvatel k 31. prosinci. Věkové hranice jsou pro obě země stejné.','Anteile an der Gesamtbevölkerung am 31. Dezember. Die Altersgrenzen sind in beiden Ländern gleich.')+' '+link(borderData.sources['mos.csv'].url,'ČSÚ · MOS')+' · '+link(borderData.sources[town.country==='DE'?town.seriesFile:'mos.csv'].url,town.name)+'</small></p>');
  el('border-story').innerHTML='<h3>'+t('Co spojuje oba břehy hranice','Was beide Seiten verbindet')+'</h3><div class="border-grid"><article><h4>Fukov / Fugau</h4><p>'+t('V roce 2014 byl ve Fukově obnoven a vysvěcen hřbitov. Na projektu spolupracovaly Šluknov a Sohland. Další společný projekt získal podporu EFRR ve výši 670 756,97 € na zpřístupnění výběžku pro turistiku. Závěrečné vyúčtování ani měření návštěvnosti zde nemáme.','2014 wurde der restaurierte Friedhof in Fugau eingeweiht. Šluknov und Sohland arbeiteten dafür zusammen. Ein weiteres gemeinsames Vorhaben erhielt eine EFRE-Förderzusage über 670.756,97 € für die touristische Erschließung. Eine Schlussabrechnung und gemessene Besucherzahlen liegen hier nicht vor.')+'</p>'+link('https://www.varnsdorf.cz/files/hs/hs_2014-16.pdf#page=4','Hlas severu · 2014')+' · '+link(project,'Interreg')+' · '+link('https://www.sn-cz2027.eu/data/downloads/files/259.pdf#page=16',t('Protokol výboru (PDF)','Ausschussprotokoll (PDF)'))+'</article><article><h4>'+t('Železnice přes region','Bahnverbindungen in der Region')+'</h4><p>'+t('Na trase Drážďany–Žitava–Liberec uvádí dopravce Sohland, Neusalza-Spremberg a Ebersbach (Sachs). Šluknov a Rumburk propojuje U28. Pro srovnání dojezdových časů by bylo třeba stanovit společný cíl, den a hodinu odjezdu.','Auf der Strecke Dresden–Zittau–Liberec führt der Betreiber Sohland, Neusalza-Spremberg und Ebersbach (Sachs) auf. Šluknov und Rumburk verbindet die U28. Für einen Fahrzeitvergleich müssten Ziel, Verkehrstag und Abfahrtszeit festgelegt werden.')+'</p>'+link('https://www.laenderbahn.com/trilex/streckennetz/re2-rb61-dresden-zittau-liberec/','trilex · RE2 / RB61')+' · '+link('#economy',t('Doprava ve Šluknově','Verkehr in Šluknov'))+'</article></div>';
}
