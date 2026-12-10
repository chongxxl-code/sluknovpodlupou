# Neveřejný provoz atlasu · 1.0-RC

## Přístup ke GitHubu a Cloudflare Pages · ověřeno 10. 12. 2026

1. Pro práci s repozitářem použijte existující připojení GitHub. Čtením identity a oprávnění cílového repozitáře lze ověřit účet a možnost zápisu bez testovacího commitu. Dne 10. 12. připojení vrátilo účet chongxxl-code a oprávnění push. Místní příkaz gh auth status v linuxovém prostředí Work současně hlásil nepřihlášený stav. Každá z těchto cest používá vlastní autorizaci.
2. Pro ruční Direct Upload použijte stejnou pracovní stanici Windows a stejný profil Wrangleru jako při posledním úspěšném vydání. Nejprve ověřte dostupnost připojení ke stanici. Pak v původním profilu spusťte pouze čtecí kontroly wrangler whoami a wrangler pages project list. Ověřte správný účet, projekt sluknovpodlupou a rozpočtovou rezervu. Přístupové údaje ponechte v původním úložišti.
3. Pokud spojení se stanicí selže ještě před spuštěním příkazu, zaznamenejte návratový kód a stav zařízení. Dne 10. 12. spojení používané při minulém vydání vrátilo HTTP 429 při navazování spojení. Nezávislý Remote Desktop Commander hlásil zařízení CHONY-WORK offline. Platnost autorizace Wrangleru proto zůstala neověřená. Nové ověření identity řešte až podle odpovědi samotného poskytovatele v původním profilu. Před případným přechodem na přihlášení v jiném prohlížeči vysvětlete uživateli důvod a vyčkejte na volbu tohoto postupu.
4. Automatické vydání používá vlastní přístup a rozpočtové podmínky zaznamenané v PROJECT_STATE.md. Při diagnostice nezapínejte workflow a nevydávejte zkušební nasazení. Při návratu ke schválenému vydání přečtěte aktuální hlavní větev, zachovejte následné dokumentační commity a porovnejte produkci s kandidátem ještě před zápisem, aby nevzniklo druhé nasazení.


## Otevření na pracovním počítači

Na připojeném počítači Windows spusťte v PowerShellu soubor `& "$env:LOCALAPPDATA\SluknovAtlas\open-preview.ps1"`. Prohlížeč otevře [staging](https://staging.sluknovpodlupou.pages.dev). Uživatelské jméno je **atlas**, heslo je ve schránce. Po přihlášení schránku vymažte. Pokud místní politika blokuje skripty, lze jednotlivé příkazy z ops/open-preview.ps1 spustit přímo v PowerShellu. Přístupový údaj je uložen pod aktuálním uživatelem Windows s ochranou DPAPI. Pro přístup na dalším zařízení použijte soukromé sdílení prostřednictvím správce hesel.

[Repozitář](https://github.com/chongxxl-code/sluknovpodlupou) je veřejný; hostovaný staging vyžaduje přihlášení. Tag audited-1.0-RC označuje přesný zdroj původního auditu. Nasazený commit 2d73e7c7925577ebc060fc75655a0155f1e2eac2 přidává ochranu náhledu. [První neměnný náhled](https://c12a4f1f.sluknovpodlupou.pages.dev) zůstává chráněný. V Pages je rezervovaná produkční větev production. Používáme Direct Upload pouze do staging. Push na GitHub atlas nezveřejňuje.

## Obsah a obnova dat

Atlas checks po push, pull requestu nebo ručním vyvolání kontroluje sestavení, shodu sledovaných dat a celé testovací sady. Prepare data update stahuje data v oddělené kopii, sestaví atlas, spustí regrese a teprve poté uloží jednodenní artefakt. Oba workflow mají oprávnění contents: read. Neúspěšný pokus nemůže změnit poslední Git commit ani Pages deployment. Ani úspěšný kandidát se nepřebírá automaticky. Stáhněte artefakt konkrétního běhu, rozbalte jej v nové větvi, zkontrolujte rozdíly, zdrojový ročník a výsledky CI a přijměte jej přes PR.

Aktuální pravidla obnovy a rezervy obsahuje [RESOURCE_BUDGET.md](RESOURCE_BUDGET.md). Kalendářní obnova je vypnutá. Pro ručně vybranou novou edici jsou potřeba ověřená rezerva účtu a výslovné povolení obnovy.

## Soukromé nasazení

Sestavte vydání příkazem `python tools/build_pages.py`. Pro staging vytvořte šifrovaný balík příkazem `node ops/build-preview.mjs dist NOVA_SLOZKA`. Proměnnou ATLAS_PREVIEW_PASSWORD načtěte ze správce hesel nebo z lokálního DPAPI souboru postupem v ops/open-preview.ps1 (pro sestavení nastavte proměnnou prostředí namísto schránky). Vyžaduje 64 malých hexadecimálních znaků vygenerovaných kryptograficky bezpečným generátorem. Build odmítá existující cílovou složku. Na Pages nahrajte **pouze šifrovanou složku**, s příznaky `--branch staging --project-name sluknovpodlupou --no-bundle --commit-hash SHA`. Nikdy pro staging nenahrávejte samotný dist. Na serveru jsou jednotlivé soubory chráněny AES-256-GCM. Funkce ověří přístupový údaj přes HTTPS a vydá dešifrovaný obsah s private, no-store. Kontrolní otisk v kódu neumožňuje dešifrování bez hesla.

Před přepnutím používané větve ověřte nový build na oddělené privátní preview větvi. Očekávejte 401 pro anonymní požadavek na HTML i WebP. S heslem musí fungovat obě jazykové verze, obrázky, grafy a živá i záložní mapa. Hostitelská zkouška je v ops/host-test.cjs (Node, playwright-core 1.58.2, Edge, ATLAS_PREVIEW_URL, ATLAS_PREVIEW_PASSWORD, volitelně ATLAS_DIST). Při výměně hesla zkontrolujte a odstraňte staré deploymenty používající starý údaj. Každá neměnná URL žije samostatně.

## Návrat

Pro okamžitou kontrolu otevřete neměnný odkaz na poslední funkční deployment. Pro obnovu stabilní adresy staging spusťte na pracovním počítači `& "$env:LOCALAPPDATA\SluknovAtlas\restore-preview.ps1" -Commit 2d73e7c7925577ebc060fc75655a0155f1e2eac2` s přihlášeným Wranglerem. Skript ověří SHA-256 a úplnost souborů zálohy, poté znovu nasadí tentýž šifrovaný obsah pouze do staging. Po obnově zopakujte anonymní a přihlášený test. U dalších schválených vydání uložte celý šifrovaný adresář do %LOCALAPPDATA%/SluknovAtlas/releases/COMMIT/encrypted spolu s novým sha256.json podle existující zálohy. Pokud počítač není dostupný, obnovte projekt z Git tagu a sestavte vlastní nově chráněný náhled. Pro návrat sledovaných dat v gitu použijte samostatný revert commit přes PR.

### Statické jazykové verze

Produkční sestavení `python tools/build_pages.py` vytváří české HTML v kořeni, německé v `/de/`, sitemap.xml a robots.txt. Při sestavení používá stejné datové soubory a vykreslovací funkce jako interaktivní atlas. Vyžaduje Chromium pro Playwright z requirements-test.txt (stávající testovací prostředí), případně jeho cestu v CHROMIUM_PATH. Prohlížeč během této fáze nepřistupuje na síť. Obě stránky sdílejí obrázky a mapový podklad. Test tools/test_release.py kontroluje také text, navigaci mezi jazyky, zdroje a rejstřík při vypnutém JavaScriptu.

## Kandidát hospodaření – předání vydání

Plánovaný publikační postup je připravený v kandidátovi. Před nasazením musí být schválen, sloučen a musí existovat výslovná časově omezená rezervace sdílených prostředků. Viz PROJECT_STATE.md. Nevkládat přihlašovací údaje do repozitáře. Na GitHubu jsou potřebné secret ATLAS_PAGES_TOKEN a proměnné ATLAS_PAGES_ACCOUNT a ATLAS_BUDGET_UNTIL. Ověřit volné prostředky portfolia a bezplatný tarif před vyplněním data.

Workflow před uploadem uloží ověřený commit do atlas-pending. Po uploadu porovná bajty české a německé stránky s kandidátem, pak posune main běžným fast-forward a odstraní pending s kontrolou očekávaného SHA. Probíhá-li obnova, další plánovaný běh vezme stejný commit před importem. Pokud web už odpovídá, není nový upload potřeba. Pokud se mezitím změnil main, postup se zastaví. Při výpadku mezi dvěma službami může krátce ukazovat main na předchozí verzi; kandidát zůstává dosažitelný v GitHubu. Před ručním zásahem porovnat main, atlas-pending a skutečné obě stránky. Nikdy nepřepisovat hlavní větev silou. Při neznámém stavu či vyčerpané rezervě neprovádět další upload. Úplná zkouška autentizované publikace náleží až ke schválenému vydání.

Kontrola dokumentů: python tools/city_documents.py. Jeden GET první stránky úřední desky; výstup obsahuje nové nebo přejmenované odkazy vzhledem k redakčnímu vzorku. Záznam může patřit i jinému subjektu. Odstranění z desky ani změna PDF se stejnou adresou a titulkem nejsou spolehlivě detekovány. Kontrola neaktualizuje vzorek sama.

## Kontrolované vydání 7. 12. 2026

Produkce f82b8785, zdroj d320275. Původní verze je dostupná na https://81f4e800.sluknovpodlupou.pages.dev a její české HTML bylo znovu ověřeno kontrolním součtem. Pro návrat: Workers & Pages → sluknovpodlupou → Deployments → produkční vydání 81f4e800 → Rollback to this deployment. Poté ověřit české i německé HTML na hlavní adrese. Pokud Cloudflare staré vydání odstraní, použít archivované zdroje 6a887f5. Rollback nebyl proveden.

Jednorázový upload proběhl z existujícího oprávněného prostředí; tento přístup nebyl kopírován do CI. V GitHub Settings → Secrets and variables → Actions je nastavena repository variable ATLAS_PAGES_ACCOUNT. Vlastník před aktivací automatického vydávání ověří tarif a dostupnou rezervu na celém účtu v Cloudflare Billing a Workers & Pages. Poté vytvoří účelový API token (Account / Cloudflare Pages / Edit; pouze konkrétní účet) a vloží jej přímo jako repository secret ATLAS_PAGES_TOKEN. Repository variable ATLAS_BUDGET_UNTIL má hodnotu YYYY-MM-DD prvního dne UTC bez rezervace. Bez potvrzeného období nevyplňovat. Oprávnění Pages jsou účtová, proto ověřit, že přístup zahrnující i jiný Pages projekt je pro účet přijatelný. Ponechání publikace vypnuté neomezuje veřejný web.

## Kandidát nezávislého publikačního procesu · 10. 12. 2026

Pro první nastavení, přidělená oprávnění, přesný rozsah automatických dat, ruční souhlas a obnovu nedokončeného vydání použít [VYDANI.md](VYDANI.md) společně s [RESOURCE_BUDGET.md](RESOURCE_BUDGET.md). Do aktivace platí předchozí provozní režim.
