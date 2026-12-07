# Výsledky nezávislého auditu 1.0-RC · 6. prosince 2026

| Zkouška | Výsledek | Doklad |
|---|---|---|
| Osm samostatných regresních sad v tools/test_*.py | Všechny skončily s návratovým kódem 0. Demografie a bilance, klima, ekonomika, ulice a mapa, historie, hranice, importní pojistky a celé vydání. | audit/regression.log |
| Odebraný srpen, zkrácený konec řady, pokles ročního počtu platných dní | Všechny tři vadné vstupy odmítnuty, referenční vstupy přijaty. | tools/test_import_coverage.py |
| Živý ČÚZK a náhradní data | 83/83 na 390 i 1280 px. Ověřen také výpadek a částečná odpověď. Pouze při živém testu dovolil prohlížeč TLS testovací proxy. | audit/maplive.log |
| Oddělený datový import bez sítě | Návratový kód 1, cílový kandidát nevznikl. Datové soubory odpovídají 0.95. | tools/update.py, kontrola integrity ZIP |
| Originální zdrojové soubory | 23/23, podrobný řádkový protokol se SHA-256. | audit/sample.py a sample.json |
| Licence, obrazové originály, uložené WebP | 7/7 shod. | audit/rights.log a photohashes.log |
| Chromium 143, Firefox 153 a WebKit 26.5 | Šest kombinací jádra a zobrazení, v každém německý mobilní viewport 320 px a český desktop 1280 px. Klávesnicový fokus, galerie, mapa, přeshraniční srovnání, TXT, bez chyby JS a porušení CSP ve scénáři. | audit/engines.py a engines.json |
| Přístupnost a výkon | Automatická axe kontrola obou jazyků v základním stavu bez hlášeného porušení testovaných pravidel. Pět lokálních běhů pro výkon. | audit/axe.log a performance.log |
| Distribuce | Kontrola CRC všech položek, sestavení v nové složce, bajtové srovnání všech výstupů Pages, samostatného HTML a vydaných dokumentů. | Distribuční kontrola při uzavření RC |

## Opakování

Z kořene rozbaleného projektu spusťte následující příkazy. Živé zdroje mohou mezitím publikovat novou revizi. Chybový návratový kód v negativní zkoušce obnovy je očekávaný.

```sh
python -m pip install -r requirements-test.txt
python -m playwright install --with-deps chromium firefox webkit
python tools/build_pages.py
set -e
for test in tools/test_*.py; do python "$test"; done
python audit/engines.py
python audit/sample.py
python tools/test_map.py --live
```

Skutečný GitHub runner, produkční HTTP na Pages, fyzický telefon, čtečka obrazovky a statistiky skutečných návštěvníků zůstávají mimo provedené zkoušky.

---

## Archiv předchozích vydání

# Testy vydání 0.95 RC · 6. prosince 2026

**Rozsah:** šest převzatých regresních sad a nová sada test_release.py. Provozní variantu jsme spustili na lokálním HTTP serveru. Samostatnou variantu jsme otevřeli přímo ze souboru v prohlížeči s vypnutou sítí.

| Oblast | Ověřeno |
|---|---|
| Nový vstup a navigace | Jediný hlavní nadpis, obě jazykové verze, německý přímý vstup, URL jazyka na HTTP, všechny kapitoly a související odkazy, odkaz pro přeskočení na kapitoly, titulní fotografie a návrat fokusu po Escape. |
| Opravenka a mobil | Zvolení kapitoly, zadání textu a skutečné stažení TXT včetně obsahu. Při prvním testu úzké obrazovky překrýval odkaz na začátek tlačítko pro stažení. Opravena svislá mezera mřížky; opakovaný test uspěl v obou jazycích, při všech třech šířkách a v obou distribučních variantách. |
| Přístupnost | Klávesnicové ovládání, viditelný fokus, chování při prefers-reduced-motion, lokalizované ovládání mapy, tlačítka se stavy, alternativní text a tabulky grafů. axe-core 4.10.3 v Chromiu při 390 px nenašel v základním zobrazení CZ ani DE porušení pravidel se značkami WCAG 2 A/AA a 2.1 A/AA. Výsledek platí pro tento automatický průchod. |
| Demografie a ulice | Deterministické opakování buildu. Podkladové bilance a kontrolní PDF, zlom při sčítání, tabulky obou jazyků, 83 ulic a vazby zachované podle identifikátorů. |
| Mapy | Snímek na zařízení, výpadek a neúplná odpověď služby. Živý ČÚZK poskytl 83/83 ulic při 1280 i 390 px. Ve srovnávací mapě ověřena poloha všech sedmi sídel vzhledem ke státní hranici. |
| Klima a historie | Prahy mrazu a tropických dnů, přestupný rok, chybějící měření, extrémy, stanice a deset kontrolních součtů. Galerie, časová osa, příběhy, srovnávací dvojice, licence, zvětšení, obousměrné propojení s mapou. |
| Ekonomika a hranice | Všech 25 ekonomických řad, obory, data dopravy, chybějící hodnota, klávesnice. Všech 245 ročních stavů v sedmi obcích, šest porovnání se Šluknovem, společné věkové hranice a zdrojové odkazy v CZ/DE. |
| Výpadek při importu | Test aktualizace RÚIAN proti nedostupnému síťovému připojení skončil s chybou. Cílová složka kandidáta nevznikla. Všech 19 souborů data/ je totožných s výchozím distribučním archivem 0.9. |
| Výkon | Přenosné HTML 4 033 805 B. HTML pro hosting 414 400 B (130 193 B po gzip v lokálním měření). Při prvním zobrazení se v pěti měřeních načetla pouze úvodní WebP 429 156 B; žádná externí služba. Medián DOMContentLoaded 137 ms při 390 px, Chromium na lokálním serveru, pět čerstvých kontextů bez simulace mobilní sítě. |
| Distribuce | Kontrola CRC všech položek archivu, čistý build obou variant z rozbaleného ZIP, shoda samostatného HTML a dokumentace, archiv obsahuje i oba GitHub workflows. |

**Reprodukce.** Po instalaci závislostí dle README spusťte `python tools/build_pages.py` a poté všechny soubory `tools/test_*.py`. Samostatné živé ověření: `python tools/test_map.py --live`. Pro sedm obrazů: `python tools/verify_memory_images.py` (vyžaduje Pillow) nebo s adresářem ověřených JPEG pomocí `--originals`. Pro zdrojové odkazy: `python tools/check_source_links.py`. Prohlížečové testy podporují volitelnou proměnnou CHROMIUM_PATH s cestou k již nainstalovanému Chromiu.

Fyzický iPhone, Safari, ruční test se čtečkou obrazovky a provoz na skutečné doméně zůstávají v RELEASE_CHECKLIST.md. Níže jsou podrobné testovací záznamy předchozích vydání.

---

# Ověření vydání 0.9 · 6. prosince 2026

| Kontrola | Výsledek |
|---|---|
| Výchozí verze | HTML a tři dokumenty 0.8 byly porovnány po bajtech s obsahem původního ZIP. Všechny převzaté soubory v data/ kromě rozšířeného katalogu se shodují s 0.8. |
| Národní bilance | 245 ročních stavů v sedmi obcích, vždy 1990–2024. V českých řádcích ověřena rovnice počáteční stav + narození − zemřelí + přistěhovalí − vystěhovalí = konečný stav. Překryv celé řady Šluknova se stávající demografií souhlasí. Saské sešity čteny výhradně podle sloupců FS, územního klíče a kategorie Insgesamt. |
| Společný referenční rok | Pro všech sedm obcí přesná shoda bilance k 31. 12. 2024, Eurostat LAU 2025 a národního profilu MOS/SKI. Kontrola přípustných součtů věkových skupin, chybějících skupin v malých obcích a jednoznačného výběru sloupce Wert místo okresu nebo země. |
| Mapa | Všech sedm bodů GeoNames na správné straně hranice podle výřezu polygonu RÚIAN. Ovládání výběrem a klávesnicí, přenos hodnoty mezi mapou a seznamem. |
| Nový modul | Chromium, přímo z file:// bez sítě. Šest dvojic obcí, oba jazyky, šířky 1280, 390 a 320 px. Pro každou dvojici přepnutí let 1990, 2011 a 2024, počet bodů a řádků, správnost zobrazené hodnoty, odkazy ke zdrojům, přeložený nadpis a kontrola vodorovného přetékání. |
| Regrese 0.8 | Prošly původní sady test_data, test_map, test_climate, test_memory a test_economy. Pokrývají demografické grafy a tabulky, historické názvy ulic, úplnost geometrie, nedostupné a neúplné odpovědi, počasí a výpadky měření, galerii, chronologii, příběhy, srovnání fotografií, 25 ekonomických řad a dopravní mapu. Při samostatné živé kontrole se v Chromiu načetla geometrie ČÚZK na desktopu i při mobilní šířce. |
| Reprodukce a distribuce | Dva importy ze stejných primárních souborů daly totožný border.json. Ověření CRC všech položek ZIP, rozbalení do prázdné složky, offline sestavení a bajtová shoda se samostatným HTML. README, AUDIT a TESTY v ZIP se shodují se samostatnými soubory. |

## Zopakování

Po instalaci závislostí popsaných v README spusťte z kořene projektu:

```sh
python tools/build.py
python tools/test_border.py
python tools/test_data.py
python tools/test_map.py
python tools/test_climate.py
python tools/test_memory.py
python tools/test_economy.py
python tools/test_map.py --live
```

Poslední příkaz potřebuje síť. Mobilní ověření proběhlo emulací šířek v Chromiu. Safari, Firefox a fyzické telefony nejsou součástí tohoto běhu.

---

# Ověření vydání 0.8 · 6. prosince 2026

Python 3.12.16, openpyxl 3.1.5, Chromium 143.0.7499.0 a Playwright 1.62.0. Testováno otevření souboru pomocí `file://`. Ekonomika a Paměť města byly v obou jazycích ověřeny při šířkách 1280, 390 a 320 px. Mobilní ověření proběhlo emulací rozměrů v Chromiu. Na fyzickém iPhonu ani v Safari tento běh neproběhl.

| Kontrola | Výsledek |
|---|---|
| Výchozí vydání | Samostatné soubory HTML, README, AUDIT a TESTY 0.7 se po bajtech shodují se stejnojmenným obsahem jeho ZIP. Původní datové soubory včetně geometrie, evidencí, klimatu a obrazů zůstaly shodné. Rozšířen byl společný katalog. |
| Import | Načteno všech 26 publikovaných ročníků MOS 2000–2025, dva celostátní exporty RES, obecní výřez měsíčního zdroje MPSV, starší prosincový export, osm XLSX MF, čtyři prosincové výstupy MONITORu, dva výkazy FIN, ARES, CIS a časové údaje jízdního řádu. Manifest eviduje skutečné URL i SHA-256. Opakování importu z těchto vstupů a čistý offline build daly stejné HTML. |
| Podniky a obory | MOS 0 v roce 2025 zůstala v evidenci původního zdroje. V produkční řadě je ověřených 827 registrovaných a 437 se zjištěnou aktivitou. Oborové součty v obou režimech se ve všech třech čtvrtletích rovnají publikovanému celku. Ověřen přepínač a pořadí podle četnosti. |
| Práce, byty a služby | Prosinec 2024 zkontrolován na původním obecním souboru MPSV včetně jmenovatele. U všech 22 novějších měsíců se porovnávají oba řádky pohlaví. Rozhraní ověřuje říjen 2026. U obou sčítání odpovídá součet obydlených a neobydlených bytů celku. Interval MF obsahuje bodový odhad ve všech vydáních. Chybějící hodnota u ordinací za rok 2023 zůstala v grafu i tabulce rozpoznatelná. |
| Hospodaření | Osm porovnání mezi dvěma městskými výkazy FIN a MOS v toleranci tiskové přesnosti. V obou letech přesná rovnost konsolidované příjmy minus výdaje = saldo v Kč a shoda s MONITORem. Dluh a saldo jsou samostatné ukazatele. |
| Mapa dopravy | Všech 40 převzatých stanovišť má jedinečnou dvojici uzel/sloupek a leží v polygonu obce. Výběr ze seznamu, ovládání bodu na mapě, souřadnice, vybraný směr z jízdního řádu a časy do Bad Schandau a Děčína. |
| Ekonomika v prohlížeči | V každé ze šesti kombinací jazyka a šířky vyzkoušeno všech 25 řad. Zkontrolovány přepínače, počet období a přístupných sloupců, hodnoty, odkazy ke konkrétním datům a počet řádků tabulky. Záporné saldo, nulové a chybějící hodnoty v evidenci, pohyb po grafu klávesnicí, přepnutí jazyka a výběr čtvrtletí. Bez externích požadavků při čtení, chyb JavaScriptu a vodorovného přetékání. |
| Regrese 0.7 | Demografické tabulky a rok 2021, 83 ulic, historické vazby, vyhledávání a vrstvy mapy. Při živé obnově ČÚZK na desktopu i při mobilní šířce načteno 83/83 ulic. Ověřeno chování při výpadku i neúplné odpovědi. Klimatické grafy a deset kontrolních součtů, stanice, prahy, chybějící dny. U Paměti města galerie, chronologie, odkazy, obě jazykové verze, zvětšování, srovnání fotografií a vazby na mapu. Sedm WebP reprodukcí rovněž znovu porovnáno s originály uloženými při vydání 0.7. |
| Distribuce | Kontrola CRC všech členů ZIP, rozbalení do prázdné složky, offline sestavení a porovnání výsledného HTML po bajtech. Samostatně dodávané README, AUDIT a TESTY souhlasí se soubory uvnitř ZIP. |

## Zopakování

```sh
python tools/build.py
python -m pip install playwright openpyxl
python -m playwright install chromium
python tools/test_economy.py
python tools/test_data.py
python tools/test_climate.py
python tools/test_memory.py
python tools/test_map.py --live
```

U testu živé mapy je třeba přístup k ČÚZK. Testovací prostředí pro tento běh používá výjimku pro TLS inspekci síťové proxy. Běžný atlas používá standardní HTTPS. Bez živé zkoušky lze spustit `python tools/test_map.py`. Čtení lokálního webu, datové ověření a prohlížečové testy fungují offline. Prohlížeč lze zadat proměnnou `CHROMIUM_PATH`. Při záměrné aktualizaci dat aktualizujte také očekávané hodnoty vydání a tento protokol.

## Archiv protokolu 0.7 a 0.6


Zkoušky proběhly na lokálním HTML v Chromiu 143.0.7499.0 přes Playwright 1.62.0, s Pythonem 3.12.16. Všechna níže uvedená ověření uspěla. Zkoušky rozložení na telefonu používají mobilní šířky Chromia. Fyzický iPhone ani Safari nebyly testovány.

| Zkouška | Výsledek ve verzi 0.7 |
|---|---|
| Původ souborů | Verze 0.7 vychází přímo ze ZIP 0.6. Čtyři samostatné soubory 0.6 byly porovnány po bajtech s obsahem ZIP. Data demografie a ulic, podklady ČSÚ, geometrie RÚIAN, doklady názvů a denní archiv ČHMÚ byly porovnány s původním balíčkem. |
| Pravost reprodukcí | Samostatná kontrola sedmi znovu stažených originálů a kontrola z archivovaných JPEG. Ve všech případech souhlasil SHA-1 s katalogem i SHA-256 s vydáním. Každý WebP byl vyroben znovu a po bajtech porovnán s vloženým obrazem. Pillow 13.0.0, libwebp 1.6.0. |
| Galerie a časová osa | Ve všech kombinacích CZ/DE a 1280, 390, 320 px bylo postupně vybráno všech 7 miniatur, dekódovány obrazy a prověřeny titulky i rozměry. Všech 12 záznamů se řadí chronologicky. Otevření detailu, odkaz na doložený pramen a licenci, přepnutí zvětšení, zavření Escape. V pěti odkazových položkách zůstává reprodukce prázdná. |
| Příběhy a mapa | Otevření vyprávění, přechod z příběhu na náměstí Míru a zpět k záznamu, skok z náměstí Republiky přímo na příběh kašny s umístěním klávesnicového fokusu. Porovnání snímků kostela 1916/2014 a přechod na ulici Farní. Build ověřil všechna ID ulic a vazby v obou příbězích. |
| Offline režim a rozvržení | Nový modul byl ovládán při odpojené síti. Žádné externí požadavky ani nezachycené chyby JavaScriptu. V obou jazycích při šířkách 1280, 390 a 320 px se stránka vešla do šířky okna. Samostatně zkontrolován desktopový a mobilní vzhled galerie. |
| Demografie, ulice a katalog | Stejný výsledek opakovaného sestavení, shoda tabulek s řadami, přerušení ročního grafu v roce 2021, kontrolní údaje z PDF ČSÚ, identita registru a dohledatelnost historických dvojic. Počet zdrojů odpovídá centrálnímu katalogu v obou jazycích. |
| Klima | Ověřeno deset kontrolních součtů, přestupný rok, chybějící údaje, teplotní prahy a extrémy. V obou jazycích a při desktopové i mobilní šířce prošly scénáře pro stanice, ukazatele, roky a tabulky. |
| ČÚZK | Uložená mapa, ovládání vrstev, hledání ulice, zoom, návrat, simulovaný výpadek i neúplná odpověď. Skutečná obnova od ČÚZK v desktopovém a mobilním rozložení vrátila 83 z 83 ulic v obou bězích. Použita testovací výjimka pro TLS inspekci síťové proxy pouze při testu. |
| Distribuce | Kontrola CRC všech členů ZIP, rozbalení do prázdné složky, nový offline build, shoda jeho HTML se samostatnou distribuovanou kopií i shoda všech tří dokumentů s obsahem ZIP. |

## Zopakování

Spusťte z kořene rozbaleného projektu. První sestavení, obrazová kontrola s lokálními originály a prohlížečové testy bez volby `--live` nepotřebují externí datovou službu. Závislosti a prohlížeč musí být již nainstalovány.

```sh
python tools/build.py
python -m pip install playwright Pillow==13.0.0
python -m playwright install chromium
python tools/test_data.py
python tools/test_climate.py
python tools/test_memory.py
python tools/test_map.py
python tools/test_map.py --live
python tools/verify_memory_images.py
```

Proměnná `CHROMIUM_PATH` může ukazovat na vlastní instalaci Chromia. Při další aktualizaci pramenů zopakujte také vizuální a licenční kontrolu u původce. Síťový test dokládá dostupnost služby v okamžiku zkoušky.

## Archiv protokolu 0.6

Python 3.12.16, openpyxl 3.1.5, Chromium 143.0.7499.0, Playwright 1.62.0. Stránka byla otevřena z místního souboru. Mobilní kontrola proběhla emulací šířky 390 px v Chromiu, desktopová při 1280 px. Samostatný běh v Safari na iPhonu nebyl součástí ověření.

| Zkouška | Ověřený výsledek |
|---|---|
| Původ vstupů | Samostatné HTML a README 0.5 souhlasily se zdrojovým ZIP. Verze 0.6 vznikla v oddělené kopii. |
| ČSÚ, opakovaný import | Síťová obnova a import z místních stažených podkladů vytvořily totožný výřez. Ověřeno 69 srovnatelných hodnot verze 0.5, navíc dva kontrolní výkazy. |
| ČSÚ, tabulky v prohlížeči | Pro všechny roky ve třech režimech souhlasí zobrazená hodnota a zdroj. Samostatná kontrola přerušení grafu v roce 2021 a výběru bodu klávesnicí. |
| ČÚZK, síťová obnova | Dva nezávislé importy měly shodné geometrie podle identifikátorů. Potvrzeny kontrolní dotazy na počet prvků. |
| ČÚZK, živý prohlížeč | Na obou šířkách prošly skutečné požadavky na službu. Zobrazeno 83 ulic, osm místních částí a hranice Šluknova. Prohlížeč použil síťovou proxy testovacího prostředí s výjimkou pro TLS inspekci. Produkční HTML používá standardní HTTPS. |
| ČÚZK, offline a chybové stavy | Před síťovým požadavkem je mapa úplná. Po simulovaném výpadku i chybějícím prvku jedné vrstvy zůstává kompletní stav. Při zkoušce se použila uložená skutečná geometrie. |
| Ovládání mapy | Historické zbarvení, výběr ulice, vyhledání bez diakritiky, skok na mapu, zoom, návrat, posun myší a klávesnicí, skrytí částí, zachování výběru po přepnutí jazyka. |
| Historické vazby | Vizuální porovnání 39 dvojic se stranou 4. Automaticky ověřena jedinečnost odkazů na místo v předloze a návaznost na aktuální kód. Textový doklad neposkytuje historickou geometrii. |
| ČHMÚ, integrita | Nové stažení sedmi CSV měření a tří číselníků dalo všech deset původních SHA-256. |
| ČHMÚ, výpočty a rozhraní | Úplný přestupný rok, vynechaný odhad, přesné prahy 0 a 30 °C, srážkový součet, roční průměr, shoda extrémů, všechny dostupné ukazatele v obou stanicích. Ověřeny body, roční tabulky, ovládání roku, odkazy na CSV a stav při chybějícím měření. |
| Regrese CZ/DE | Demografie, 83 ulic, 39 předběžných přiřazení, osm částí, mapa, klimatické grafy a centrální zdroje. Ověřeno zobrazení bez vodorovného přetékání na obou šířkách. |
| Reprodukovatelnost | Opakovaný offline build vytvořil totožné HTML. Ověřen i izolovaný obnovovací příkaz pro RÚIAN. |

Při jednom opakování živého testu jsme v čekacím limitu nezískali potvrzení obnovy. Pro pomalejší spojení nyní klient ponechá požadavku až 30 sekund. Dostupnost externí služby nemá vliv na uloženou mapu.

## Zopakování

```sh
python tools/build.py
python -m pip install playwright
python -m playwright install chromium
python tools/test_data.py
python tools/test_climate.py
python tools/test_map.py
python tools/test_map.py --live
```

Běžné regresní testy běží bez služby ČÚZK. Poslední příkaz vyžaduje internet. Volitelná proměnná `CHROMIUM_PATH` určuje vlastní binární soubor prohlížeče.


## Výpis posledního běhu

```text
Validated and built public/index.html
PASS: identical rebuild, census and year-end tables, 2021 break, PDF cross-checks, register identity, historical locators, ten ČHMÚ checksums, CZ/DE sources
Live response (1280px): Načtené ulice: 83 / 83. Živá data ČÚZK.
Live response (390px): Načtené ulice: 83 / 83. Živá data ČÚZK.
PASS: complete offline geometry, refresh, failed and partial service responses, history, zoom, reset, layer toggle, search, CZ/DE at 390 and 1280 px; live ČÚZK in Chromium
PASS: thresholds, leap year, missing days, extrema, offline desktop/mobile CZ/DE, climate, demography and street registry
```

## Kandidát 7. 12. 2026

Lokálně prošly test_border, test_climate, test_data, test_economy, test_import_coverage, test_map, test_memory a test_release. Test citací odhalil kromě Sluneční také duplicitní řádek Průchodu; opakovaný test po opravě prošel. V test_release kontrola přesunu po stisku Enter nyní čeká na skutečnou změnu URL; opakovaný test prošel. Dodatečný test_map --live získal 83/83 ulic při 1280 i 390 px. Ve statickém HTML bez JavaScriptu ověřeny oba jazyky, 16 ročníků financí, 83 ulic, příběh Pivovarské a šířka 320 px. Detektor desky: 40 položek ve výchozím porovnání, žádné nové při opakovaném čtení; lokální přidaný relevantní odkaz rozpoznán. Ověřena syntaxe shellových kroků monitoru. Ostré nasazení ani zotavení mezi produkčními službami neproběhlo.
