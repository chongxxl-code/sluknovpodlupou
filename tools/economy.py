"""Compile municipal observations for the offline atlas; keep missing observations missing."""
from decimal import Decimal
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
GROUPS=['business','work','housing','services','finance']
def bi(cs,de): return {'cs':cs,'de':de}
def source(cs,de,url,terms,license): return {'title':bi(cs,de),'url':url,'terms':terms,'license':license}

CSU='https://csu.gov.cz/podminky_pro_vyuzivani_a_dalsi_zverejnovani_statistickych_udaju_csu'
MOS='https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace'
MON='https://monitor.statnipokladna.gov.cz/ucetni-jednotka/00261688/monitoring'
RENT='https://mf.gov.cz/cs/rozpoctova-politika/podpora-projektoveho-rizeni/cenova-mapa/cenova-mapa-infografika'
DUK='https://data.gov.cz/datov%C3%A1-sada?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F70892156%2F1fdd8e72bedfc2cf53c322f799937ef3'
SOURCES={
 'mos':source('ČSÚ · městská a obecní statistika','ČSÚ · Gemeindestatistik',MOS,CSU,bi('CC BY 4.0','CC BY 4.0')),
 'res':source('ČSÚ · registr ekonomických subjektů','ČSÚ · Register wirtschaftlicher Einheiten','https://data.csu.gov.cz/datastat/info/SADA/RES03QOBCE',CSU,bi('CC BY 4.0','CC BY 4.0')),
 'nace':source('ČSÚ · CZ-NACE 2025','ČSÚ · CZ-NACE 2025','https://data.csu.gov.cz/datastat/info/SADA/RES02QNACEOBCE',CSU,bi('CC BY 4.0','CC BY 4.0')),
 'mpsv':source('MPSV · statistiky nezaměstnanosti','MPSV · Arbeitslosenregister','https://data.mpsv.cz/portal/sestavy/statistiky/trh-prace/nezamestnanost/statistiky-nezamestnanosti','https://data.mpsv.cz/web/data/podminky-uziti',bi('MPSV uvádí absenci autorských a zvláštních databázových práv.','MPSV weist keine Urheber- oder besonderen Datenbankrechte aus.')),
 'rent':source('MF ČR · cenová mapa nájemného','MF ČR · Mietpreiskarte',RENT,RENT,bi('Publikované hodnoty MF. Samostatná otevřená licence XLSX nedoložena.','Veröffentlichte Werte des MF. Keine gesonderte offene XLSX-Lizenz belegt.')),
 'monitor':source('MF ČR · MONITOR','MF ČR · MONITOR',MON,'https://monitor.statnipokladna.gov.cz/datovy-katalog/licence',bi('Vlastní podmínky MONITOR','Eigene Nutzungsbedingungen von MONITOR')),
 'stops':source('Ústecký kraj · CIS zastávky ÚK','Region Ústí · regionales Haltestellenregister',DUK,DUK,bi('NKD uvádí absenci autorských a zvláštních databázových práv.','Der nationale Katalog weist keine Urheber- oder besonderen Datenbankrechte aus.')),
 'train':source('DÚK · zastávkový jízdní řád U28','DÚK · Haltestellenfahrplan U28','https://jr.kr-ustecky.cz/','https://jr.kr-ustecky.cz/',bi('Výběr jednotlivých časových údajů. Samostatná licence listu nedoložena.','Auswahl einzelner Fahrzeiten. Keine gesonderte Lizenz für das Fahrplanblatt belegt.'))
}
METH={
 'res':bi('Celé subjekty se sídlem v obci na konci roku podle RES. Mezi registrovanými jsou také subjekty bez statisticky zjištěné aktivity. Jeden subjekt může mít více provozoven nebo mít provozovnu jinde.','Einheiten mit Sitz in der Gemeinde am Jahresende laut RES. Das Register enthält auch Einheiten ohne festgestellte Aktivität. Ein Unternehmen kann mehrere Betriebsstätten haben oder andernorts tätig sein.'),
 'act':bi('ČSÚ zjišťuje aktivitu z administrativních a statistických podkladů. Výběr podle sídla subjektu, stav ve 4. čtvrtletí. Z tohoto počtu nelze určit počet místních provozoven.','ČSÚ stellt die Tätigkeit anhand administrativer und statistischer Quellen fest. Sitz in der Gemeinde, Stand im vierten Quartal. Die Zahl der örtlichen Betriebsstätten lässt sich daraus nicht ableiten.'),
 'sector':bi('Registrované subjekty se sídlem v obci podle hlavní činnosti. Historické členění CZ-NACE. Aktuální oborový přehled níže používá změněnou klasifikaci CZ-NACE 2025.','Registrierte Einheiten nach Sitz und Haupttätigkeit. Historische CZ-NACE-Gliederung. Die neuere Branchenübersicht verwendet die geänderte CZ-NACE 2025.'),
 'pno':bi('Konec měsíce. Součet dosažitelných uchazečů ve věku 15–64 let dle trvalé adresy dělený součtem obyvatel 15–64 let, krát 100. Čitatel i jmenovatel se sčítají přes muže a ženy.','Monatsende. Erreichbare registrierte Arbeitsuchende von 15 bis 64 mit Hauptwohnsitz, geteilt durch alle Einwohner dieser Altersgruppe, mal 100. Zähler und Nenner summieren beide Geschlechter.'),
 'dec':bi('Prosincový stav MPSV v obecní statistice ČSÚ. Dosažitelní uchazeči 15–64 let jako podíl všech obyvatel stejného věku.','Dezemberstand des MPSV in der Gemeindestatistik. Erreichbare Arbeitsuchende von 15 bis 64 als Anteil der gleichaltrigen Bevölkerung.'),
 'app':bi('Všichni evidovaní uchazeči na konci roku podle úřadů práce. Chybějící roční záznam je v grafu mezera.','Alle registrierten Arbeitsuchenden am Jahresende laut Arbeitsverwaltung. Fehlende Jahresangaben erscheinen als Lücke.'),
 'emp':bi('Zaměstnaní obyvatelé obce podle obvyklého pobytu ve sčítáních 2011 a 2021. Místo zaměstnání může být i jinde. Mezi sčítáními se údaj neměří touto metodou.','Erwerbstätige nach üblichem Wohnort bei den Zählungen 2011 und 2021. Der Arbeitsort kann außerhalb liegen. Zwischen den Zählungen gibt es keine Beobachtung nach dieser Methode.'),
 'built':bi('Byty dokončené na území obce v daném kalendářním roce, včetně bytů získaných změnami dokončených staveb.','Im Kalenderjahr auf Gemeindegebiet fertiggestellte Wohnungen, einschließlich Wohnungen durch Umbau bestehender Gebäude.'),
 'stock':bi('Obecní řádky sčítání 2011 a 2021. Obydlenost se vztahuje k rozhodnému okamžiku sčítání. Neobydlený byt může sloužit například k rekreaci.','Gemeindeergebnisse der Zählungen 2011 und 2021. Die Belegung bezieht sich auf den Stichtag. Eine unbewohnte Wohnung kann beispielsweise als Ferienwohnung dienen.'),
 'rent':bi('Listopadové vydání za 3. čtvrtletí, každý rok stejná velikostní kategorie VK2. Odhad měsíčního nájemného za m² pro starší referenční byt bez služeb a energií, podle nabídek a modelu MF. Mzdové a příjmové údaje místních domácností v této řadě nejsou.','November-Ausgabe zum dritten Quartal, jeweils Größenklasse VK2. Modellierte Monatsmiete je m² für eine ältere Referenzwohnung ohne Betriebs- und Energiekosten, aus Angebotsdaten des Finanzministeriums. Angaben zum Haushaltseinkommen sind darin nicht enthalten.'),
 'kind':bi('Děti v mateřských školách vykázané pro území obce. Počet zapsaných dětí nevypovídá o volných místech.','Gemeldete Kinder in Kindergärten im Gemeindegebiet. Die Belegung gibt keine Auskunft über freie Plätze.'),
 'gp':bi('Samostatné ordinace praktických lékařů pro dospělé podle ÚZIS. Odloučená pracoviště jsou vedena jiným kódem. Údaj nevyjadřuje počet lékařů přijímajících pacienty.','Eigenständige Hausarztpraxen für Erwachsene laut ÚZIS. Außenstellen haben einen eigenen Code. Ob neue Patienten aufgenommen werden, wird nicht erfasst.'),
 'pharma':bi('Zařízení lékárenské péče definovaná ÚZIS včetně některých výdejen. Odloučená pracoviště mají vlastní ukazatel.','Einrichtungen der pharmazeutischen Versorgung laut ÚZIS, einschließlich bestimmter Ausgabestellen. Außenstellen haben einen eigenen Indikator.'),
 'senior':bi('Vykázaná kapacita domovů pro seniory na území obce. Údaj sleduje místa v těchto zařízeních bez informace o obsazenosti.','Gemeldete Platzkapazität in Seniorenheimen im Gemeindegebiet. Der Indikator enthält keine Angaben zur aktuellen Belegung.'),
 'fin':bi('Skutečné plnění rozpočtu města v běžných cenách po konsolidaci. Zdroj MF prostřednictvím ČSÚ, jednotka výkazu tis. Kč. Atlas zobrazuje mil. Kč.','Ist-Werte des konsolidierten Gemeindehaushalts in jeweiligen Preisen. MF über ČSÚ, Quelldaten in Tausend CZK, Darstellung in Millionen CZK.'),
 'cap':bi('Skutečné kapitálové výdaje města, rozpočtová třída 6, v běžných cenách. Běžné opravy se vykazují odděleně.','Tatsächliche investive Ausgaben der Gemeinde, Haushaltsklasse 6, in jeweiligen Preisen. Laufende Reparaturen werden getrennt verbucht.'),
 'debt':bi('Ukazatel u16 „Dluh“ města k 31. prosinci podle MONITORu. Jde o stav dluhu. Roční saldo, dluhová služba a celkové závazky jsou samostatné ukazatele.','Schuldenstand der Stadt am 31. Dezember, Indikator u16 „Dluh“ im MONITOR. Haushaltssaldo, Schuldendienst und Gesamtverbindlichkeiten sind gesonderte Größen.'),
}

def compile_economy(e):
    if e['municipality']!='562858' or e['ico']!='00261688':
        raise ValueError('Wrong municipality')
    series={}
    manifest=e['manifest']
    def add(key,group,cs,de,unit,source_id,method,rows,codes):
        points=sorted(rows,key=lambda point:point[0])
        if not any(r[1] is not None for r in points) or len({p[0] for p in points})!=len(points):
            raise ValueError(key)
        for _,value,file in points:
            if file not in manifest or (value is not None and not isinstance(value,(int,float))):
                raise ValueError(key)
        series[key]=dict(group=group,title=bi(cs,de),unit=unit,source=source_id,method=METH[method],
                         codes=codes,points=points)
    def mos(key,group,names,unit,method,codes,first,last=None,divisor=1):
        ids=codes.split('/')
        available=[int(y) for y,v in e['mos'].items() if v.get(ids[0]) not in (None,'i.d.','')]
        years=([2011,2021] if len(ids)>1 else range(first,(last or max(available))+1))
        points=[]
        for i,y in enumerate(years):
            code=ids[i] if len(ids)>1 else ids[0]
            raw=e['mos'][str(y)].get(code)
            v=None if raw in (None,'i.d.','') else float(Decimal(raw)/divisor)
            points.append([str(y),v,f'mos_data_{y}.csv'])
        add(key,group,*names,unit,'mos',method,points,codes)
    res=e['res']['RES03QOBCE']
    for key,ind,names,method in [('registered','4958_reg',('Registrované subjekty','Registrierte Einheiten'),'res'),('active','4958_akt',('Subjekty se zjištěnou aktivitou','Einheiten mit festgestellter Tätigkeit'),'act')]:
        rows=[[period[:4],values['0'][ind],'RES03QOBCE'] for period,values in res.items() if period.endswith('Q4') and ind in values['0']]
        if key=='registered':
            existing={p[0]:p[1] for p in rows}
            for y,obs in e['mos'].items():
                n=obs.get('160100')
                if y<'2025' and n and n!='i.d.':
                    if y in existing and existing[y]!=int(n):
                        raise ValueError(f'Historical RES/MOS mismatch: {y}')
                    if y not in existing:
                        rows.append([y,int(n),f'mos_data_{y}.csv'])
        codes='RES03QOBCE · KATP=0 · '+ind+(' / MOS 160100 (2000, 2003)' if key=='registered' else '')
        add(key,'business',*names,'count','res',method,rows,codes)
    # MOS 2025 shows an inconsistent zero stock. Use the independent register for totals.
    for key,code,cs,de in [('trade','160570','Obchod a opravy vozidel','Handel und Kfz-Reparatur'),('industry','160510','Průmysl','Industrie'),('construction','160560','Stavebnictví','Baugewerbe'),('hospitality','160590','Ubytování a stravování','Gastgewerbe')]:
        mos(key,'business',(cs,de),'count','sector',code,2010,2024)
    for yr,items in res.items():
        cell=items['0']
        if '4958_akt' in cell and cell['4958_akt']>cell['4958_reg']:
            raise ValueError('Activity exceeds registry')
    for period,items in e['res']['RES02QNACEOBCE'].items():
        if any('4958_reg' not in row or '4958_akt' not in row or row['4958_akt']>row['4958_reg'] for row in items.values()):
            raise ValueError(f'Incomplete industry register: {period}')
        for ind in ('4958_akt','4958_reg'):
            if sum(v.get(ind,0) for k,v in items.items() if k!='0') !=items['0'][ind] or (period in res and items['0'][ind]!=res[period]['0'][ind]):
                raise ValueError(f'Sector totals disagree: {period} {ind}')
    # The published MPSV series begins in January 2025 and reports at month-end.
    import calendar
    from datetime import date
    expected=date(2025,1,1)
    for stamp,group in sorted(e['monthly'].items()):
        month_end=expected.replace(day=calendar.monthrange(expected.year,expected.month)[1])
        if stamp!=month_end.isoformat() or set(group)!={'M','Ž'}:
            raise ValueError(f'Incomplete monthly MPSV series at {month_end}')
        expected=date(expected.year+int(expected.month==12),expected.month%12+1,1)
    rows=[]
    monthly_counts={}
    for when,groups in e['monthly'].items():
        def total(code):return sum(r[code] for r in groups.values())
        denom=total('pocet_obyvatel_vek_15_64')
        num=total('pocet_uchazeci_dosazitelni_trvala')
        if not (0<=num<=total('pocet_uchazeci_v_evidenci_trvala') and 0<=num<=denom and denom):
            raise ValueError(when)
        rows.append([when[:7],round(100*num/denom,4),'pno'])
        monthly_counts[when[:7]]=[num,denom]
    add('monthly','work','Podíl nezaměstnaných · po měsících','Anteil Arbeitsloser · monatlich','pct','mpsv','pno',rows,'MPSV · trvalá adresa')
    mos('unemp','work',('Podíl nezaměstnaných · prosinec','Anteil Arbeitsloser · Dezember'),'pct','dec','500020',2014,2024)
    mos('jobseek','work',('Uchazeči v evidenci · prosinec','Registrierte Arbeitsuchende · Dezember'),'people','app','501000',2000,2024)
    mos('employed','work',('Zaměstnaní obyvatelé · sčítání','Erwerbstätige Einwohner · Zensus'),'people','emp','410402/420402',2011)
    mos('built','housing',('Dokončené byty','Fertiggestellte Wohnungen'),'flats','built','121800',2000)
    for key,code,cs,de in [('flats','410701/420701','Všechny byty','Wohnungen insgesamt'),('occupied','410702/420702','Obydlené byty','Bewohnte Wohnungen'),('unoccupied','410713/420713','Neobydlené byty','Unbewohnte Wohnungen'),('rented','410709/420709','Obydlené nájemní byty','Bewohnte Mietwohnungen')]:
        mos(key,'housing',(cs,de),'flats','stock',code,2011)
    add('rent','housing','Modelové nájemné · VK2','Modellierte Miete · VK2','rent','rent','rent',
        [[y,v['rent'],v['file']] for y,v in e['rent'].items()],'MF · VK2')
    for key,code,first,cs,de,unit in [('kind','040310',2000,'Děti v mateřských školách','Kinder in Kindergärten','people'),('gp','070700',2000,'Ordinace pro dospělé','Hausarztpraxen für Erwachsene','count'),('pharma','071000',2000,'Zařízení lékárenské péče','Pharmazeutische Einrichtungen','count'),('senior','150160',2007,'Místa v domovech pro seniory','Plätze in Seniorenheimen','places')]:
        mos(key,'services',(cs,de),unit,key,code,first)
    for key,code,cs,de in [('cap','200602','Kapitálové výdaje','Investive Ausgaben'),('revenue','200402','Příjmy po konsolidaci','Konsolidierte Einnahmen'),('spending','200702','Výdaje po konsolidaci','Konsolidierte Ausgaben'),('balance','200802','Saldo rozpočtu','Haushaltssaldo')]:
        mos(key,'finance',(cs,de),'money','cap' if key=='cap' else 'fin',code,2003,divisor=1000)
    add('debt','finance','Dluh města k 31. prosinci','Schuldenstand am 31. Dezember','money','monitor','debt',
        [[y,r['u16']/1000000,f'mon-{y}.json'] for y,r in e['monitor'].items()],'MONITOR · u16')
    m=e['labour_check']
    if (m['rok']!='2024' or m['mesic']!='12' or m['obec']!='Obec/562858'
        or abs(Decimal(str(m['podilNezamestnanychOsob']))-Decimal(e['mos']['2024']['500020']))>Decimal('.0005')
        or abs(Decimal(m['dosazitelniUchazeci'])*100/Decimal(m['obyvatelstvo15_64'])-Decimal(e['mos']['2024']['500020']))>Decimal('.0001')
        or m['uchazeciOZamestnani']!=int(e['mos']['2024']['501000'])):
        raise ValueError('Historical MPSV/MOS cross-check failed')
    for year,fin in e['fin'].items():
        for a,b in {'4200':'200402','4220':'200602','4430':'200702','4440':'200802'}.items():
            if abs(Decimal(fin[a])-Decimal(e['mos'][year][b])*1000)>Decimal('.11'):
                raise ValueError(f'FIN/MOS mismatch {year}/{a}')
        if Decimal(fin['4200'])-Decimal(fin['4430'])!=Decimal(fin['4440']):
            raise ValueError('Invalid accounting identity')
        if abs(Decimal(fin['4440'])-Decimal(str(e['monitor'][year]['u6'])))>Decimal('.01'):
            raise ValueError('MONITOR balance mismatch')
    return dict(series=series,sources=SOURCES,files={k:v['url'] for k,v in manifest.items()},sectors=e['res']['RES02QNACEOBCE'],
                rents=e['rent'],monthly_counts=monthly_counts,stops=e['stops'],times=e['timetable'],checked=e['retrieved'])


def load_economy():
    return compile_economy(json.loads((ROOT/'data/evidence/economy.json').read_text(encoding='utf-8')))
