# Nezávislý předprodukční audit · Šluknov pod lupou / Schluckenau unter der Lupe

**6. prosince 2026 · Technický verdikt GO pro vydání 1.0-RC.** Dvě závady P1 zjištěné ve verzi 0.95 byly opraveny a jejich negativní testy prošly. Otevřené P0: 0. Otevřené P1: 0. Veřejné nasazení ani propojení s účty neproběhlo.

Výchozím artefaktem byl distribuovaný ZIP 0.95, SHA-256 `cda6ca87882bbcd8e8e33ccae32cdd81fed724dedf1139f1dfb2d031331c20ce`. Jeho 19 datových souborů včetně reprodukcí je v kandidátu po bajtech shodných. Zkoušky proběhly nad zdrojovým projektem, samostatným HTML i lokálně obsluhovaným webovým sestavením. Auditní skripty a podrobné výsledky najdete v adresáři `audit/`.

## Nálezy podle závažnosti

| ID | Dopad a důkaz | Oprava nebo další postup | Stav |
|---|---|---|---|
| P0 | Nebyla zjištěna závada znemožňující publikaci. | — | Žádný nález |
| P1-01 | Po vyjmutí srpna 2025 z kopie dat MPSV sestavení 0.95 přijalo 21 měsíčních bodů. Červenec a září se v grafu ocitly vedle sebe. Zkrácení konce řady mohl import rovněž přijmout. | Kompilace ověří každý měsíc od ledna 2025 a zastoupení obou pohlaví. Import porovnává přítomnost již publikovaných období u každé ekonomické řady. Testy odděleně odebraly vnitřní a poslední měsíc. Obě změny jsou odmítnuty. | Opraveno |
| P1-02 | Ochrana klimatického importu kontrolovala krajní roky. Pokles počtu platných měření uvnitř již vydané řady mohl změnit úplnost a tím i zveřejněnou statistiku. | Před výměnou snímku se pro každou kombinaci stanice, prvku a roku ověří původní počet platných dní. Test odebral jeden platný den v ročním souhrnu. Kandidát byl odmítnut, totožná data prošla. Oprávněnou změnu dostupnosti musí posoudit redakce. | Opraveno |
| P2-01 | Po volbě demografického ukazatele se při překreslení odstranilo aktivní tlačítko a klávesnicový fokus zmizel. | Fokus se vrátí na zvolený ukazatel. Ověřeno klávesou Enter ve třech jádrech. | Opraveno |
| P2-02 | Vstupní nadpis a úvod vyplňoval až JavaScript. Při jeho vypnutí chyběla základní orientace. Cloudflare mohl neznámou cestu obsloužit hlavním HTML. | Statický nadpis, úvod, dvojjazyčné upozornění a vlastní stránka 404. Plné německé rozhraní a interakce vyžadují JavaScript. HTTP 404 na skutečné doméně ověřit při nasazení. | Opraveno v sestavení |
| P2-03 | Webová varianta neposílala politiku omezující spustitelný JavaScript. | Build vydá Content-Security-Policy s otiskem jediného spustitelného skriptu, uzavře formuláře, objekty a vložení do rámce, vzdálené datové spojení dovolí na mapovou službu ČÚZK. Ověřeno lokálně přes HTTP. | Opraveno |
| P2-04 | Dva odkazy selhaly při automatické kontrole. Katalog UJEP vrátil 404, projektová stránka Interreg 429. Google Books vrátil 204 bez těla. | U práce používat Theses.cz, u projektu oficiální protokol. Před další datovou edicí opravit sekundární katalog a znovu ručně prověřit stránku programu i knižní odkaz. | Otevřeno |
| P2-05 | Německé vydání se vykresluje na klientu, jednotlivé kapitoly sdílejí dokument. Samostatnou německou indexaci ani vyhledávací pozice nelze potvrdit. | Po volbě domény ověřit indexaci obou jazyků. Při potřebě oddělené indexace sestavit statické jazykové vstupy. | Otevřeno |
| P2-06 | Hlášení nepřesnosti uživatel uloží jako TXT. Redakce se o něm automaticky nedozví. | Rozhraní toto chování vysvětluje. Před oznámením služby pro příjem podnětů určit kontaktní místo a vlastníka. | Otevřeno |
| P3-01 | Chybí terénní metriky, zkouška asistivní technologií s uživatelem, fyzický iPhone a závěrečná německá korektura rodilým mluvčím. | Při prvním provozním ověření projít stejné úlohy v Safari s VoiceOver a zkontrolovat terminologii s místním čtenářem. | Otevřeno |

## Data a interpretace

Opakovatelný stratifikovaný výběr používá seed 9501. Zvlášť byly vybrány dvě české a dvě saské obce a tři roky pro každou, dále roky pro předem zvolené klimatické prvky, rozpočtový ukazatel, nájemné a uliční identifikátory. Výběr je záměrně rozvržen napříč moduly. Tři hodnoty jednoho řádku nájemného nejsou třemi nezávislými pozorováními. Výsledek **23/23 shod** nevypovídá o statistické chybovosti celého atlasu. Každý řádek protokolu má lokaci v originálu, hodnotu v atlasu, zdrojovou URL a otisk staženého souboru (audit/sample.json).

| Kontrola | Výsledek a hranice výkladu |
|---|---|
| ČSÚ a saské statistické sešity | 12/12. Šluknov má v koncoroční řadě 5 573 obyvatel v roce 1993 a 5 698 v roce 2023. U přeshraničního vývoje jsou podstatné národní revize a správní hranice. |
| Denní měření ČHMÚ | 4/4. Šluknov 1907 a 1962 má 879,6 a 760,7 mm. Ve Varnsdorfu vyšlo 127 mrazových dní v roce 1973 a 105 v roce 1992. Teplotní stanice musí zůstat pojmenovaná, obzvlášť když uživatel hledá teplotu přímo ve Šluknově. |
| Ministerstvo financí | 4/4. Rozpočtový ukazatel u16 za rok 2023 vychází po převodu na 8,82617811 mil. Kč. Modelové nájemné VK2 za rok 2024 je 157 Kč/m² za měsíc, uvedené meze 135 a 167. Jde o výstup modelu MF. Z údajů nelze určit příjem domácností. |
| RÚIAN | 3/3 názvy a kódy ulic se shodují v aktuální vrstvě. Samostatná živá zkouška načetla 83/83 na obou testovaných šířkách. |

V ekonomice jsou odlišeny registrace podniků, statisticky zjištěná aktivita a provozovny. Národní profily ani projektové přísliby nedokládají srovnatelnou zaměstnanost nebo dosažený výsledek projektu. Regrese ověřuje publikované ukazatele, vztahy a omezení. Neproběhlo nové ruční přepsání každého zdrojového sešitu.

## Historie a reprodukce

U všech sedmi reprodukcí se shodoval SHA-1 originálu i název licence ve stávajícím katalogu Commons s evidencí kandidáta. Opětovná kontrola JPEG originálů a lokálních WebP prošla u všech sedmi. Uživatel může z galerie otevřít zdroj a licenční údaje. Kontrola ověřuje návaznost na doložené prohlášení poskytovatele, nenahrazuje nezávislé zjištění všech převodů autorských práv. Položky určené jen k odkazování zůstaly bez reprodukce.

Na reprodukci seznamu orientačních tabulek z roku 1945 v městském zpravodaji (srpen 2020, s. 4, horní výřez, řádek 7) je čitelná dvojice „Bautznerstrasse“ a „Budišínská“. Odpovídá záznamu u dnešní ulice 94439. Dokládá pojmenování, přesný průběh tehdejší ulice z tohoto seznamu určit nelze. Podrobné lokátory a evidenci dalších dobových pramenů obsahuje AUDIT.md. [Zpravodaj, s. 4](https://www.mestosluknov.cz/gallery/clanky12013/sn0820.pdf#page=4)

## Čtenář, přístupnost a výkon

Titulní strana stojí na dobové pohlednici s atribucí, dvouřádkovém titulku a obsahu kapitol. Na úzkém displeji se úvod skládá do jednoho sloupce. Německý nadpis i akce se vešly na 320 px. Zdrojová poznámka pod fotografií je vizuálně drobná. Při čtení celé dlouhé stránky je rejstřík kapitol důležitější než při použití přímých odkazů. Vzorek úloh zahrnoval hledání německého historického názvu s vynechanou diakritikou, přechod na českou ulici v mapě, výběr Oppachu, přepnutí jazyka a export poznámky. Původní německá jména a dnešní české úřední názvy jsou při hledání významově odlišné. Ručně a automaticky prověřené obrazovky neposkytují záruku jazykové správnosti každé věty.

Automatická kontrola axe v otevřeném základním stavu obou jazyků na 390 px nehlásila porušení použitých pravidel WCAG A/AA do 2.1. Klávesnicové testy pokryly přeskočení navigace, mapu, ovládací prvky, dialog, Escape i návrat fokusu. Certifikace WCAG nebyla předmětem auditu. Na localhostu při pěti nových načteních v Chromiu byl medián DOMContentLoaded 97 ms. Hostované HTML má 414 745 bajtů (130 334 po lokální gzip kompresi), offline HTML 4 034 150 bajtů. Na titulní obrazovce se vedle dokumentu načetl jediný obrázek. Výsledek neměří mobilní síť ani Core Web Vitals návštěvníků.

## Provoz a náklady

GitHub Actions má oprávnění contents: read. Obnova zpracovává nový adresář a připravuje sedmidenní artefakt k věcné kontrole. Vynucený výpadek při importu RÚIAN skončil chybou a požadovaný cílový adresář nevznikl. Zveřejněná data zůstala k dispozici. Dvě nové datové pojistky zachytí ztrátu pokrytí, změnu věcně nesprávné hodnoty se stejnou strukturou může dál odhalit až křížová kontrola. Repo, produkční větev, DNS a nastavení účtu vyžadují ověření provozovatelem.

Plán je bez proměnné ATLAS_REFRESH=1 vypnutý. Při zapnutí připravuje měsíčně dva moduly a v červenci celkem pět. Při 12 plánovaných bězích a timeoutu 120 minut připadá na plánovaný job horní mez 1 440 minut běhu ročně. Ruční běhy, CI pro push/PR a úložiště artefaktů se počítají zvlášť. Skutečná cena závisí na tarifu a sdílené kvótě účtu. Statický Pages build nepotřebuje Functions ani placené externí API. Největší průběžná práce je věcná kontrola změněných ročníků a licencí, nikoli obsluha serveru. Před aktivací plánu nastavit limit útraty a zjistit skutečnou délku prvního běhu. [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · [Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/serving-pages/)

Zbývající provozní kroky jsou v RELEASE_CHECKLIST.md. Rozsah testů a evidence oprav jsou v TESTY.md a audit/. Závěr se vztahuje pouze k předaným souborům.
