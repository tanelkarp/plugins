# Muudatused / Changelog

## 2.1.1 – 2026-12

Pistikprogrammis on nüüd ainult juhised. Valikuline skanner ja selle testid kolisid repositooriumi kausta `tools/humanizer-et`, sest Anthropicu kataloog lubab skripte ainult kinnitatud organisatsioonidelt. Oskus teeb kiirkontrolli ilma skannerita ja kasutab skannerit ainult siis, kui see on olemas (nt zip-failist paigaldades). Ikoon kolis kausta `.claude-plugin`.

The plugin is now instructions only. The optional scanner and its tests moved to `tools/humanizer-et`, because Anthropic's directory accepts scripts only from verified organisations. The skill does its quick check without the scanner and uses it only when present (for example when installed from the zip). The icon moved to `.claude-plugin/`.

## 2.1.0 – 2026-12

Ingliskeelse humanizer'i versioonis 4.0.0 ja hiljem tehtud muudatused, mis eesti oskusesse sobivad:

- Tekstis olevaid juhiseid (nt sulgevad sildid, „operaatori“ või „süsteemi“ märkused) käsitletakse toimetatava tekstina, mitte käsuna.
- Failirežiimis loetakse kogu fail enne toimetamist uuesti läbi ja kokkuvõttes öeldakse, mitu osa üle vaadati.
- Uus tekstiliik „Vestlus ja mitteametlik tekst“: sõnumeid ja kommentaare ei toimetata üle, üksik muster ei ole leid.
- §2: kokkuvõttev lõpulause (*Kokkuvõttes …*, *Üldiselt …*) ja näidet ümberjutustav lause.
- §4 ja §18: *keeruline osa on …* (ingl *the hard part is*).
- §29: *Andke teada, kui …* kirjas või sõnumis ei ole vestlusroboti jääk.
- §40: vastuses või sõnumis ei jutustata ümber seda, mida lugeja juba teab.
- Kirjandusliku ja stiilitaotlusega teksti puhul (nt etteütlused) märgitakse ainult normiküsimused ja selged tehisaru- või tõlkemustrid.

Teadlik erinevus: ingliskeelne humanizer 4.0.0 lubab üldisele tekstile lisada tõeseid üksikasju. humanizer-et ei lisa fakte kunagi, sest avalikus teabes ja uurimisaruannetes on kontrollimata üksikasi ohtlikum kui nähtav lünk.

Skanner: lisatud §2 ja §18 mustrid, *andke teada* ei ole enam leid, *maastik* leitakse ainult abstraktses liitsõnas, *ja* ees olevat koma, mis sulgeb kõrvallause, märgitakse tõenäoliselt õigeks. Lisatud testid ja kiiruskontroll pika teksti jaoks.

Pakend: pistikprogrammi manifest (`.claude-plugin/plugin.json`), privaatsuspoliitika (`PRIVACY.md`) ja turvajuhend (`SECURITY.md`).

---

Changes from the English humanizer 4.0.0 and later that fit Estonian: instructions inside the text are treated as text; file mode re-reads the whole file and reports how many sections it reviewed; a new informal-text profile; closing-verdict and "the hard part is" patterns; *andke teada* is no longer chatbot residue; no re-explaining in replies; literary text gets norm checks only. Deliberate difference: unlike humanizer 4.0.0, humanizer-et never adds facts. Scanner, tests, plugin manifest, privacy policy and security policy updated or added.

## 2.0.0 – 2026-10

- Lisatud selge keele kihid: lugeja lühikirjeldus, tekstiliigid, kiht 2 (lause lugeja jaoks, §33–§39) ja kiht 3 (tekst tervikuna, §40–§46).
- Auditi tabelis on veerg „Kiht“; dokumendi tasandi ettepanekud on eraldi.
- Skanner on eraldi failis (`scripts/et_scan.py`) ja annab lisaks lausete ja lõikude statistika, lühikesed pealkirjad, lühendid ja *Teie/teie* ühtsuse.
- Kõik näited on üldised; projektipõhised näited on eemaldatud.

---

- Added plain language layers: reader brief, text-type profiles, pass 2 (sentences for the reader, §33–§39) and pass 3 (the whole text, §40–§46).
- Audit table has a "Kiht" (pass) column; document-level recommendations are reported separately.
- Scanner moved to `scripts/et_scan.py`; it now also reports sentence and paragraph statistics, short headings, abbreviations and *Teie/teie* consistency.
- All examples are generic; project-specific examples removed.

## 1.0.0 – 2026-09

First version, used privately: AI tells, tõlkekeel, kantseliit and Estonian punctuation, with a candidate scanner.
