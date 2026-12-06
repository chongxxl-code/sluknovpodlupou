# Audit vydání 0.95 · 6. prosince 2026

**Původ.** Distribuční ZIP 0.9 byl rozbalen do nového adresáře. Samostatné HTML, README, AUDIT a TESTY 0.9 se před úpravami shodovaly s obsahem ZIPu. Všechny soubory v data/ vydání 0.95 se shodují s 0.9 po bajtech. RC mění prezentaci a provozní nástroje. Období původních řad a rozsah dřívější primární verifikace jsou popsány v oddílech jednotlivých vydání níže.

**Zdroje.** Kontrola zahrnula katalog, odkazy v evidencích podkladů, licence, meteorologický manifest, adresy v ekonomických řadách a pevné odkazy v rozhraní. V SOURCE_CHECK.json je výsledek pro 147 různých URL; 145 odpovědělo úspěšně. Test sleduje HTTP a typ odpovědi. Dostupná stránka sama nedokládá historickou interpretaci ani aktuálnost hodnoty. Dynamicky složené odkazy na jednotlivé ulice sdílejí zdroj RÚIAN. Při aktualizaci se musí zachovat kontrola identifikátoru, obsahu a metodiky. Stávající testy nad konkrétními daty proběhly samostatně.

| Nález | Řešení v atlasu |
|---|---|
| Odkaz na druhý katalogový záznam práce Žanety Lisé vrátil 404 | Bibliografický doklad zůstal evidován. Rozhraní označuje nedostupný druhý katalog a poskytuje funkční záznam [Theses.cz](https://theses.cz/id/sgofhz/). Práce se nereprodukuje. |
| Projektová stránka Interregu vrací automatickému čtení 429 | Vedle přímého odkazu přidán [protokol monitorovacího výboru, projekt 100736634](https://www.sn-cz2027.eu/data/downloads/files/259.pdf#page=16). Protokol dokládá rozhodnutí o projektu; závěrečné vyúčtování nebo dopad na návštěvnost jsou otevřené. |
| Datace archivních obrazů mísí rok vydání, pořízení a datum digitalizace | Titulní strana výslovně uvádí rok **vydání** 1908. Galerie vysvětluje dataci u konkrétního díla a odkazuje na katalog. U mapy se odlišuje datace předlohy a zpracování digitální kopie. |
| Obce a období přes hranici mají různé definice | Zachovány dvojice se stejnou věkovou hranicí, obecní klíče, samostatné národní profily a informace o územním a censusovém zlomu. |
| Mapa při výpadku ČÚZK | Uvnitř souboru je ověřená geometrie. Neúplná nebo chybná nová odpověď nepřepisuje použitelný snímek. |

**Obrazy a licence.** U sedmi položek byl z živého Wikimedia Commons imageinfo znovu porovnán kontrolní součet originálu a krátký název licence s archivovanými metadaty. Shoda 7/7. Sedm WebP bylo z původních uložených JPEG znovu vytvořeno a bajtově porovnáno s vydáním. Dvě položky CC0, tři označené Public domain a dvě CC BY-SA 4.0. Titulní strana využívá tutéž autorizovanou reprodukci CC0 s připsáním vydavatele a odkazem na obrazový katalog. Úplná evidence autorů, datací a licencí je v data/memory.json a data/evidence/memory-rights.json. Pět položek s přístupem přes odkaz nemá do vydání přiloženou reprodukci.

**Jazyky a design.** Nová úvodní stránka, výběr kapitol, tematické odkazy, vysvětlení metodiky, titulky snímku, klávesnicové popisky a opravenkový formulář mají české i německé znění. Původní názvy institucí, zdrojových souborů, ulic a archivních děl slouží k dohledání předlohy. Zvětšení pohlednice používá společný galerijní dialog. Opravenka vzniká pouze na zařízení čtenáře. Vlastní kontaktní kanál musí před jeho zveřejněním určit provozovatel.

---

# Audit 0.9 · Za hranicemi / Über die Grenze

**Území.** Šluknov, Jiříkov a Rumburk v okrese Děčín, Sohland an der Spree v zemském okrese Bautzen a Oppach, Neusalza-Spremberg a Ebersbach-Neugersdorf v zemském okrese Görlitz. Výběr zahrnuje menší obce, město podobné velikosti i dvě větší regionální centra. Identita podle obecních kódů brání záměně Jiříkova za stejnojmennou obec v jiném kraji. Saské územní celky obsahují i přidružené části. Bod na mapě je poloha sídla, u Ebersbach-Neugersdorf poloha Ebersbachu. Mapa obsahuje zjednodušený výřez skutečného polygonu ČR z RÚIAN, MapServer/19 Stat (ČÚZK, CC BY 4.0, stejné podmínky jako u mapového modulu). Polohy sídel jsou © GeoNames, CC BY 4.0.

| Datový celek | Výběr, původ a kontrola | Srovnatelnost |
|---|---|---|
| Obyvatelstvo 1990–2024 | 3 obecní řady v sešitu [ČSÚ okres Děčín](https://csu.gov.cz/docs/107516/5d42e436-9eae-4818-8b44-d3f5f199c66f/cz0421.xlsx), list CZ0421, sloupec Stav 31.12. U každého řádku kontrola bilanční rovnice. 4 × [Sasko, 9. RBV](https://www.bevoelkerungsmonitor.sachsen.de/gemeinden.html), Daten Gebietseinheit, Bevölkerung/Insgesamt, pouze FS 1990 až FS 2024. | Roční stav obce ve stejný den. CZ dobové území, DE stav území 1. 1. 2026 v celé řadě, včetně období před vznikem sloučených obcí. Saské základy registr 1990, Zensus 2011, od roku 2022 Zensus 2022. Česko také mění bilanční základ po sčítáních. Meziroční rozdíl nelze automaticky připsat stěhování. |
| Kontrola LAU | Osm ročníků Eurostatu 2018–2025, nezávislé distribuční soubory národních podání. Shoda všech sedmi nejnovějších hodnot s národními zdroji. | Eurostat označuje počet a plochu jako dobrovolné položky. Např. v listech LAU 2022 a 2023 je u Šluknova 5 727 a 5 743, zatímco bilance ČSÚ na konci let 2021 a 2022 uvádí 5 721 a 5 744. Graf proto používá výhradně národní bilance. Rozdíly a revize lze reprodukovat porovnáním polí lau a years. |
| Věková struktura | ČSÚ MOS, kódy 110900, 110930, 110990. Sasko FS 2024, AG1 65 und mehr, pro 0–14 součet AG2 unter 6 a 6 bis unter 15. Podíl = 100 × počet skupiny / stav obyvatelstva téže obce. | Stejná věková hranice v každém zobrazeném páru. U Oppachu a Neusalza-Sprembergu chybí podrobná tabulka AG2, proto u obou srovnávaných obcí pouze 0–64 a 65+. Prostřední skupina je dopočet do celku, zaokrouhlení podílů až při zobrazení. |
| České profily 2024 | [ČSÚ MOS](https://csu.gov.cz/produkty/databaze-mos-otevrena-data), obecní CSV a [číselník ukazatelů](https://opendata.csu.gov.cz/soubory/od/od_mos01/mos_ukaz.csv). Kódy v tools/border_import.py. | Registrované subjekty podle sídla včetně neaktivních. Migrace v osobách. Dokončené byty zahrnují i nové byty ve stávajících domech. Chybějící řádek či neveřejný údaj zůstává bez čísla. |
| Saské profily 2024 | Čtyři [Gemeindedatenblätter](https://www.statistik.sachsen.de/html/saechsische-kommunalindikatoren.html), verze 3.0, statistický rok 2024. V PDF pouze místní sloupec Wert u určitého popisu. Zdroj zahrnuje také krajská data a výhled 2045, které se neimportují. | Sociálně pojištění podle pracoviště, migrační saldo na 1 000 obyvatel přes hranici obce, podniky zpracovatelského průmyslu od 20 zaměstnanců, bytový fond včetně domovů. Přenocování se nezaměňují za lůžka nebo počet návštěvníků. |
| Doprava a spolupráce | Síť trilex RE2/RB61, U28 viz dopravní modul. Interreg 100736634, partnerství k Fukovu, podpora EFRR 670 756,97 €. Dokončení obnovy hřbitova v roce 2014 dokládá [Hlas severu č. 16, s. 4](https://www.varnsdorf.cz/files/hs/hs_2014-16.pdf#page=4), partnerství [Česko-německý fond budoucnosti](https://archiv.fondbudoucnosti.cz/aktuality/media/fukov-fugau-hrbitov-ve-znicene-vsi-letos-ceka-oprava-prisla-totiz-dotace-decinsky-denik). | Doložený výsledek staršího projektu je oddělen od podpory a cíle nového. Datum plánovaného konce neprokazuje finanční uzavření. Harmonizované dojezdové časy, dopad na zaměstnanost nebo návštěvnost nejsou doloženy. |

**Práva a příští kontrola.** ČSÚ uvádí CC BY 4.0, odkazy v katalogu. Saský statistický úřad umožňuje reprodukci s uvedením zdroje, s výjimkou práv třetích stran. Převzaty jsou obecní statistické hodnoty. Eurostat povoluje opětovné použití statistických dat s uvedením původu. Vlastní mapové body používají výřez dat GeoNames. Text k projektu a dopravě je vlastní shrnutí s odkazy, bez převzatých fotografií a jízdních řádů. Statistické podklady lze opakovaně stáhnout importérem. Projekt, dopravní linky a změny metodik ověřte před dalším vydáním samostatně.

**Odborné souvislosti.** Jan Haubert, [Kulturní a realizační předpoklady pro rozvoj cestovního ruchu na Šluknovsku](https://theses.cz/id/jf5lhu/). Kontext pro další interpretaci poskytuje také [literární rešerše česko-saského příhraničí](https://scholar.google.com/scholar?q=regional+development+Czech+Saxon+borderland). Přímé načtení výsledků Google Scholar vyžadovalo CAPTCHA. Z tohoto vyhledávání nebyl převzat žádný věcný závěr. Odborná literatura nebyla použita jako zdroj obecních statistických hodnot. Pro posouzení rozvojových příležitostí by bylo třeba změřit například přeshraniční dojížďku a změnu návštěvnosti před otevřením infrastruktury a po něm.

---

# Audit dat · 0.8 · 6. prosince 2026

Obec Šluknov je v RÚIAN vedena pod kódem **562858**. Účetní jednotka **Město Šluknov** má IČO **00261688**. Rozpočtové a statistické ukazatele používají odlišné územní a institucionální klíče. Identita byla ověřena také proti [ARES](https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/00261688). Údaje z okresu Děčín nebo Ústeckého kraje se nepřebírají jako obecní čísla.

## Evidence 25 časových řad

Období níže vymezuje první a poslední číselné pozorování ve vydání. Sloupec n udává počet skutečných hodnot. Vykázaná nula zůstává nulou, chybějící či chráněná hodnota zůstává v tabulce jako pomlčka. Informaci, zda konkrétní kód v původním výřezu chyběl nebo byl označen `i.d.`, zachovává evidence. Časové řady používají kód obce platný pro příslušný rok. Mapa je současný snímek.

| Řada | Období | n | Jednotka | Primární řada / kód | Metodika |
|---|---|---:|---|---|---|
| Registrované subjekty | 2000–2025 | 26 | počet | [ČSÚ · registr ekonomických subjektů](https://data.csu.gov.cz/datastat/info/SADA/RES03QOBCE) · RES03QOBCE · KATP=0 · 4958_reg / MOS 160100 (2000, 2003) | Celé subjekty se sídlem v obci na konci roku podle RES. Mezi registrovanými jsou také subjekty bez statisticky zjištěné aktivity. Jeden subjekt může mít více provozoven nebo mít provozovnu jinde. |
| Subjekty se zjištěnou aktivitou | 2010–2025 | 16 | počet | [ČSÚ · registr ekonomických subjektů](https://data.csu.gov.cz/datastat/info/SADA/RES03QOBCE) · RES03QOBCE · KATP=0 · 4958_akt | ČSÚ zjišťuje aktivitu z administrativních a statistických podkladů. Výběr podle sídla subjektu, stav ve 4. čtvrtletí. Z tohoto počtu nelze určit počet místních provozoven. |
| Obchod a opravy vozidel | 2010–2024 | 15 | počet | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 160570 | Registrované subjekty se sídlem v obci podle hlavní činnosti. Historické členění CZ-NACE. Aktuální oborový přehled níže používá změněnou klasifikaci CZ-NACE 2025. |
| Průmysl | 2010–2024 | 15 | počet | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 160510 | Registrované subjekty se sídlem v obci podle hlavní činnosti. Historické členění CZ-NACE. Aktuální oborový přehled níže používá změněnou klasifikaci CZ-NACE 2025. |
| Stavebnictví | 2010–2024 | 15 | počet | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 160560 | Registrované subjekty se sídlem v obci podle hlavní činnosti. Historické členění CZ-NACE. Aktuální oborový přehled níže používá změněnou klasifikaci CZ-NACE 2025. |
| Ubytování a stravování | 2010–2024 | 15 | počet | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 160590 | Registrované subjekty se sídlem v obci podle hlavní činnosti. Historické členění CZ-NACE. Aktuální oborový přehled níže používá změněnou klasifikaci CZ-NACE 2025. |
| Podíl nezaměstnaných · po měsících | 2025-01–2026-10 | 22 | % | [MPSV · statistiky nezaměstnanosti](https://data.mpsv.cz/portal/sestavy/statistiky/trh-prace/nezamestnanost/statistiky-nezamestnanosti) · MPSV · trvalá adresa | Konec měsíce. Součet dosažitelných uchazečů ve věku 15–64 let dle trvalé adresy dělený součtem obyvatel 15–64 let, krát 100. Čitatel i jmenovatel se sčítají přes muže a ženy. |
| Podíl nezaměstnaných · prosinec | 2014–2024 | 11 | % | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 500020 | Prosincový stav MPSV v obecní statistice ČSÚ. Dosažitelní uchazeči 15–64 let jako podíl všech obyvatel stejného věku. |
| Uchazeči v evidenci · prosinec | 2000–2024 | 23 | osoby | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 501000 | Všichni evidovaní uchazeči na konci roku podle úřadů práce. Chybějící roční záznam je v grafu mezera. |
| Zaměstnaní obyvatelé · sčítání | 2011–2021 | 2 | osoby | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 410402/420402 | Zaměstnaní obyvatelé obce podle obvyklého pobytu ve sčítáních 2011 a 2021. Místo zaměstnání může být i jinde. Mezi sčítáními se údaj neměří touto metodou. |
| Dokončené byty | 2000–2024 | 25 | byty | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 121800 | Byty dokončené na území obce v daném kalendářním roce, včetně bytů získaných změnami dokončených staveb. |
| Všechny byty | 2011–2021 | 2 | byty | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 410701/420701 | Obecní řádky sčítání 2011 a 2021. Obydlenost se vztahuje k rozhodnému okamžiku sčítání. Neobydlený byt může sloužit například k rekreaci. |
| Obydlené byty | 2011–2021 | 2 | byty | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 410702/420702 | Obecní řádky sčítání 2011 a 2021. Obydlenost se vztahuje k rozhodnému okamžiku sčítání. Neobydlený byt může sloužit například k rekreaci. |
| Neobydlené byty | 2011–2021 | 2 | byty | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 410713/420713 | Obecní řádky sčítání 2011 a 2021. Obydlenost se vztahuje k rozhodnému okamžiku sčítání. Neobydlený byt může sloužit například k rekreaci. |
| Obydlené nájemní byty | 2011–2021 | 2 | byty | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 410709/420709 | Obecní řádky sčítání 2011 a 2021. Obydlenost se vztahuje k rozhodnému okamžiku sčítání. Neobydlený byt může sloužit například k rekreaci. |
| Modelové nájemné · VK2 | 2019–2026 | 8 | Kč/m²/měsíc | [MF ČR · cenová mapa nájemného](https://mf.gov.cz/cs/rozpoctova-politika/podpora-projektoveho-rizeni/cenova-mapa/cenova-mapa-infografika) · MF · VK2 | Listopadové vydání za 3. čtvrtletí, každý rok stejná velikostní kategorie VK2. Odhad měsíčního nájemného za m² pro starší referenční byt bez služeb a energií, podle nabídek a modelu MF. Mzdové a příjmové údaje místních domácností v této řadě nejsou. |
| Děti v mateřských školách | 2000–2024 | 25 | osoby | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 040310 | Děti v mateřských školách vykázané pro území obce. Počet zapsaných dětí nevypovídá o volných místech. |
| Ordinace pro dospělé | 2000–2024 | 24 | počet | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 070700 | Samostatné ordinace praktických lékařů pro dospělé podle ÚZIS. Odloučená pracoviště jsou vedena jiným kódem. Údaj nevyjadřuje počet lékařů přijímajících pacienty. |
| Zařízení lékárenské péče | 2000–2024 | 24 | počet | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 071000 | Zařízení lékárenské péče definovaná ÚZIS včetně některých výdejen. Odloučená pracoviště mají vlastní ukazatel. |
| Místa v domovech pro seniory | 2010–2024 | 15 | místa | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 150160 | Vykázaná kapacita domovů pro seniory na území obce. Údaj sleduje místa v těchto zařízeních bez informace o obsazenosti. |
| Kapitálové výdaje | 2004–2025 | 22 | mil. Kč | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 200602 | Skutečné kapitálové výdaje města, rozpočtová třída 6, v běžných cenách. Běžné opravy se vykazují odděleně. |
| Příjmy po konsolidaci | 2004–2025 | 22 | mil. Kč | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 200402 | Skutečné plnění rozpočtu města v běžných cenách po konsolidaci. Zdroj MF prostřednictvím ČSÚ, jednotka výkazu tis. Kč. Atlas zobrazuje mil. Kč. |
| Výdaje po konsolidaci | 2004–2025 | 22 | mil. Kč | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 200702 | Skutečné plnění rozpočtu města v běžných cenách po konsolidaci. Zdroj MF prostřednictvím ČSÚ, jednotka výkazu tis. Kč. Atlas zobrazuje mil. Kč. |
| Saldo rozpočtu | 2004–2025 | 22 | mil. Kč | [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) · 200802 | Skutečné plnění rozpočtu města v běžných cenách po konsolidaci. Zdroj MF prostřednictvím ČSÚ, jednotka výkazu tis. Kč. Atlas zobrazuje mil. Kč. |
| Dluh města k 31. prosinci | 2022–2025 | 4 | mil. Kč | [MF ČR · MONITOR](https://monitor.statnipokladna.gov.cz/ucetni-jednotka/00261688/monitoring) · MONITOR · u16 | Ukazatel u16 „Dluh“ města k 31. prosinci podle MONITORu. Jde o stav dluhu. Roční saldo, dluhová služba a celkové závazky jsou samostatné ukazatele. |

## Kontroly, které ovlivnily výsledek

- **Subjekty a provozovny.** MOS za rok 2025 obsahuje u celkového počtu subjektů kód 160100 s hodnotou 0. Samostatná řada RES03QOBCE vykazuje k 31. 12. 2025 přesně 827 registrovaných a 437 se zjištěnou aktivitou. Pro roční součty používáme RES a jeho shodné společné roky s MOS. Chybějící roční řezy registrovaných v letech 2000 a 2003 doplňuje MOS kód 160100. U každého bodu tabulky je jeho skutečný soubor. Příčinu nuly dodavatel v obecním řádku nevysvětluje.
- **Oborová struktura.** RES02QNACEOBCE používá CZ-NACE 2025 od prvního čtvrtletí 2026. Pro každý ze tří kvartálů se součet skupin včetně nezjištěného oboru rovná celku, u obou stavů aktivity. Průmysl B–E je jeden agregát. Kategorie se nepřekrývají. Ve 3. čtvrtletí 2026 jde o 844 registrovaných a 428 se zjištěnou aktivitou. Historické obory končí v roce 2024 pod starší klasifikací. Statistiky sídel nezjišťují počet obchodů otevřených pro veřejnost.
- **Zaměstnání a evidence úřadu práce.** Ve sčítání bylo zaměstnaných obyvatel 1 891 (2011) a 2 138 (2021). Sčítací údaje se neopakují v mezilehlých letech. Prosinec 2024 byl ověřen přímo v historickém souboru MPSV: 334 dosažitelných, 3 465 obyvatel 15–64, 373 evidovaných uchazečů. Poměr dává po zaokrouhlení 9,64 %. U nových měsíců se pracuje s trvalou adresou a součty za obě pohlaví, kontaktní adresa má ve zdroji jiné sloupce. Z obecních počtů nelze odvodit počet pracovních míst přímo ve městě.
- **Byty.** Ve sčítání roku 2021 dávalo 2 322 obydlených a 332 neobydlených dohromady 2 654 bytů. Historická výstavba je roční tok dokončených bytů, sčítání sleduje stav fondu. Z rozdílu dvou sčítání nelze bez dalších podkladů odvodit počet dokončených nebo nabízených bytů.
- **Nájemné a dostupnost.** Ve všech osmi vydáních MF je na obecním řádku Šluknov kód 562858, bez dalšího katastrálního dělení. Pro kategorii VK2 uvádí třetí čtvrtletí 2026 odhad 179 Kč/m² měsíčně, mez 164–196, datovou pokrytost stupně 1 (0–30 pozorování). Interval podle definice MF zahrnuje 95 % očekávaných modelových hodnot. Model vychází z nabídek a používá standard referenčního bytu. Skutečné nájemní smlouvy, ceny prodaných bytů, čekací doby na městský byt ani časově srovnatelné příjmy místních domácností doloženy nebyly. Podíl nájemného na příjmu proto nevykazujeme.
- **Hospodaření.** Kódy 4200, 4220, 4430 a 4440 v účetních výkazech FIN 2-12 M po oba roky 2024 a 2025 odpovídají údajům MOS v rámci přesnosti publikovaných jednotek. Bereme sloupec výsledku od počátku roku. Za rok 2025 činí konsolidované příjmy 207 546 893,57 Kč, výdaje 227 346 664,64 Kč, z toho kapitálové 74 618 241,55 Kč. Rozdíl −19 799 771,07 Kč odpovídá jak FIN (řádek 4440), tak MONITORu (u6). V souhrnné tabulce č. 1 stejného městského PDF je u skutečnosti uvedeno −19 980 tis. Kč. Do grafu vstupuje hodnota odpovídající podrobnému výkazu.
- **Zadlužení.** MONITOR uvádí k 31. 12. 2025 místní dluh 3 954 742,11 Kč. Městská tabulka čerpání úvěrů uvádí k témuž dni 0 Kč. Jde o různá vymezení. Řada ve webu používá přímo u16 od roku 2022. Starší verze monitoringu mají jiné ukazatele pod podobnými kódy, proto je nespojujeme do jedné řady. Částky zůstávají v evidenci v původní jednotce.
- **Služby a doprava.** Statistiky škol, zdraví a sociálních služeb popisují vykázané děti, zařízení či kapacitu. Dostupnost zdravotní péče podle čekací doby z nich určit nelze. V CIS se pro každý záznam testuje poloha vůči hranici obce včetně případných vnitřních prstenců. Test pracuje s dvojicí uzel/sloupek, takže zachytí i Valdek bez názvu města v označení. Čtyřicet dvojic uzel/sloupek patří k 19 různým identifikátorům uzlů. Některé sloupky mají totožnou polohu. Vrstva neměří docházkovou vzdálenost, frekvenci spojů ani bezbariérovost. Jízdní řád platí od 14. 12. 2025 do 12. 12. 2026, vybrané jízdní doby platí pro uvedený směr a spoje, které do stanice zajíždějí.

## Zdroje, práva a obnova

| Vydavatel | Doklad a podmínky | Obnova |
|---|---|---|
| [ČSÚ · městská a obecní statistika](https://csu.gov.cz/databaze-mos-otevrena-data-dokumentace) | [CC BY 4.0](https://csu.gov.cz/podminky_pro_vyuzivani_a_dalsi_zverejnovani_statistickych_udaju_csu) | Roční CSV a číselník MOS. |
| [ČSÚ · registr ekonomických subjektů](https://data.csu.gov.cz/datastat/info/SADA/RES03QOBCE) | [CC BY 4.0](https://csu.gov.cz/podminky_pro_vyuzivani_a_dalsi_zverejnovani_statistickych_udaju_csu) | Čtvrtletní CSV, pro časovou řadu čtvrté čtvrtletí. |
| [ČSÚ · CZ-NACE 2025](https://data.csu.gov.cz/datastat/info/SADA/RES02QNACEOBCE) | [CC BY 4.0](https://csu.gov.cz/podminky_pro_vyuzivani_a_dalsi_zverejnovani_statistickych_udaju_csu) | Čtvrtletně po zveřejnění řezu. |
| [MPSV · statistiky nezaměstnanosti](https://data.mpsv.cz/portal/sestavy/statistiky/trh-prace/nezamestnanost/statistiky-nezamestnanosti) | [MPSV uvádí absenci autorských a zvláštních databázových práv.](https://data.mpsv.cz/web/data/podminky-uziti) | Průběžný měsíční export, výběr podle kódu a trvalé adresy. |
| [MF ČR · cenová mapa nájemného](https://mf.gov.cz/cs/rozpoctova-politika/podpora-projektoveho-rizeni/cenova-mapa/cenova-mapa-infografika) | [Publikované hodnoty MF. Samostatná otevřená licence XLSX nedoložena.](https://mf.gov.cz/cs/rozpoctova-politika/podpora-projektoveho-rizeni/cenova-mapa/cenova-mapa-infografika) | Listopadové XLSX každého roku, konkrétní řádek a sloupce O až W. |
| [MF ČR · MONITOR](https://monitor.statnipokladna.gov.cz/ucetni-jednotka/00261688/monitoring) | [Vlastní podmínky MONITOR](https://monitor.statnipokladna.gov.cz/datovy-katalog/licence) | Prosincová odpověď na obecní IČO a rok. |
| [Ústecký kraj · CIS zastávky ÚK](https://data.gov.cz/datov%C3%A1-sada?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F70892156%2F1fdd8e72bedfc2cf53c322f799937ef3) | [NKD uvádí absenci autorských a zvláštních databázových práv.](https://data.gov.cz/datov%C3%A1-sada?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F70892156%2F1fdd8e72bedfc2cf53c322f799937ef3) | Nový export stanovišť, prostorový výběr s novou nebo zachovanou hranicí RÚIAN. |
| [DÚK · zastávkový jízdní řád U28](https://jr.kr-ustecky.cz/) | [Výběr jednotlivých časových údajů. Samostatná licence listu nedoložena.](https://jr.kr-ustecky.cz/) | Po změně jízdního řádu ověřit nový list, zastávku, směr, platnost a vybrané minuty. |

Přímá URL a celý SHA-256 zdrojových distribucí jsou v manifestu u pracovního výřezu. Převzaté jednotlivé hodnoty z městských PDF a jízdního řádu odkazují na vydavatele. Otevřenou licenci celých dokumentů nemáme doloženou. V ZIP jsou výřezy faktických údajů, bez kopií těchto PDF a bez celostátních seznamů podnikatelů nebo adres jednotlivců.

[Účet města 2024 včetně FIN](https://www.mestosluknov.cz/gallery/clanky15445/zaverecny_ucet.pdf) · [Účet města 2025, řádek 4440 na PDF straně 26](https://www.mestosluknov.cz/gallery/clanky15941/zaverecny_ucet.pdf#page=26) · [Historický export MPSV za prosinec 2024](https://data.mpsv.cz/od/soubory/nezamestnanost-v-obcich/nezamestnanost-v-obcich-12-2024.json)

Odborné kontextové vyhledávání na Theses.cz našlo například práci Pavla Krále o vzdělávání v sociálně vyloučených lokalitách Šluknovska. Je vedena jako regionální kontext. Číselné řady pocházejí od vydavatelů obecních statistik. Přímý dotaz na Google Scholar vrátil HTTP 429. [Theses.cz](https://theses.cz/id/tm7y5r/) · [Google Scholar – dotaz k regionu](https://scholar.google.com/scholar?q=Sluknovsko+socioekonomicky+rozvoj+bydleni)

## Archiv vydání 0.7 a 0.6


Základem byla ověřená kopie vydání 0.6. HTML, README, audit i protokol dodané samostatně se shodovaly se soubory ve výchozím ZIP. Níže je evidence nové sbírky. Následuje původní audit demografie, mapy, ulic a klimatu.

## Katalog Paměti města

Rok v časové ose může označovat datum vydání, pořízení fotografie nebo období popsané v kronice. Přesný význam uvádí každý záznam. Prohlídka obrazů proběhla porovnáním skutečného digitálního souboru s katalogovým záznamem, popisky na obraze a tam, kde to lze, s dalším pramenem. U odkazovaných dokumentů odpovídá míra ověření dohledanému dokladu. U vysokoškolské práce a saské mapy jde o bibliografické ověření. Databáze uchovává tento rozdíl v poli `verification_level` a v konkrétní česko-německé poznámce.

| Rok | Materiál a původ | Zpřístupnění | Doklad a omezení lokalizace |
|---|---|---|---|
| 1843 | **Kašna na plánu náměstí** · Stabilní katastr · Iva Jaburková (2014) | Pouze odkaz, obrazová licence nedoložena | Ověřena reprodukce a její popis v městských novinách. Archivní signatura originálního listu zůstává otevřená. [Iva Jaburková · Šluknovské noviny 08/2014, s. 16](https://www.mestosluknov.cz/gallery/clanky10146/sn0814.pdf#page=16) · [Město Šluknov · Kamenná empírová kašna](https://www.sluknov.cz/mesto/pamatky/kamenna-empirova-kasna) |
| 1895 | **Dvě strany tržiště** · Anonymní autor | volné dílo | Dvě pole jsou popsána jako Marktplatz. Identifikaci současného náměstí podporuje městský historický rozbor s mapou z roku 1843. [Sluknov 1895](https://commons.wikimedia.org/wiki/File:Sluknov_1895.jpg) · [Iva Jaburková · Šluknovské noviny 08/2014, s. 16](https://www.mestosluknov.cz/gallery/clanky10146/sn0814.pdf#page=16) · [Město Šluknov · Kamenná empírová kašna](https://www.sluknov.cz/mesto/pamatky/kamenna-empirova-kasna) |
| 1898 | **Kraj čtený podle hornin** · Josef Preidel · Josef Fiedler · SchiDD (2019) | CC BY-SA 4.0 | Titul je čitelný na listu. Bibliografické údaje knihy potvrzuje katalog SOA Litoměřice. Mapa není v atlasu georeferencována. [Schluckenau-Karte](https://commons.wikimedia.org/wiki/File:Schluckenau-Karte.jpg) · [SOA Litoměřice · Josef Fiedler, 1898](https://katalog.soalitomerice.cz/Record/SOA.49009) · [Josef Fiedler · Heimatskunde des politischen Bezirkes Schluckenau](https://books.google.com/books?id=B8qS36PXajgC) |
| 1906 | **Pozdrav z Ptačího vrchu** · Brück & Sohn Kunstverlag Meißen | CC0 | Katalog spojuje oba dobové názvy s Ptačím vrchem u Císařského. Přesná poloha dřevěné stavby nebyla doložena. [07171-Kaiserswalde-1906-Gruß vom Fliegelberg-Brück & Sohn Kunstverlag](https://commons.wikimedia.org/wiki/File:07171-Kaiserswalde-1906-Gru%C3%9F_vom_Fliegelberg-Br%C3%BCck_%26_Sohn_Kunstverlag.jpg) |
| 1906 | **Psaní přes Bahnhofstraße** · Jos. Lüschen, Schluckenau · Zeno.org 20000662542 | volné dílo | Dobový název potvrzuje i seznam tabulek z roku 1945. Přesný záběr nebyl spojen s dnešním úsekem ulice. [Schluckenau (CZ), Tschechien - Bahnhofstraße (Zeno Ansichtskarten)](https://commons.wikimedia.org/wiki/File:Schluckenau_(CZ),_Tschechien_-_Bahnhofstra%C3%9Fe_(Zeno_Ansichtskarten).jpg) · [Jan Němec · Šluknovské noviny 08/2020, s. 4](https://www.mestosluknov.cz/gallery/clanky12013/sn0820.pdf#page=4) |
| 1908 | **Věž a komín nad Šluknovem** · Brück & Sohn Kunstverlag Meißen | CC0 | Ověřeno podle obrazu, tištěného názvu města a katalogového čísla. Stanoviště fotografa zůstává neurčené. [09473-Schluckenau-1908-Blick auf Schluckenau-Brück & Sohn Kunstverlag](https://commons.wikimedia.org/wiki/File:09473-Schluckenau-1908-Blick_auf_Schluckenau-Br%C3%BCck_%26_Sohn_Kunstverlag.jpg) |
| 1916 | **Kostel nad střechami** · Anonymní autor · Fotohistorie | volné dílo | Katalog určuje kostel číslem ÚSKP 36773/5-3968. NPÚ u stejného čísla uvádí adresu Farní 154. [Sluknov Vaclav 1916](https://commons.wikimedia.org/wiki/File:Sluknov_Vaclav_1916.jpg) · [NPÚ · kostel sv. Václava, Farní 154](https://pamatkovykatalog.cz/pravni-ochrana/kostel-sv-vaclava-148654) |
| 1943 | **List 4952 · Schluckenau** · SLUB Dresden · Kartensammlung | Pouze odkaz, obrazová licence nedoložena | Ověřen katalogový záznam a signatura. Z tohoto listu nejsou přebírány souřadnice. [SLUB Dresden · Blatt 4952, Schluckenau](https://katalog.slub-dresden.de/id/0-1323723668) |
| 1945 | **Co stálo na uliční tabulce** · MěNV Šluknov · Jan Němec (2020) | Pouze odkaz, obrazová licence nedoložena | Horní výřez, řádek 40. Vazba na dnešní Farní vychází ze jména. Původní průběh ulice není doložen. [Jan Němec · Šluknovské noviny 08/2020, s. 4](https://www.mestosluknov.cz/gallery/clanky12013/sn0820.pdf#page=4) |
| 2013 | **Soupis drobných sakrálních památek** · Žaneta Lisá · UJEP | Pouze odkaz, obrazová licence nedoložena | Bibliografický záznam Theses.cz porovnán s katalogem univerzitní knihovny. [Žaneta Lisá · Theses.cz, 2013](https://theses.cz/id/sgofhz/) · [Knihovna UJEP · bibliografický záznam](https://arl.ujep.cz/arl-ujep-repo/en/detail-ujep_us_cat-0181350-Dokumentace-drobnych-nemovitych-sakralnich-pamatek-na-uzemi-mesta-sluknov/) |
| 2014 | **Věž od severu** · MartinVeselka | CC BY-SA 4.0 | Autorský popis uvádí severní pohled a stejné číslo památky jako u pohlednice z roku 1916. [Šluknov - kostel sv. Václava od severu](https://commons.wikimedia.org/wiki/File:%C5%A0luknov_-_kostel_sv._V%C3%A1clava_od_severu.JPG) · [NPÚ · kostel sv. Václava, Farní 154](https://pamatkovykatalog.cz/pravni-ochrana/kostel-sv-vaclava-148654) |
| 2019 | **Přechod za knihovnou** · Město Šluknov | Pouze odkaz, obrazová licence nedoložena | Strana 17 výslovně jmenuje ulici. Mapa ukáže její dnešní průběh bez odhadu přesného místa přechodu. [Kronika města Šluknov 2019, s. 17](https://www.mestosluknov.cz/gallery/clanky10575/kronika_mesta_sluknov_-_zapis_za_rok_2019.pdf#page=17) |

## Obrazová práva a digitální úpravy

- **Brück & Sohn** zpřístupnili obě nakladatelské pohlednice pod CC0. Nad celkovým pohledem na Šluknov je v katalogu číslo 09473, u Ptačího vrchu číslo 07171.
- **Pohlednice tržiště a kostela** katalog uvádí jako anonymní díla s označením PD-anon-70-EU. **Bahnhofstraße** pochází ze sbírky Zeno.org, záznam 20000662542, a nese v katalogu označení PD-Art-Zeno a PD-old-100-1923. Údaj o volném díle vztahujeme ke konkrétním obrazům.
- **Geologická mapa** má tři různé role. Josef Preidel sestavil mapu, Josef Fiedler je autorem svazku a digitální reprodukci z roku 2019 zveřejnil SchiDD pod CC BY-SA 4.0. **Severní pohled na kostel** pořídil MartinVeselka 10. září 2014, rovněž CC BY-SA 4.0. Obě reprodukce v balíčku jsou poskytovány za stejných podmínek jako zdrojové soubory. [Text licence CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- Při výrobě WebP se respektuje orientace z metadat, celý původní výřez a poměr stran. Obraz se proporcionálně zmenší nejvýše na 1850 × 1550 px. Galerie používá celé vyobrazení, v pásu miniatur se zobrazuje náhledový výřez. Kliknutím lze otevřít detail. Odkaz na katalog vede k originálu v plném rozlišení. Žádné retuše ani kolorování. Vybraná pole z odpovědí katalogu a kontrolní součty vydaných souborů jsou součástí ZIP.

## Otevřené otázky a meze výkladu

- **Kostel sv. Václava.** Pohlednice i fotografie odkazují na ÚSKP 36773/5-3968. NPÚ doplňuje adresu Farní 154. Vazba vede na dnešní Farní, přesný půdorys stavby ani poloha fotografa se do mapy nekreslí. Pro geometrické překrytí nebo srovnání se stavem roku 2026 by bylo třeba doložit odpovídající nové stanoviště.
- **Kašna.** Pro obě dnešní náměstí máme slovní doklady. Katastrální výřez je reprodukován na s. 16 městských novin, obr. 4. Samostatnou archivní signaturu původního listu a přesné souřadnice jednotlivých stanovišť se nepodařilo potvrdit. Příběh uvádí podle článku přemístění na Malé náměstí v roce 1913 a návrat na náměstí Míru v červnu 1999.
- **Bahnhofstraße, Ptačí vrch a panoráma.** Dobový název se vyskytuje na kartě či v katalogu. Záznam Bahnhofstraße neprokazuje přesný úsek dnešní ulice. Stanoviště dalších dvou záběrů a poloha dřevěné stavby zůstávají otevřené. Bez kartografického podkladu nejsou přidány body ani historické geometrie.
- **Další prameny.** Prostudovány byly české městské fotografie, digitalizované noviny a kronika, Památkový katalog, záznam SOA Litoměřice, německá sbírka Brück & Sohn, Zeno.org a saský katalog SLUB. U pěti položek vedeme pouze odkazy. Do galerie nebyla převzata další pohlednice hostince bez dostatečného místního doložení.
- **Odborné práce.** Zápis práce Žanety Lisé (UJEP, 2013) byl dohledán přes Theses.cz a porovnán s univerzitním katalogem. Výsledková stránka Google Scholar pro dotaz „Schluckenau Fiedler Heimatskunde“ vyžadovala ověření přístupu. Bibliografii Fiedlerova svazku dokládá katalog SOA Litoměřice. Rešerše nepokrývá všechny dosud nezpracované fondy.

## Archiv auditu vydání 0.6

Výchozí ZIP verze 0.5 byl rozbalen jako nová pracovní kopie. Samostatné HTML a README dodané s verzí 0.5 byly po bajtech shodné se soubory v jejím ZIP.

## Demografie

| Obsah verze 0.5 | Primární kontrola | Výsledek |
|---|---|---|
| 15 sčítání, obyvatelé a domy | 28 řádků ČSÚ 170240-17 a dva sloupce lexikonu 2024, List1, ř. 1890 | 30/30 shod. Vyloučen řádek části města stejného jména. |
| 11 stavů 2015–2025 | Okresní tabulka CZ0421, obec 562858, stav 31. 12. | 11/11 shod. |
| Pohyb 2020–2025 | Narození, zemřelí, přistěhovalí, vystěhovalí, šest řádků téže tabulky | 24/24 shod. Ověřena bilanční rovnice uvnitř každého roku. |
| Věk k 31. 12. 2025 | OBY02F, obě pohlaví dohromady, kód obce 562858 | 4/4 shod po zaokrouhlení. Děti 17,8 %, věk 15–64 let 61,6 %, věk 65+ let 20,6 %, průměrný věk 41,7 roku. |
| Starší kontrolní snímek | Regionální PDF ČSÚ k 1. 1. 2025, s. 1 | 2 846 mužů + 2 783 žen = 5 629 obyvatel, průměr 41,4 roku. Druhý regionální výkaz potvrzuje také bilanci roku 2024. |

Kurzy.cz, Stats.cz a DatováMapa.cz byly ve verzi 0.5 sekundárními dodavateli. Produkční demografické hodnoty nyní vznikají přímo z ČSÚ. Katalogové stránky ČSÚ slouží pro nalezení distribuce. Dokladem hodnoty je vybraný řádek souboru. Všechny původní číselné hodnoty mohly zůstat. Rozdíl mezi koncem 2020 (5 727), bilančním začátkem 2021 (5 597), sčítáním 2021 (5 490) a koncem 2021 (5 721) je ve zdrojích doložen.

## Současná mapa a registr

Všechny páry kód + název se v původním registru a živé odpovědi ČÚZK shodovaly. Dotazy na počty vrátily 83, 8 a 1. Ve snímku jsou skutečné geometrie pro každý z těchto prvků. Převzaté souřadnice zůstávají v EPSG:4326. Jde o definiční čáry ulic a body částí obce. Výběr odpovídá obci 562858. Souřadnice se nedopočítávaly.

## Historické vazby

Vizuální čtení dvou výřezů strojopisu „Seznam orientačních tabulek“ z 24. 7. 1945. Číslování řádků začíná vždy první dvojicí příslušného výřezu. Horní výřez začíná Adolf Hitlerplatz, dolní Neubaugasse. Každý z 39 přiřazených dnešních názvů má konkrétní doklad textové dvojice. Zbývajících 44 ulic je vedeno bez přiřazení.

Změny oproti 0.5: Bautzenstrasse → Bautznerstrasse (Budišínská), Schillerstrasse → Schillergasse (Palackého), Stadtwallgasse → Stadtmühlgasse (Pivovarská). V české položce u Franzosenweg nahradila ediční značka […] nejisté místo v přepisu; současný název Francouzská je ověřený v RÚIAN. Nové dnešní ulice nebyly přidány podle podobnosti jména.

| Dnešní název a RÚIAN | Německý zápis | Český zápis | S. 4, výřez a řádek | Poznámka |
|---|---|---|---|---|
| B. Němcové · 94447 | Neubaugasse | Ul. Bož. Němcové | dolní 1 | V dolním výřezu je u stejného českého názvu také Wildemanngasse (ř. 34). |
| Budišínská · 94439 | Bautznerstrasse | Budišínská | horní 7 | — |
| Dr. Edvarda Beneše · 94463 | Dresdnerstrasse bis Brunnen | Ul. Dr. Ed. Beneše | horní 13 | „bis Brunnen“ omezuje zápis na úsek. Následující řádek uvádí Dresdnerstrasse samostatně. |
| Farní · 94498 | Kirchsteig | Farní | horní 40 | — |
| Francouzská · 94528 | Franzosenweg | Francouz[…]ká | horní 17 | V českém strojopisu je přepisovaný znak. Dnešní pravopis pochází z RÚIAN. |
| Hálkova · 94552 | Th. Körnerstrasse | Hálkova | dolní 20 | — |
| Hřbitovní · 94587 | Friedhofgasse | Hřbitovní | horní 18 | — |
| Husova · 94595 | Wagnergasse | Husova | dolní 25 | — |
| J. K. Tyla · 94633 | Jordangasse | Ul. J. K. Tyla | horní 33 | — |
| Jiřího z Poděbrad · 94617 | Kreuzbergsiedlung | Ul. Jiřího z Poděbrad | horní 46 | Kreuzbergsiedlung je v předloze dvakrát, pokaždé s jiným českým názvem. |
| Jungmannova · 94625 | Sommerweg | Jungmannova | dolní 16 | — |
| K. H. Borovského · 94714 | Fünfhausgasse | Ul. K. H. Borovského | horní 22 | — |
| K. H. Máchy · 94722 | Kreuzbergsiedlung | Ul. K. H. Máchy | horní 45 | Kreuzbergsiedlung je v předloze dvakrát, pokaždé s jiným českým názvem. |
| Koželužská · 94676 | Gerbergasse | Koželužská | horní 24 | Tentýž český název se vyskytuje i u Johannisgasse (horní výřez, ř. 32). |
| Krokova · 94692 | Waldhausergasse | Krokova | dolní 26 | — |
| Luční · 94749 | Wiesengasse | Luční | dolní 33 | — |
| Mlýnská · 94765 | Schlossmühlgasse | Mlýnská | dolní 12 | — |
| Na Hrázi · 94803 | Augasse - Auplatz | Na hrázi | horní 4 | — |
| Na Můstku · 94811 | Brückengasse | Na můstku | horní 8 | — |
| Na Příkopě · 94820 | Am Graben | Na příkopě | horní 3 | — |
| nám. Republiky · 94790 | Platz der Befreiung | Nám. Republiky | dolní 5 | — |
| Nerudova · 94838 | Henkegasse | Nerudova | horní 28 | — |
| Obecní · 94846 | Kordongasse | Obecní | horní 43 | — |
| Ostrovní · 94854 | Inselgasse | Ostrovní | horní 30 | — |
| Palackého · 94862 | Schillergasse | Ul. Dr. Fr. Palackého | dolní 11 | — |
| Pivovarská · 94871 | Stadtmühlgasse | Pivovarská | dolní 18 | — |
| Potoční · 94889 | Ufergasse | Potoční | dolní 22 | Další řádek uvádí Wassergasse se škrtnutým českým názvem Potoční. |
| Přemyslova · 94901 | Dammgasse | Přemyslova | horní 10 | — |
| Rumburská · 94960 | Rumburgerstrasse | Rumburská | dolní 9 | — |
| Smetanova · 94994 | Waisenhausgasse | Smetanova | dolní 24 | — |
| Sokolská · 95001 | Fr. L. Jahngasse | Sokolská | horní 20 | — |
| Stříbrohorská · 95010 | Silberberggasse | Stříbrohorská | dolní 15 | — |
| Studniční · 95028 | Brunnengasse | Studniční | horní 9 | — |
| Tkalcovská · 95109 | Webergasse | Tkalcovská | dolní 30 | — |
| Tyršova · 95125 | Schulsteingasse | Tyršova | dolní 13 | — |
| Zahradní · 95150 | Löwengasse | Zahradní | horní 49 | — |
| Zámecká · 95168 | Hofegang | Zámecká | horní 29 | — |
| Zeyerova · 95176 | Kaschelgasse | Ul. Julia Zeyera | horní 38 | — |
| Židovská · 95184 | Judenberg | Židovská | horní 34 | — |

## Klima

Opětovná kontrola sedmi distribucí staničních měření a tří číselníků ČHMÚ proběhla porovnáním SHA-256 s manifestem verze 0.5. Všech deset souborů se shodovalo. Zůstává oddělená šluknovská srážková řada (90 úplných let) a teplotní řady Šluknova a Varnsdorfu. Výpočet ročních agregací a dostupnost jazykových variant pokrývají regresní testy. ERA5-Land a soukromé stanice byly pouze kandidáty v dřívější rešerši. Do výpočtů nevstupují.

## Otevřené otázky

| Otázka | Důsledek pro čtenáře | Co by ji uzavřelo |
|---|---|---|
| Historický průběh ulic a nepřerušená identita | Barevné čáry v režimu 1945 používají současnou geometrii. Zvláště nejednoznačné případy mají poznámku u položky. | Dobový plán, parcelní identifikace a porovnání včetně dalších přejmenování. |
| Nejisté písmeno u Francouzské a právní režim reprodukce | Web ukazuje označený přepis a odkaz na faksimilii. | Nahlédnutí do originálu ve fondu MěNV Šluknov, případně souhlas držitele práv k obrazové reprodukci. |
| Historické území a definice sčítání | Snímky mají různý referenční územní stav a dobové definice obyvatel a domů. | Před interpretací lokálních změn podrobná rekonstrukce území pro daný rok. |
| Klimatické trendy a chybějící denní hodnoty | Přemístění stanice a výběr úplných let mohou ovlivnit sklon. Po roce 1943 není místní řada teplot v tomto archivu. | Samostatná homogenizační studie nebo nalezení doložené další místní řady. |
| Aktuálnost dat po vydání | Web zůstává datovaným offline snímkem. Živá mapa přijme jen vrstvy slučitelné s registrem vydání. | Nový import, build a regresní zkouška podle README. |
