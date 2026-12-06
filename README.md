**Veřejný atlas / Öffentlicher Stadtatlas:** [Šluknov pod lupou](https://sluknovpodlupou.pages.dev/) · [Schluckenau unter der Lupe](https://sluknovpodlupou.pages.dev/?lang=de)

Produkce běží na Cloudflare Pages jako statické HTML a WebP. Soukromý staging používá samostatnou adresu.

**Veřejný zdrojový projekt.** Platné provozní podmínky jsou v [PROVOZ.md](PROVOZ.md) a [RESOURCE_BUDGET.md](RESOURCE_BUDGET.md). Podmínky užití dat a fotografií jsou evidovány u jednotlivých zdrojů v AUDIT.md a data/. Dvě reprodukce CC BY-SA 4.0 jsou převody do WebP se zachovanou licencí. Zveřejněním repozitáře se neuděluje jednotná otevřená licence ke všem souborům.

# Šluknov pod lupou / Schluckenau unter der Lupe · 1.0-RC

Nezávislý audit z 6. prosince 2026 je v RELEASE_AUDIT.md. Aktuální výsledek testů je na začátku TESTY.md. Verze 0.95 zůstává samostatnou zálohou.

**Otevření:** samostatný soubor `sluknov-pod-lupou-v1.0-RC.html` nebo `public/index.html` z archivu. Titulní pohlednici lze zvětšit. Obsah pod ní vede k jednotlivým kapitolám. Německé vydání otevře tlačítko DE, na webu také parametr `?lang=de` (například `/?lang=de#border`). V O projektu lze uložit poznámku k nepřesnosti do vlastního souboru. Atlas ji nikam neodesílá. Všechna původní data jsou součástí balíčku.

**Deutsch.** Die HTML-Datei lokal öffnen und oben DE wählen. Die Titelseite führt über eine Ansichtskarte von 1908 in den Atlas. Über das Kapitelverzeichnis und die Querverweise lassen sich Karten, historische Quellen und Statistiken erkunden. Unter „Über das Projekt“ kann ein Korrekturhinweis als eigene Textdatei gespeichert werden. Die Übermittlung an die Redaktion ist noch nicht eingerichtet.

### Dvě sestavení

| Použití | Příkaz | Výstup |
|---|---|---|
| Offline / archiv | `python tools/build.py` | `public/index.html` se všemi sedmi obrazy uvnitř souboru |
| Web | `python tools/build_pages.py` | `dist/index.html`, sedm WebP se jménem odvozeným z kontrolního součtu, `dist/_headers` |

Obě varianty vycházejí ze stejných šablon a dat. Sestavení potřebuje pouze Python 3.12 a standardní knihovnu. V kořeni projektu jsou `tools/`, `data/`, `public/` a `.github/`. Pro prohlížečové testy nainstalujte `pip install -r requirements-test.txt` a `python -m playwright install chromium`. Při ověřování reprodukcí podle JPEG originálů je navíc potřeba Pillow. Importy používají openpyxl, Poppler (pdftotext) a pro hranici GDAL (ogr2ogr).

### GitHub a Cloudflare Pages po schválení

1. Rozbalte ZIP včetně skryté složky `.github`. Kořen rozbaleného projektu použijte jako kořen soukromého repozitáře. Do gitu patří i ověřený `public/index.html`, zdrojové obrazové soubory a datové snímky. `dist/` se sestavuje při nasazení.
2. V Actions spustí `Atlas checks` offline build, ověření shody vygenerovaných souborů a všechny funkční testy. Kandidát se kontroluje v pull requestu. Určete jednu schválenou produkční větev a před sloučením vyžadujte úspěšný výsledek „test“.
3. Po rozhodnutí vlastníka o zveřejnění vytvořte **Cloudflare Pages**, připojte repozitář a zvolte produkční větev. Nastavte preset **None**, kořen projektu, příkaz `python3 tools/build_pages.py` a výstup **dist**. Nastavte odpovídající verzi Pythonu 3.12 v prostředí sestavení. Web nevyžaduje Functions, databázi, klíče, externí fonty ani analytiku.
4. První spojení s Pages může ihned spustit nasazení. Nastavení preview větví a přístup k náhledovým URL patří k rozhodnutí o zveřejnění. Pro zatím soukromé zkoušky použijte `python -m http.server 8000 --bind 127.0.0.1 --directory dist`. Po nasazení projděte poslední oddíl RELEASE_CHECKLIST.md.
5. Při chybě vraťte v Pages předchozí úspěšné produkční vydání a v gitu vraťte příslušnou změnu. Záloha 0.9 je samostatný archiv. Žádný zde dodaný workflow nemá příkaz pro deploy ani oprávnění zapisovat do repozitáře.

[Cloudflare Pages – nastavení GitHubu](https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/) · [Preview](https://developers.cloudflare.com/pages/configuration/preview-deployments/) · [GitHub – spouštění plánovaných workflow](https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)

### Obnova dat

Příkaz `python tools/update.py ../candidate --only ruian` vytvoří kandidáta v nové složce. Volby jsou ruian, economy, climate, demography a border. Zdrojová pracovní kopie zůstává čitelná po celou dobu. Neúspěšný import nebo build nedokončenou složku nezpřístupní. Katalog Paměti města a historických vazeb zůstává redakční prací, včetně ověření reprodukčních práv.

| Zdroj | Připravený rytmus | Kontrola při přijetí |
|---|---|---|
| ČÚZK a ekonomika | Každý měsíc | Identita obce, úplnost vrstev, změny počtu ulic a historických přiřazení, jednotky a srovnání zdrojů |
| ČSÚ demografie, ČHMÚ, srovnání CZ/DE | Ročně v červenci, každý modul také na vyžádání | Bilanční rovnice, úplnost měření, územní klíče, zdrojové ročníky a přerušení řad |
| Historické dokumenty, projektové výsledky, licence a jízdní řády | Při změně pramene a před vydáním | Bibliografická shoda, doklad výsledku, platnost jízdního řádu, autor a práva |

Aktuální pravidla obnovy a rezervy obsahuje [RESOURCE_BUDGET.md](RESOURCE_BUDGET.md). Kalendářní obnova je vypnutá. Pro ručně vybranou novou edici jsou potřeba ověřená rezerva účtu a výslovné povolení obnovy.

Níže pokračuje dokumentace datových modulů v pořadí vydání.

---

# Šluknov pod lupou / Schluckenau unter der Lupe · 0.9

Otevřete **public/index.html** nebo samostatné **sluknov-pod-lupou-v0.9.html**. V horním menu zvolte **Za hranicemi**. Kliknutím na bod mapy nebo výběrem obce porovnáte se Šluknovem jednoho ze šesti sousedů. Volba roku mění zvýrazněné body a rozdíl počtu obyvatel. Pod grafem lze rozbalit všech 35 dvojic hodnot a otevřít zdrojové sešity. Věkové složení a národní profily mají pevný referenční rok 2024.

**Deutsch.** Die HTML-Datei lokal öffnen, oben **DE → Über die Grenze** wählen. Über die Karte oder die Auswahlliste eine Gemeinde auswählen. Der Jahresvergleich reicht von 1990 bis 2024. Die Altersgrafik und die Gemeindeprofile beziehen sich auf 2024. Externe Quellen sind direkt an den Tabellen verlinkt.

### Reprodukce vydání

Offline sestavení potřebuje Python 3. Pro nový import nainstalujte openpyxl a systémový nástroj pdftotext (Poppler) a ogr2ogr (GDAL) pro výřez státní hranice. Použijte čerstvý adresář cache pro nové stažení nebo původní cache pro identické opakování. SHA-256 a skutečné adresy souborů jsou uloženy v data/evidence/border.json pod sources. Změny schématu či rozpor při ověření vyžadují kontrolu před přijetím nové edice.

```sh
python tools/build.py
python -m pip install openpyxl playwright
python -m playwright install chromium
python tools/update.py ../sluknov-09-obnova --only border
python tools/test_border.py
```

Přímé opakování v pracovní kopii umožňuje `python tools/border_import.py --cache ../border-cache`, poté `python tools/build.py`. Rozsah let je připnutý k ověřeným vydáním. Nové období přidejte až po ověření společného roku, věkových definic, územní platnosti a nových saských listů. Projekt nepoužívá server ani službu pro dlaždice. Předchozí kapitoly a jejich postupy jsou zdokumentovány níže.

---

# Šluknov pod lupou / Schluckenau unter der Lupe · 0.8

Otevřete `public/index.html` nebo samostatný soubor `sluknov-pod-lupou-v0.8.html` a v horním menu vyberte **Ekonomika a život ve městě**. Obsah obou souborů je totožný. Všech šest témat ekonomiky i předchozí kapitoly fungují v prohlížeči bez připojení. V ekonomických grafech je 381 číselných pozorování ve 25 řadách. Internet potřebují externí zdroje, síťová aktualizace a volitelná živá obnova mapy.

**Deutsch.** Die Datei direkt im Browser öffnen, **DE** und **Wirtschaft und Stadtleben** wählen. 25 Reihen zeigen Unternehmen, Arbeit, Wohnen, Versorgung und Stadtfinanzen. Unter **Verkehr** sind die Haltepositionen im Stadtgebiet und ausgewählte Fahrzeiten der U28 zu finden. Jahr, Kennzahl und Branche lassen sich ändern. Die Tabellen führen jeweils zur Quelle des gewählten Wertes.

## Jak číst vydání 0.8

| Téma | Co lze prozkoumat |
|---|---|
| Podnikání | Vývoj počtu subjektů podle sídla, zvlášť subjekty se zjištěnou aktivitou. Čtyři historické oborové řady a nový přehled všech odvětví za tři čtvrtletí 2026. Volba čtvrtletí i aktivity mění pořadí oborů. |
| Práce | Zaměstnaní obyvatelé ve dvou sčítáních, prosincová evidence uchazečů a dlouhodobý podíl nezaměstnaných. Od ledna 2025 také měsíční podíl podle trvalé adresy, spočtený z čitatele a jmenovatele MPSV. |
| Bydlení | Dokončené byty od roku 2000, velikost a obydlenost fondu ve sčítáních 2011 a 2021. Odhad nájemného MF pro kategorii VK2 ve třetím čtvrtletí 2019–2026 s intervalem a velikostí místního vzorku v pásmech. |
| Služby | Děti v mateřských školách, samostatné ordinace praktiků pro dospělé, zařízení lékárenské péče a místa v domovech pro seniory. |
| Finance města | Skutečné příjmy, výdaje, kapitálové výdaje a saldo. Stav dluhu na konci let 2022–2025 pochází z MONITORu. Částky mají běžnou kupní sílu daného roku. |
| Doprava | Výběr ze 40 evidovaných stanovišť CIS uvnitř polygonu obce. Výběr na mapě i podle názvu ukáže souřadnice a kód. Zastávkový list U28 dokládá sedm jízdních dob ze stanoviště Šluknov zastávka. |

V grafu vyberte sloupec, změňte období ve výběru nebo použijte na označeném sloupci šipky. **Jak číst údaje** vysvětluje původ, metodiku, licenci a obnovu. **Tabulka hodnot a pramenů** obsahuje všechny roky včetně mezer a odkazy přímo na distribuce.

## Sestavení a aktualizace 0.8

```sh
python tools/build.py
python -m pip install openpyxl
python tools/update.py ../sluknov-08-obnova --only economy
```

První příkaz funguje offline se standardní knihovnou Pythonu 3.9+. Znovu vytvoří samostatný web z lokálních dat. Další dva příkazy jsou určeny pro síťovou obnovu. K importu ekonomiky je potřeba také `pdftotext` z Poppleru v PATH. Aktualizuje se až nová cílová složka. Při chybě se nevydá neúplná kopie. Verze 0.7 zůstává samostatnou zálohou.

Ekonomický import objeví roční CSV MOS a listopadové XLSX s nájmy na stránkách poskytovatelů. Z dalších distribucí vybere obec 562858 nebo účetní jednotku s IČO 00261688. Napřed prověří účetní identitu města, názvy sloupců, územní klíče, oborové součty, stav rozpočtu, pohlaví v datech MPSV a vazbu stanovišť na obec. Do `data/evidence/economy.json` uloží vybrané hodnoty, zdrojové identifikátory a SHA-256 vstupních distribucí. Statistiky a přepočty pro web vznikají v `tools/economy.py`. Datum kontroly celého vydání není datem jednotlivého měření.

Přímý příkaz `python tools/economy_import.py --cache ../zdroje-08` slouží pro pracovní kopii. Cache urychluje opakování téhož importu. Pro nové síťové vydání použijte čerstvý adresář nebo standardní příkaz `update.py` výše. První síťový běh stahuje objemná celostátní CSV, zejména RES03QOBCE (přibližně 919 MB). Návštěvníků webu se to netýká. Z ručně vázaných pramenů je při vydání nového jízdního řádu třeba nahradit datovaný list U28 a ověřit vybrané časy. Pro další rok finančních křížových kontrol doplňte zveřejněný městský výkaz. Historický výřez oborů a prosincových statistik MOS končí před změnou zdroje či klasifikace. Rozšiřování o jiné definice vyžaduje kontrolu metodiky.

[Audit, datový slovník vydání a otevřené otázky](AUDIT.md) · [Výsledky zkoušek](TESTY.md)

## Paměť města

- **Galerie** má sedm zvětšitelných obrazů. Šest historických reprodukcí doplňuje fotografie kostela sv. Václava z roku 2014. Pod obrazem je autor nebo původ a licence. V části **Původ a ověření** jsou odkazy, vysvětlení datace a přesnosti určení místa.
- **Časová osa** řadí všech 12 záznamů podle doloženého roku. U každé položky rozlišuje podobu pramene a dostupnost reprodukce. Pět materiálů odkazuje k původnímu vydavateli nebo knihovně.
- **Příběhy míst** sledují přesun empírové kašny mezi dvěma náměstími a propojují dva pohledy na kostel s adresou Farní 154 a s názvem Kirchsteig z roku 1945. Mapa nabízí zpětné odkazy z obou náměstí, z Farní i z ulice T. G. Masaryka.
- **Tehdy a dnes** spojuje pohlednici z roku 1916 a snímek z 10. září 2014. Oba zachycují tutéž chráněnou památku. Rozdílná stanoviště fotografie umožňují číst vedle sebe. Při zvětšení lze prozkoumat každou zvlášť.

[Evidence všech položek, obrazových práv a otevřených otázek](AUDIT.md) · [Výsledky zkoušek a příkazy](TESTY.md)

## Jak aktualizovat historickou sbírku

1. V `data/memory.json` upravte katalog pramenů a příslušný záznam. Uveďte obě jazykové verze, podklad pro rok, autora nebo původce, datum kontroly, místo a konkrétní důkaz. Odkaz na RÚIAN přidejte pouze při doložené vazbě k dnešní ulici. Prázdné pole ponechá předmět bez mapového odkazu.
2. Pro materiál dostupný jen u původce nastavte `access: link` a `image: null`. Před zařazením reprodukce ověřte konkrétní katalogovou stránku, její licenční údaje a samotný obraz. Vložte jeho zmenšenou kopii do `data/memory/`, doplňte údaje o originálu, rozměrech a kontrolních součtech a aktualizujte doklad v `data/evidence/memory-rights.json`. Běžný build porovná SHA-256 WebP a zkontroluje vazby vyprávění a materiálů na katalog i registr.
3. Pro kontrolu vydané kolekce proti poskytovateli spusťte `python -m pip install Pillow==13.0.0` a `python tools/verify_memory_images.py`. Skript znovu stáhne sedm originálů a v paměti vyrobí jejich WebP. Kontroluje SHA-1 z katalogu, SHA-256 originálu a shodu reprodukce až na bajt. Alternativou je `--originals ADRESAR` s archivovanými soubory nazvanými podle ID (například `view.jpg`). Referenční libwebp je 1.6.0. Odlišný výstup vyžaduje kontrolu originálu a verze kodéru.
4. Spusťte `python tools/build.py` a testy z protokolu. Změny popisků a pramenů se tím promítnou do obou jazyků. Běžné sestavení a čtení webu funguje i bez Pillow, síťových služeb a přístupových klíčů.

## Datový základ převzatý z vydání 0.6

- **Demografie.** Všech 69 zobrazovaných čísel v původních řadách a ve věkové struktuře se shoduje s primárními daty ČSÚ. Nyní se výstup sestavuje přímo z archivovaných výřezů vydavatele. Každý řádek tabulky pod grafem odkazuje na příslušnou datovou sadu. Čára ročních stavů se v metodickém zlomu 2020/2021 přeruší.
- **RÚIAN.** Názvy a identifikátory všech 83 ulic a osmi částí odpovídají aktuální službě ČÚZK. HTML obsahuje skutečné definiční čáry, osm definičních bodů a polygon obce. Volitelná živá obnova kontroluje identitu, úplnost a typy geometrie. Neúspěšný pokus ponechá poslední úplnou mapu.
- **Historie.** U každé z 39 původních vazeb uvádíme místo ve faksimilii, u souběžných jmen nebo nejistého čtení také poznámku. Opraveny jsou Bautznerstrasse, Schillergasse a Stadtmühlgasse. Současné přiřazení podle jména má nižší důkazní sílu než dobová dvojice.
- **Klima.** Beze změny zdrojového snímku, metodiky i zobrazených čísel. Opakované stažení poskytlo shodné kontrolní součty všech vstupů.
- **Dokumentace.** [Audit dat a otevřené otázky](AUDIT.md) obsahuje porovnání s 0.5 i všech 39 historických položek. [Protokol zkoušek](TESTY.md) uvádí prostředí a kontrolované scénáře.

## Sestavení a aktualizace

V kořeni rozbaleného projektu spusťte `python tools/build.py`. Pro běžný offline build postačí Python 3.9+. Sestaví se oba odvozené JSON soubory a samostatný web. Ruční opravy provádějte ve vstupních podkladech. Příští build přepíše odvozené soubory.

Síťová obnova demografie navíc používá balíček `openpyxl` a příkaz `pdftotext` z Poppleru dostupný v PATH (ověření dvou kontrolních PDF). Obnova mapy a klimatu potřebuje jen standardní knihovnu Pythonu. Pro společnou obnovu demografie, RÚIAN, klimatu a ekonomiky použijte následující příkaz. Historickou sbírku skript přenese do nové kopie.

```sh
python -m pip install openpyxl
python tools/update.py ../sluknov-obnova
```

Příkaz vytvoří novou sestavenou kopii v dosud neexistující cestě. Při chybě vstupu nebo sítě výchozí vydání zachová. Jedna oblast se obnoví např. příkazem `python tools/update.py ../sluknov-mapa --only ruian`. Ostatní možnosti jsou `demography`, `climate` a `economy`. Pro opakovaný běh zvolte novou cílovou složku. Výstupem je `public/index.html` v nové kopii. Před vydáním obnovené kopie spusťte regresní testy a aktualizujte datované redakční dokumenty. Publikování ani plánovač nejsou nastaveny.

**Aktualizační rytmus.** Demografii stačí obnovit po vydání konečné roční bilance a věkové struktury. Stahuje se okresní XLSX a pouze čte potřebná část celostátního toku OBY02F. Sčítací podklady a dva kontrolní výkazy mají stabilní publikovaná vydání. Pokud ČSÚ vydá novou distribuci pod jiným URL či změní sloupce nebo vymezení, zkontrolujte `tools/demography.py` a katalog. Při chybějících věkových údajích pro poslední rok se nové vydání nesestaví. Klimatické roky se přidávají podle ověřeného denního archivu ČHMÚ. Mapu může návštěvník obnovit kdykoli. Pokud služba přidá či odebere ulici, vydání se sjednotí novým sestavením. U historicky přiřazené ulice vyžaduje změna identity redakční kontrolu.

## Vstupy a metodika

| Oblast | Vstup v balíčku | Výběr a zpracování |
|---|---|---|
| Demografie | `data/evidence/csu.json` | Primární řádky s identifikátory, čísla řádků XLSX, přepisy z kontrolních PDF, URL a hashe binárních distribucí. U průběžně filtrovaného CSV OBY02F ukládáme přesnou selekci a původní hodnoty. |
| Registr a mapa | `data/ruian.json` | Společný snímek tří úplných odpovědí pro obec 562858 s datem a přesnými dotazy. GeoJSON v EPSG:4326. Zobrazení používá původní lokální projekci atlasu. |
| Historie | `data/evidence/history.json` | Klíč dnešní ulice, dvě jména z roku 1945, výřez a řádek na straně 4, poznámky CZ/DE. Původní reprodukce je u vydavatele. |
| Klima | `data/climate-source.zip` | Sedm denních CSV, tři tabulky metadat, URL a SHA-256. Dvě samostatné stanice. |
| Paměť města | `data/memory.json`, `data/memory/*.webp`, `data/evidence/memory-rights.json` | Redakční popisy CZ/DE, prameny, účel datace, stupeň ověření, licence a ověřené vazby na dnešní ulice. |
| Ekonomika a život ve městě | `data/evidence/economy.json` | Obecní výřezy, rozpočtové výkazy, jízdní řád, souřadnice stanovišť, přesná URL a SHA-256. |
| Katalog | `data/sources.json` | Identifikátor, vydavatel, přímé URL, metodika CZ/DE, podmínky, způsob obnovy a datum redakční kontroly. Build doplní do webu aktuální datum získání ze snímku příslušného modulu. |

**Sčítání a bilance.** Řada 1869–2011 je publikována v územní struktuře obcí roku 2015. Výsledek 2021 pochází z obecního řádku lexikonu v územní struktuře k 1. 1. 2024. V letech 1961–1980 představují domy pouze trvale obydlené domy. Roční stavy vyjadřují počet obyvatel 31. prosince. Nový bilanční základ roku 2021 a sčítání jsou odlišná pozorování. Průměrný věk a podíly jsou převzaty z primárních ukazatelů a zobrazeny s přesností na desetiny.

**Klima.** Místní řada srážek začíná roku 1897. Šluknovské měření teplot končí v září 1943. Pozdější teploty lze zkoumat samostatně ve Varnsdorfu. Pro daný prvek je třeba 365 nebo 366 denních hodnot s QUALITY 0. SRA/06:00 se sčítají, stopa srážek s číselnou hodnotou nula zůstává pozorováním. T/AVG se průměruje. Z TMI/20:00 vychází minimum a dny s Tmin < 0 °C, z TMA/20:00 maximum a dny s Tmax ≥ 30 °C. Ze shodných extrémů uvádíme první datum. Neúplný rok zůstává v tabulce s počtem platných dní. Trend je desetinásobek lineárního sklonu vůči kalendářnímu roku, s prahem 30 úplných let a nejméně dvěma třetinami pokrytí období. Stanice měnily polohu, atlas neprovádí homogenizaci. V grafu jsou výhradně staniční údaje.

## Prameny a podmínky užití

- ČSÚ poskytuje statistické údaje pod CC BY 4.0. Atlas provedl územní výběr, zaokrouhlení a grafické zpracování. [Podmínky ČSÚ](https://csu.gov.cz/podminky_pro_vyuzivani_a_dalsi_zverejnovani_statistickych_udaju_csu).
- © ČÚZK, RÚIAN. Lokální výběr a zobrazení v SVG pod CC BY 4.0. [Otevřená data ČÚZK](https://cuzk.gov.cz/Uvod/Produkty-a-sluzby/Otevrena-data/Otevrena-data-zakladni-informace.aspx).
- © ČHMÚ. Atlas agreguje denní měření pod CC BY 4.0. [Otevřená data ČHMÚ](https://opendata.chmi.cz/meteorology/climate/) · [Licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Jan Němec, Šluknovské noviny 08/2020, s. 4, reprodukce strojopisu ze složky „Názvy ulic a veřejných prostranství“, fond MěNV Šluknov. Uvádíme faktické dvojice a odkaz. Otevřenou licenci reprodukce jsme nedoložili. [Faksimile u vydavatele](https://www.mestosluknov.cz/gallery/clanky12013/sn0820.pdf#page=4).

Paměť města vznikla ve vydání 0.7 přímo nad 0.6.
