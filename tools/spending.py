"""Consolidated expenditure, two independent hierarchies from MONITOR."""
import json
from decimal import Decimal
from html import escape
from pathlib import Path
from urllib.request import urlopen

FILE=Path(__file__).resolve().parents[1]/'data/evidence/spending.json'
VIEWS=('odvetvovy','druhovy')
AREAS={
'10':('Zemědělství a lesy','Land- und Forstwirtschaft'),
'21':('Průmysl, obchod a služby','Industrie, Handel und Dienstleistungen'),
'22':('Doprava','Verkehr'),'23':('Vodní hospodářství','Wasserwirtschaft'),
'31':('Vzdělávání','Bildung'),'32':('Vzdělávání','Bildung'),
'33':('Kultura a památky','Kultur und Denkmalpflege'),'34':('Sport a volný čas','Sport und Freizeit'),
'35':('Zdravotnictví','Gesundheit'),'36':('Bydlení a komunální služby','Wohnen und kommunale Dienste'),
'37':('Životní prostředí','Umwelt'),'39':('Ostatní služby obyvatelům','Weitere Dienste für die Bevölkerung'),
'41':('Sociální dávky','Sozialleistungen'),'42':('Zaměstnanost','Beschäftigung'),
'43':('Sociální služby','Soziale Dienste'),'51':('Obrana','Verteidigung'),
'52':('Krizová připravenost','Krisenvorsorge'),'53':('Bezpečnost','Öffentliche Sicherheit'),
'55':('Požární ochrana a záchranný systém','Brand- und Rettungswesen'),
'61':('Veřejná správa a samospráva','Staatliche und kommunale Verwaltung'),
'62':('Další veřejné služby','Weitere öffentliche Dienste'),'63':('Finanční operace','Finanzgeschäfte'),
'64':('Ostatní činnosti','Sonstige Tätigkeiten')}
def url(year,view):
    return f'https://monitor.statnipokladna.gov.cz/api/rozpocet/{view}?ic=00261688&obdobi={year%100:02}12&cast=v&uzemi=true'

def parse(raw,total,capital,view):
    root=json.loads(raw,parse_float=Decimal)
    def amount(node):return int(round(Decimal(node['budget']['reality'])*100))
    if root['name']!='Město Šluknov' or amount(root)!=total:raise ValueError('Wrong subject or consolidated total')
    rows={}
    def visit(node,prefix):
        code=node['code']
        if not code.isdigit() or (not code.startswith(prefix) and not (view==VIEWS[0] and prefix in ('31','32') and code[:2] in ('31','32'))):raise ValueError('Invalid hierarchy')
        children=node.get('children',[])
        if children:
            if sum(amount(c) for c in children)!=amount(node):raise ValueError('Intermediate total mismatch')
            for c in children:visit(c,code)
        else:
            if len(code)!=4 or code in rows:raise ValueError('Duplicate or incomplete terminal code')
            if view==VIEWS[0] and code[:2] not in AREAS:raise ValueError('Unreviewed sector')
            rows[code]=[node['name'],amount(node)]
    for node in root['children']:visit(node,'')
    if sum(v for _,v in rows.values())!=total:raise ValueError('Incomplete extract')
    if view==VIEWS[1] and (any(k[0] not in '56' for k in rows) or sum(v for k,(_,v) in rows.items() if k.startswith('6'))!=capital):raise ValueError('Capital expenditure mismatch')
    return rows

def extract(year,finance,cache=None):
    result={}
    for view in VIEWS:
        if cache:raw=(cache/f'{view}-{year%100:02}.json').read_bytes()
        else:
            with urlopen(url(year,view),timeout=60) as f:raw=f.read()
        result[view]=parse(raw,finance['expenses'][2],finance['capital'][2],view)
    return result

def refresh(year,finance):
    data=json.loads(FILE.read_text(encoding='utf-8'));data[str(year)]=extract(year,finance)
    FILE.write_text(json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n',encoding='utf-8')

def panel(language,finance,pop):
    data=json.loads(FILE.read_text(encoding='utf-8'))
    if set(data)!=set(finance):raise ValueError('Missing expenditure breakdown')
    de=language=='de'
    def t(cs,ger):return ger if de else cs
    def number(x,places=0):return f'{x:,.{places}f}'.replace(',',' ').replace('.',',')
    def money(v):return number(Decimal(v)/100,2)
    unit=t('Kč','CZK')
    history={}
    parts=['<section class="spend"><h3>'+t('Kam jdou peníze města?','Wofür gibt die Stadt ihr Geld aus?')+'</h3>',
           '<p>'+t('Vyberte rok. Paragrafy třídí výdaje podle účelu, položky podle druhu platby. Oba pohledy rozepisují stejný celkový výdaj po konsolidaci. Podíl se počítá z výdajů celého města.','Wählen Sie ein Jahr. Die erste Gliederung zeigt den Zweck, die zweite die Art der Zahlung. Beide beschreiben dieselben konsolidierten Gesamtausgaben. Prozentangaben beziehen sich auf alle Ausgaben der Stadt. Amtliche Detailbezeichnungen stehen im tschechischen Original.')+'</p>']
    parts.append('<p><a href="https://www.hlidacstatu.cz/hledatSmlouvy?q=ico%3A00261688">'
                 + t('Prohlédnout smlouvy města na Hlídači státu',
                     'Verträge der Stadt auf Hlídač státu ansehen')
                 + '</a> · ' + t(
                     'Šluknov patří mezi obce bez rozšířené působnosti. Pro jejich smlouvy platí zákonná výjimka z povinného zveřejňování, takže registr zachycuje jen část smluv města.',
                     'Šluknov gehört zu den Gemeinden ohne erweiterten Zuständigkeitsbereich. Für ihre Verträge gilt eine gesetzliche Ausnahme von der Veröffentlichungspflicht. Das Register enthält daher nur einen Teil der Verträge der Stadt.')
                 + '</p>')
    def summary(label, amount, share, per_person=''):
        return (f'<summary><span class="spend-line"><span>{escape(label)}</span> '
                f'<strong>{money(amount)} {unit}</strong> '
                f'<small>{share} %</small> {per_person}</span></summary>')
    def detail(rows):
        return '<dl>'+''.join(f'<div><dt><span lang="cs">{escape(k)} · {escape(label)}</span></dt><dd>{money(amount)} {unit}</dd></div>' for k,(label,amount) in rows)+'</dl>'
    for year in sorted(data,reverse=True):
        year_data=data[year];total=finance[year]['expenses'][2];capital=finance[year]['capital'][2]
        for rows in year_data.values():
            if sum(v for _,v in rows.values())!=total:raise ValueError('Build total mismatch')
        parts.append(f'<details name="spend-{language}"><summary>{year}</summary><p><b>'+t('Celkové skutečné výdaje','Tatsächliche Gesamtausgaben')+f' · {money(total)} {unit}</b></p>')
        groups={}
        for code,value in year_data[VIEWS[0]].items():
            area=AREAS[code[:2]][int(de)]
            groups.setdefault(area,[]).append((code,value))
        for area,rows in sorted(groups.items(),key=lambda g:-sum(v for _,(_,v) in g[1])):
            amount=sum(v for _,(_,v) in rows);history.setdefault(area,{})[year]=amount
            share=number(100*amount/total,1)
            pp=(f'<small>{number(amount/100/pop[year])} '+t('Kč/obyv.','CZK je Einwohner')+'</small>') if year in pop else ''
            parts.append('<details class="spend-area">'+summary(area,amount,share,pp)+detail(rows)+'</details>')
        for prefix,amount,label in [('5',total-capital,t('Běžné výdaje','Laufende Ausgaben')),('6',capital,t('Kapitálové výdaje','Investitionsausgaben'))]:
            rows=[(k,v) for k,v in year_data[VIEWS[1]].items() if k.startswith(prefix)]
            if sum(v for _,(_,v) in rows)!=amount:raise ValueError('Build class mismatch')
            parts.append('<details class="spend-area">'+summary(label,amount,number(100*amount/total,1))+detail(rows)+'</details>')
        parts.append(f'<p>MONITOR MF · <a href="https://monitor.statnipokladna.gov.cz/ucetni-jednotka/00261688/prehled?obdobi={year[2:]}12">'+t('Přehled města','Stadtprofil')+'</a> · '+ ' / '.join(f'<a href="{escape(url(int(year),view))}">{label} JSON</a>' for view,label in zip(VIEWS,[t('Paragrafy','Aufgaben'),t('Položky','Zahlungsarten')]))+'</p></details>')
    parts.append('<h4>'+t('Vývoj podle oblasti','Entwicklung nach Aufgabenbereich')+'</h4>')
    for area,series in sorted(history.items()):
        peak=max(series.values()) or 1
        parts.append(f'<details><summary>{area}</summary><dl>')
        for y in sorted(data):
            value=series.get(y)
            text='—' if value is None else f'<meter min="0" max="{peak}" value="{max(0,value)}"></meter> {money(value)} {unit}'
            parts.append(f'<div><dt>{y}</dt><dd>{text}</dd></div>')
        parts.append('</dl></details>')
    parts.append('<p>'+t('Běžné ceny. Oficiální názvy paragrafů a položek odpovídají výběru MF pro příslušný rok. Oddíly 31 a 32 jsou sloučené do vzdělávání. Pomlčka znamená, že oblast ve výpisu chybí. Přepočet používá počet obyvatel ČSÚ k 31. prosinci.','Nominalbeträge. Die amtlichen Bezeichnungen stammen aus dem MF-Auszug für das jeweilige Jahr. Die Abschnitte 31 und 32 sind unter Bildung zusammengefasst. Ein Strich kennzeichnet einen fehlenden Bereich im Auszug. Pro-Kopf-Werte beruhen auf dem Bevölkerungsstand des ČSÚ am 31. Dezember.')+'</p></section>')
    return ''.join(parts)
