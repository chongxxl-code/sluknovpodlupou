# Šluknov pod lupou – produkce 8. 12. 2026

Veřejný atlas na https://sluknovpodlupou.pages.dev/ a https://sluknovpodlupou.pages.dev/de/ odpovídá schválenému commitu `b9cc64a`. Samostatná adresa vydání je https://9b699581.sluknovpodlupou.pages.dev. Pro návrat k předchozímu vydání je k dispozici https://f4f342eb.sluknovpodlupou.pages.dev (obsah `f0a7fa2`).

Kandidát navazuje přímo na předchozí hlavní větev `b63e707`. Jedinou obsahově viditelnou změnou je typografie části „Kam jdou peníze města?“ v obou jazycích. Názvy oblastí a částky mají 16 px, podíly a částky na obyvatele 14 px. Na desktopu jsou údaje zarovnané do sloupců, na mobilu se zalamují.

Před vydáním prošlo všech osm regresních sad včetně statického HTML, mobilních šířek a české a německé verze. Samostatná živá kontrola mapy načetla 83 z 83 ulic při 390 i 1280 px. Po jediném statickém nasazení vrátily obě produkční stránky, sitemap.xml, robots.txt a originální soubor google3ae851d89d2bfddf.html po případném přesměrování HTTP 200. SHA-256 každé z pěti odpovědí odpovídá vydanému souboru.

Testy a sestavení proběhly lokálně. Cloudflare přijal dva změněné soubory a použil dvanáct již uložených. Toto vydání nečerpalo hostované sestavení, runner ani Functions. Před nasazením bylo ve výpisech obou projektů Pages vidět 15 a 4 nasazení. Dlouhodobá sdílená rezerva pro automatická vydání zůstává nepotvrzená.

Kam jdou peníze města: 16 závěrečných ročníků, dvě samostatná členění podle účelu a druhu. Všech 32 výpisů sesouhlaseno; neúplný výpis odmítnut. Přepočet na obyvatele od 2015. Ruční živá zkouška pravidelného finančního importu v oddělené kopii: čtyři požadavky MF, žádné změny dat. Rozpočet finanční části při třech kontrolách ročně je 12 plánovaných požadavků MF; časový limit celého plánovaného jobu 18 minut. Bez nového workflow. Aktuální kontrola repozitáře potvrdila nastavené ID účtu, chybějící token a rozpočtovou rezervaci. Výsledky regresí: všech osm sad prošlo, navíc živá mapa 83/83 na obou šířkách a statické detaily v obou jazycích na 320 px.

U28 má platnost před jízdními dobami a po 12. 12. se při interaktivním zobrazení označí jako archivní. Pruhy finančního grafu mají přímé popisky a jednotky. Zachován kompaktní rejstřík, současné a archivní názvy, prameny, synchronizace mapy a české a německé odkazy MF. Otevřené redakční rozhodnutí: skutečný veřejný kontakt pro příspěvky a opravy. Verze nebyla přeznačena na stabilní 1.0.

Platí nezávislý statický atlas CZ/DE, redakční kontrola historie a projektů, ZERO COST a sdílená rezerva 50 %. Přímé statické nahrání nepoužilo hostovaný build ani Functions. Před předchozím vydáním byly vidět dva projekty s 12 a 4 evidovanými deploymenty. Tyto počty nepředstavují fakturační telemetrii. Čtení subscriptions vrátilo 403; dlouhodobá rezerva není potvrzena.

V existujícím měsíčním workflow jsou připraveny kontroly RÚIAN, čtvrtletní demografie a tři roční kontroly prosincových městských financí (červen, září, prosinec). První ostrý plánovaný cyklus a upozornění na dvě selhání dosud neověřeny. ATLAS_PAGES_ACCOUNT nastavena a zpětně přečtena. ATLAS_PAGES_TOKEN a ATLAS_BUDGET_UNTIL zůstávají nenastavené; automatické publikování změny je zablokováno. Detekce dokumentů pouze na vyžádání. Jízdní řád U28 v ekonomice platí do 12. 12. 2026.

Archivní revize: s. 4, dolní výřez, číslování od Neubaugasse jako řádku 1. Ř. 14 Schützengraben – Průchod, 15 Silberberggasse – Stříbrohorská, 17 Sonnenweg – Sluneční, 18 Stadtmühlgasse – Pivovarská, 37 Windmühlgasse – Sonnenweg / Sluneční. PDF SHA-256 d30433d08c57fe63dd3d59872c87fc1067bdbef7ef6b184a7c8ef9655c41a083.


## 10. prosince · kandidát nezávislého vydávání

[Vydávání a autorizace](VYDANI.md). Provozní změna připravená na základu 848ff6c, odděleně od obsahu 4db6eb5. Testováno bez zápisu do Pages. Veřejné čtení GitHubu při přípravě ukázalo pouze prostředí staging, nechráněnou main bez aktivních pravidel a úspěšný měsíční běh 48403699575. Ten neprokazuje funkčnost nového vydavatele. Zbývá konfigurace dvou prostředí, ověření sdílené rezervy a první řízené vydání. Tato změna sama žádnou produkční verzi nevydala.
