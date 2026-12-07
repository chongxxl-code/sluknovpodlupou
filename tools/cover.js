const rcSections=['demography','streets','map-section','climate','memory','economy','border','sources-section','about'];
const rcNav=['navdem','navstreets','navmap','navclimate','navmemory','naveconomy','navborder','navsources','navabout'];
const adjacent=[
 ['demography','border','Srovnat počet obyvatel se sousedními obcemi','Die Einwohnerzahl mit Nachbargemeinden vergleichen'],
 ['streets','map-section','Zobrazit dnešní průběh ulic','Heutigen Straßenverlauf ansehen'],
 ['map-section','memory','Prohlédnout archivní pohledy na město','Historische Stadtansichten ansehen'],
 ['climate','map-section','Najít místní části na mapě','Ortsteile auf der Karte finden'],
 ['memory','streets','Vyhledat doložené názvy ulic z roku 1945','Straßennamen aus dem Jahr 1945 nachschlagen'],
 ['economy','demography','Porovnat výstavbu s vývojem počtu obyvatel','Wohnungsbau und Einwohnerentwicklung vergleichen'],
 ['border','economy','Prozkoumat práci a bydlení ve Šluknově','Arbeit und Wohnen in Šluknov erkunden']
];
function renderCover(){
 const cs=lang==='cs', pick=(a,b)=>cs?a:b;
 const words={
  'skip':pick('Přejít na kapitoly','Zu den Kapiteln springen'),'chapter-label':pick('Kapitoly','Kapitel'),
  'cover-label':pick('Nezávislý atlas města','Unabhängiger Stadtatlas'),
  'cover-lead':pick('Co zůstalo z města na staré pohlednici? Projděte jeho ulice, přečtěte si čísla ze sčítání a podívejte se, jak žijí sousedé za hranicí.','Was ist von der Stadt auf der alten Ansichtskarte geblieben? Erkunden Sie ihre Straßen, entdecken Sie die Zahlen der Volkszählungen und lernen Sie die Nachbarn jenseits der Grenze kennen.'),
  'cover-explore':pick('Prozkoumat atlas ↓','Atlas erkunden ↓'),
  'cover-caption':pick('Pohled na Šluknov · pohlednice vydaná roku 1908','Blick auf Schluckenau · Ansichtskarte von 1908'),
  'navabout':pick('O projektu','Über das Projekt'),'about-title':pick('O projektu','Über das Projekt'),
  'about-purpose':pick('Šluknov pod lupou je nezávislý česko-německý atlas pro lidi, kteří tu žijí, i pro ty, kteří město poznávají poprvé. Za výběr témat, překlady a zpracování odpovídá projekt. Veřejné instituce uvedené u grafů a map jsou zdrojem dat.','Schluckenau unter der Lupe ist ein unabhängiger deutsch-tschechischer Atlas für Menschen aus der Stadt und für alle, die sie kennenlernen möchten. Themenauswahl, Übersetzung und Aufbereitung liegen beim Projekt. Die bei Karten und Grafiken genannten öffentlichen Einrichtungen liefern die Daten.'),
  'method-title':pick('Jak číst atlas','So lesen Sie den Atlas'),
  'about-method':pick('U obyvatel rozlišujeme sčítání a roční bilance. U počasí uvádíme stanici a úplnost měření. Rok u pohlednice může označovat vydání. U historických jmen ulic ukazujeme jen doložené vazby. Mapové linie kontrolujeme měsíčně, roční bilanci ČSÚ čtvrtletně. Změny názvů a historické prameny posuzuje redakce. Datum, území a jednotku najdete u konkrétního údaje.','Bei Einwohnerzahlen unterscheiden wir Volkszählungen und jährliche Bevölkerungsbilanzen. Wetterdaten nennen Station und Vollständigkeit der Messreihe. Bei Ansichtskarten kann das Jahr die Veröffentlichung bezeichnen. Historische Straßennamen sind mit Belegen verknüpft. Straßenachsen prüfen wir monatlich, die jährliche Bevölkerungsbilanz vierteljährlich. Namensänderungen und historische Quellen werden redaktionell geprüft. Datum, Gebiet und Einheit stehen bei der jeweiligen Angabe.'),
  'about-sources':pick('Otevřít přehled zdrojů a licencí','Quellen und Nutzungsbedingungen ansehen'),
  'report-title':pick('Našli jste nepřesnost?','Haben Sie einen Fehler entdeckt?'),
  'report-note':pick('Vyberte kapitolu a připište údaj, opravu a případný pramen. Poznámku si můžete uložit jako textový soubor. Kontaktní místo pro odesílání připravujeme.','Wählen Sie das Kapitel und nennen Sie die Angabe, Ihre Korrektur und möglichst eine Quelle. Sie können den Hinweis als Textdatei speichern. Eine Kontaktmöglichkeit für die Übermittlung ist in Vorbereitung.'),
  'issue-label':pick('Kapitola','Kapitel'),'issue-description':pick('Údaj, oprava a pramen','Angabe, Korrektur und Quelle'),'issue-save':pick('Uložit poznámku (.txt)','Hinweis speichern (.txt)'),
  'return-top':pick('↑ Zpět na začátek','↑ Zum Anfang')
 };
 for(const [id,value] of Object.entries(words))set(id,value);
 const h=el('cover-title'),second=document.createElement('em');second.textContent=pick('pod lupou','unter der Lupe');h.replaceChildren(pick('Šluknov ','Schluckenau '),second);
 const r=memoryRecords.get('view'),img=el('cover-image');if(!img.hasAttribute('src'))img.src=r.image.src;
 img.alt=r.description[lang];el('cover-credit').href=r.image.catalog_url;set('cover-credit',r.creator+' · CC0');
 const zoom=el('cover-zoom');zoom.setAttribute('aria-label',mw().open+' · '+r.title[lang]);zoom.onclick=()=>memShow('view');
 for(const [id,label] of Object.entries({cs:'Čeština',de:'Deutsch',mapplus:pick('Přiblížit','Vergrößern'),mapminus:pick('Oddálit','Verkleinern'),mapreset:pick('Obnovit rozsah mapy','Kartenausschnitt zurücksetzen'),streetsearch:pick('Vyhledat název ulice','Straßennamen suchen')}))el(id).setAttribute('aria-label',label);
 document.querySelector('.language').setAttribute('aria-label',pick('Jazyk','Sprache'));el('chapters').setAttribute('aria-label',words['chapter-label']);
 for(const [from,to,cz,de] of adjacent){
   let nav=el('rc-'+from);if(!nav){nav=document.createElement('div');nav.id='rc-'+from;nav.className='rc-related';if(from==='demography')document.querySelector('.split').after(nav);else el(from).append(nav)}
   const a=document.createElement('a');a.href='#'+to;a.textContent=pick(cz,de)+' →';
   const index=document.createElement('a');index.href='#chapters';index.textContent=pick('Obsah atlasu','Kapitelübersicht');nav.replaceChildren(a,index);
 }
 const field=el('issue-chapter'),previous=field.value;field.replaceChildren(...rcSections.map((id,i)=>new Option(el(rcNav[i]).textContent,id)));if(previous)field.value=previous;
 set('issue-status','');
 el('issue-form').onsubmit=e=>{
   e.preventDefault();const note=el('issue-text').value.trim();if(!note){el('issue-text').focus();return}
   const file=new Blob([tr[lang].brand+' · 1.0-RC\n'+field.selectedOptions[0].text+' (#'+field.value+')\n\n'+note+'\n'],{type:'text/plain;charset=utf-8'});
   const url=URL.createObjectURL(file),a=document.createElement('a');a.href=url;a.download='sluknov-1.0-RC-'+field.value+'.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);
   set('issue-status',pick(' Soubor je připraven ke stažení.',' Die Datei steht zum Download bereit.'));
 };
}
