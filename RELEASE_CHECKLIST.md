# Kontrolní seznam · 1.0-RC · 6. prosince 2026

**GO pro auditovaný balíček.** O publikaci rozhoduje vlastník.

- [x] Výchozí archiv 0.95 zachován, všech 19 souborů dat v kandidátu porovnáno po bajtech.
- [x] 23 vzorkovaných hodnot proti originálům, sedm obrazových reprodukcí a jeden historický uliční pár proti publikovanému dokumentu.
- [x] P1-01 a P1-02 opraveny a opakovaně testovány. Žádné otevřené P0 ani P1.
- [x] Osm testovacích sad, lokální hosted i offline verze, čeština a němčina, šířky 320/390/1280 px.
- [x] Uživatelské úlohy ve třech jádrech, živá mapa, neúplná odpověď, výpadek sítě, fokus, stažení TXT a aktuální CSP.
- [x] Offline build a Pages build, kontrola ZIP a shody po čistém rozbalení.
- [x] Otevřené P2 a P3 a hranice kontroly zaznamenány v RELEASE_AUDIT.md.

## Při rozhodnutí vlastníka o spuštění

- [ ] Vybrat účet, produkční větev, doménu a viditelnost náhledů. Připojení Pages může vyvolat okamžité zveřejnění.
- [ ] V soukromém repozitáři ověřit první zelený CI běh a požadovat úspěšné testy pro začlenění změn.
- [ ] V Pages zvolit Python 3.12, příkaz `python3 tools/build_pages.py`, výstup `dist`. Po autorizovaném nasazení zkontrolovat HTTP 404, CSP, cache médií, TLS, CZ/DE vstup a živou mapu.
- [ ] Na vlastním telefonu zkusit galerii, stažení opravenky a návrat do mapy. Přiřadit odpovědnost za kontakt a sekundární zdroje.
- [ ] Ručně vyvolat jeden aktualizační běh, projít rozdíl a kvótu. Teprve poté případně zapnout ATLAS_REFRESH. Uložit identifikátor schváleného commitu a postup návratu na poslední funkční deploy.
