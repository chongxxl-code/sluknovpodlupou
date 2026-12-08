"""Static bilingual municipal finance spread. Tables use the same values as the chart."""
import json
from spending import panel
from city_finance import FILE,ROOT,url,validate
OUTLOOK='https://www.mestosluknov.cz/gallery/clanky16292/mesto_sluknov_strednedoby_vyhled_2027_-_2029.pdf'
PROJECT='https://www.mestosluknov.cz/cz/koncept-reseni-situace-sidliste-faq-casto-kladene-otazky.html'
def article(demo):
    records=json.loads(FILE.read_text());validate(records)
    pop={str(r['year']):r['population'] for r in demo['annual']}
    debt=json.loads((ROOT/'data/evidence/economy.json').read_text(encoding='utf-8'))['monitor']
    return ''.join(spread(lang,records,pop,debt) for lang in ['cs','de'])
def spread(lang,records,pop,debt):
    def t(cs,de):return cs if lang=='cs' else de
    def n(v,places=1):return f'{v:,.{places}f}'.replace(',',' ').replace('.',',')
    def table(headers,rows):
        return '<div class="fin-table"><table><thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table></div>'
    names=[t('Příjmy','Einnahmen'),t('Výdaje','Ausgaben'),'Saldo',t('Kapitálové výdaje','Investitionsausgaben'),t('Přijaté transfery','Empfangene Transfers')]
    year=t('Rok','Jahr')
    parts=[f'<article class="finance-spread" lang="{lang}"><h3>'+t('Hospodaření města','Der Stadthaushalt')+'</h3><p>'+t('Kolik město přijalo a kolik vydalo? Každý pár ukazuje uzavřený rok v běžných cenách po konsolidaci.','Wie viel nahm die Stadt ein und wie viel gab sie aus? Jedes Balkenpaar zeigt ein abgeschlossenes Jahr nach Konsolidierung zu laufenden Preisen.')+'</p><p><b>'+names[0]+'</b> · <em>'+names[1]+'</em> ('+t('mil. Kč','Mio. CZK')+')</p>']
    peak=max(max(r['income'][2],r['expenses'][2]) for r in records.values())
    for y,r in records.items():
        parts.append(f'<div class="fin-bars"><strong>{y}</strong><div>')
        for key,label in zip(['income','expenses'],names):
            v=r[key][2];parts.append(f'<div><i style="width:{70*v/peak:.2f}%"></i> {label} {n(v/1e8)} {t("mil. Kč","Mio. CZK")}</div>')
        parts.append('</div></div>')
    parts.append('<details><summary>'+t('Rozpočet a skutečnost po letech · Kč','Haushaltsplan und Ergebnis nach Jahren · CZK')+'</summary>')
    for y,r in reversed(list(records.items())):
        values=[r['income'],r['expenses'],[a-b for a,b in zip(r['income'],r['expenses'])],r['capital'],r['transfers']]
        human=f'https://monitor.statnipokladna.gov.cz/ucetni-jednotka/00261688/prehled?obdobi={y[2:]}12'
        raw_label=t('Zdrojová data (JSON)','Quelldaten (JSON)')
        parts.append(f'<h4><a href="{human}">{y} · MONITOR MF</a></h4><small><a href="{url(int(y))}">{raw_label}</a></small>'+table(['',t('Schváleno','Beschlossen'),t('Po změnách','Geändert'),t('Skutečnost','Ist')],[[label,*[n(x/100,2) for x in v]] for label,v in zip(names,values)]))
    parts.append('</details><details><summary>'+t('Na obyvatele a dluh města','Pro Kopf und Schuldenstand')+'</summary><p>'+t('Kč na obyvatele podle stavu ČSÚ k 31. prosinci. Poslední sloupec uvádí dluh celého města ke konci roku. Do roku 2021 jde o dobový ukazatel zadluženosti, od roku 2022 o ukazatel Dluh. Pomlčka značí chybějící srovnatelný údaj.','CZK je Einwohner nach dem Bevölkerungsstand des ČSÚ am 31. Dezember. Die letzte Spalte zeigt die Schulden der gesamten Stadt zum Jahresende. Bis 2021 gilt die damalige Kennzahl der Gesamtverschuldung, ab 2022 die Kennzahl Dluh. Ein Strich kennzeichnet eine Datenlücke.')+'</p>'+table([year,*names[:3],t('Dluh · Kč','Schulden · CZK')],[[y,*[n(v/100/pop[y],0) for v in [r['income'][2],r['expenses'][2],r['income'][2]-r['expenses'][2]]],n(r['debt']/100,2) if r['debt'] is not None else '—'] for y,r in records.items() if y in pop])+'</details>')
    parts.append(panel(lang,records,pop))
    parts.append('<h3>'+t('Co město plánuje','Was die Stadt plant')+'</h3><p>'+t('Návrh výhledu zveřejněný 4. prosince 2026. Částky zahrnují investice i opravy.','Entwurf der Finanzplanung vom 4. Dezember 2026. Die Ausgabenplanung umfasst Investitionen und Reparaturen.')+'</p>'+table([year,*names[:2],t('Investice a opravy','Investitionen und Reparaturen')],[[y,*[n(x/1000,3) for x in v]] for y,v in [(2027,[207971,238215,64313]),(2028,[235550,275000,85000]),(2029,[219000,235000,35000])]])+f'<p><a href="{OUTLOOK}">'+t('Návrh města · částky v milionech Kč','Städtischer Entwurf · Beträge in Mio. CZK')+'</a></p>')
    parts.append('<h4>'+t('Šluknovské sídliště','Die Wohnsiedlung in Šluknov')+'</h4><p>'+t('Město zveřejnilo koncept řešení sídliště. Popisuje možné kroky a jejich nároky na městské finance. Tento podklad dokládá záměr. Schválení staveb, zajištěné financování, zahájení ani dokončení z něj nelze určit.','Die Stadt hat ein Konzept zur Zukunft der Wohnsiedlung veröffentlicht. Es beschreibt mögliche Schritte und deren finanzielle Anforderungen. Belegt ist die Planungsidee. Baubeschluss, gesicherte Finanzierung, Baubeginn und Abschluss gehen aus dieser Quelle nicht hervor.')+f' <a href="{PROJECT}">'+t('Otázky a odpovědi města','Fragen und Antworten der Stadt')+'</a></p></article>')
    return ''.join(parts)
