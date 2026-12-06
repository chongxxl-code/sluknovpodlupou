const climateData = __CLIMATE_DATA__;
const cxMetrics = {
  rain:['SRA','mm','Roční úhrn srážek','Jahresniederschlag'],
  wet:['SRA','mm','Nejvyšší denní srážky','Größter Tagesniederschlag'],
  avg:['T','°C','Průměrná roční teplota','Jahresmitteltemperatur'],
  low:['TMI','°C','Nejnižší teplota','Tiefste Temperatur'],
  high:['TMA','°C','Nejvyšší teplota','Höchste Temperatur'],
  frost:['TMI','','Mrazové dny','Frosttage'],
  hot:['TMA','','Tropické dny','Heiße Tage']
};
const cx = id => document.getElementById('cx-'+id);
let cxMetric='rain', cxYear=null;
const cxText=(cs,de)=>lang==='cs'?cs:de;
const cxNumber=(n, digits=1)=>n.toLocaleString(lang,{maximumFractionDigits:digits});
function cxSvg(tag,attrs,content){
  const node=document.createElementNS('http://www.w3.org/2000/svg',tag);
  for(const [k,v] of Object.entries(attrs))node.setAttribute(k,v);
  if(content!==undefined)node.textContent=content;
  cx('chart').append(node);
}
function cxPlot(rows, key, title){
  const svg=cx('chart'), w=Math.max(260, Math.round(svg.getBoundingClientRect().width)), h=220;
  svg.replaceChildren();svg.setAttribute('viewBox',`0 0 ${w} ${h}`);svg.setAttribute('aria-label',title);
  const values=rows.filter(r=>r[key]!=null).map(r=>r[key]);
  const min=Math.floor(Math.min(...values)), max=Math.max(min+1,Math.ceil(Math.max(...values)));
  const left=45,right=w-15,top=13,bottom=188;
  const x=y=>left+(y-rows[0].year)/(rows.at(-1).year-rows[0].year)*(right-left);
  const y=v=>bottom-(v-min)/(max-min)*(bottom-top);
  for(const v of [min,(min+max)/2,max]){
    cxSvg('line',{x1:left,x2:right,y1:y(v),y2:y(v),stroke:'var(--line)'});
    cxSvg('text',{x:left-5,y:y(v)+4,'text-anchor':'end'},cxNumber(v));
  }
  for(const yr of [rows[0].year,Math.round((rows[0].year+rows.at(-1).year)/2),rows.at(-1).year]){
    cxSvg('text',{x:x(yr),y:211,'text-anchor':'middle'},yr);
  }
  cxSvg('line',{x1:x(cxYear),x2:x(cxYear),y1:top,y2:bottom,stroke:'var(--accent)','stroke-dasharray':'3 4'});
  let prev=null;
  for(const r of rows){
    if(r[key]!=null){
      if(prev)cxSvg('line',{x1:x(prev.year),x2:x(r.year),y1:y(prev[key]),y2:y(r[key]),stroke:'var(--ink)','stroke-width':1.5});
      cxSvg('circle',{cx:x(r.year),cy:y(r[key]),r:r.year===cxYear?4.5:2,fill:r.year===cxYear?'var(--accent)':'var(--ink)'});
      prev=r;
    }else prev=null;
  }
  svg.onclick=e=>{
    const f=Math.max(0,Math.min(1,(e.clientX-svg.getBoundingClientRect().left-left)/(right-left)));
    cxYear=rows[0].year+Math.round(f*(rows.length-1));renderClimate();
  };
}
function renderClimate(){
  const t=cxText, station=cx('station').value, series=climateData.stations[station];
  if(!series[cxMetrics[cxMetric][0]])cxMetric='avg';
  const descriptor=cxMetrics[cxMetric], unit=descriptor[1]||t('dní','Tage'), title=descriptor[lang==='cs'?2:3];
  cx('metric').replaceChildren(...Object.entries(cxMetrics).filter(([,v])=>series[v[0]]).map(([key,v])=>new Option(v[lang==='cs'?2:3],key,false,key===cxMetric)));
  const rows=series[descriptor[0]], valid=rows.filter(r=>r[cxMetric]!=null);
  if(cxYear==null||cxYear<rows[0].year||cxYear>rows.at(-1).year)cxYear=valid.at(-1).year;
  const row=rows[cxYear-rows[0].year], days=r=>new Date(Date.UTC(r.year,1,29)).getUTCMonth()===1?366:365;
  const val=r=>r[cxMetric]==null?'—':cxNumber(r[cxMetric])+' '+unit;
  const recordDate=r=>r.date && ['wet','low','high'].includes(cxMetric)?' · '+new Date(r.date+'T12:00:00Z').toLocaleDateString(lang,{timeZone:'UTC'}):'';
  const labels={
    kicker:t('04 / Stanice ČHMÚ','04 / Messstationen des ČHMÚ'),title:t('Počasí a klima pod lupou','Wetter und Klima unter der Lupe'),
    intro:t('Kolik prší ve Šluknově? A jak často mrzne? Prozkoumejte měření ve městě i samostatnou teplotní řadu z nedalekého Varnsdorfu.','Wie viel Regen fällt in Schluckenau? Wie oft friert es? Entdecken Sie die Messungen vor Ort und die eigene Temperaturreihe aus dem nahen Varnsdorf.'),
    sl:t('Stanice','Messstation'),ml:t('Ukazatel','Messgröße'),yl:t('Procházet roky','Jahr auswählen'),caption:station+' · '+cxYear,value:val(row),heading:title,
    coverage:row.n+' / '+days(row)+' '+t('dní s kvalitním údajem','Tage mit gültigem Messwert')+recordDate(row)+(row[cxMetric]==null?' · '+t('neúplný rok','unvollständiges Jahr'):''),
    tabletitle:t('Roční hodnoty a pokrytí','Jahreswerte und Datenabdeckung'),thyear:t('Rok','Jahr'),thvalue:title,thdays:t('Platné dny','Gültige Tage'),
    methodtitle:t('Metodika a zdroj dat','Methodik und Datenquelle'),
    method:t('Roční hodnotu zobrazujeme jen při 365 či 366 kvalitních denních hodnotách příslušného prvku (QUALITY 0). Čára se při mezeře přeruší. Teplota je průměr denních průměrů ČHMÚ. Mrazový den má minimum pod 0 °C, tropický den maximum alespoň 30 °C. Srážky s příznakem stopy přebíráme jako 0,0 mm. U shodných extrémů uvádíme první datum.','Ein Jahreswert erfordert 365 bzw. 366 gültige Tageswerte der jeweiligen Messgröße (QUALITY 0). Lücken unterbrechen die Linie. Die Jahrestemperatur ist das Mittel der Tagesmittel des ČHMÚ. Frosttage haben ein Minimum unter 0 °C, heiße Tage ein Maximum von mindestens 30 °C. Niederschlagsspuren gehen mit 0,0 mm ein. Bei gleichen Extremwerten erscheint das früheste Datum.'),
    location:t('Jde o staniční měření. Modelové rekonstrukce a předpovědi zde nepoužíváme. Teploměrná řada Šluknova končí v roce 1943. Varnsdorf představuje jinou lokalitu. Stanice měnily polohu a řady jsme nehomogenizovali. Sklon přímky proto popisuje jen vybraná měření.','Grundlage sind Stationsmessungen. Modellrekonstruktionen und Vorhersagen sind hier nicht enthalten. Die Temperaturreihe in Schluckenau endet 1943. Varnsdorf ist ein eigener Messort. Beide Stationen wechselten den Standort. Die Reihen wurden von uns nicht homogenisiert. Die Steigung beschreibt daher nur die ausgewählten Messungen.')
  };
  for(const [k,v] of Object.entries(labels))cx(k).textContent=v;
  el('navclimate').textContent=t('Klima','Klima');
  const range=cx('year');range.min=rows[0].year;range.max=rows.at(-1).year;range.value=cxYear;
  const first=valid[0].year,last=valid.at(-1).year;
  const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
  const vy=mean(valid.map(r=>r[cxMetric])), vx=mean(valid.map(r=>r.year));
  cx('summary').textContent=t('Průměr úplných let','Mittel der vollständigen Jahre')+' '+first+'–'+last+' · '+cxNumber(vy)+' '+unit+' ('+valid.length+' / '+(last-first+1)+' '+t('let','Jahre')+').';
  if(valid.length>=30 && valid.length/(last-first+1)>=2/3){
    const slope=10*valid.reduce((s,r)=>s+(r.year-vx)*(r[cxMetric]-vy),0)/valid.reduce((s,r)=>s+(r.year-vx)**2,0);
    cx('trend').textContent=t('Lineární trend','Linearer Trend')+' '+first+'–'+last+' · '+(slope>0?'+':'')+cxNumber(slope,2)+' '+unit+' / '+t('desetiletí','Jahrzehnt')+'.';
  } else cx('trend').textContent=t('Pro trend požadujeme alespoň 30 úplných let a pokrytí dvou třetin období.','Für den Trend sind mindestens 30 vollständige Jahre und zwei Drittel Abdeckung erforderlich.');
  cx('rows').replaceChildren(...[...rows].reverse().map(r=>{
    const tr=document.createElement('tr');
    for(const v of [r.year,val(r)+recordDate(r),r.n+' / '+days(r)])tr.insertCell().textContent=v;
    return tr;
  }));
  const wsi=station==='Šluknov'?'0-203-0-11501049001':'0-203-0-11551', group=descriptor[0]==='SRA'?'precipitation':'temperature';
  const link=document.createElement('a');link.textContent=t('Denní měření (CSV)','Tagesmessungen (CSV)');link.href='https://opendata.chmi.cz/meteorology/climate/historical_csv/data/daily/'+group+'/dly-'+wsi+'-'+descriptor[0]+'.csv';
  const license=document.createElement('a');license.href='https://creativecommons.org/licenses/by/4.0/';license.textContent='CC BY 4.0';
  cx('source').replaceChildren('© ČHMÚ · '+station+' · '+wsi+' · ',link,' · ',license,' · '+t('Zpracování atlasu','Auswertung durch den Atlas')+' · '+climateData.date);
  cxPlot(rows,cxMetric,station+' · '+title+' ('+unit+')');
}
cx('station').onchange=()=>{cxYear=null;renderClimate()};
cx('metric').onchange=e=>{cxMetric=e.target.value;cxYear=null;renderClimate()};
cx('year').oninput=e=>{cxYear=Number(e.target.value);renderClimate()};
let cxWidth=0;
new ResizeObserver(entries=>{
  const width=Math.round(entries[0].contentRect.width);
  if(width!==cxWidth){cxWidth=width;renderClimate()}
}).observe(cx('chart'));
