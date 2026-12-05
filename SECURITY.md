# Turvalisus / Security

## Turvaprobleemist teatamine

Kui leiate pistikprogrammis turvaprobleemi, ärge avage avalikku *issue*'t. Kasutage GitHubi privaatset teatamist: **Security → Report a vulnerability**. Kui see pole võimalik, kirjutage aadressil [plugins@tanelkarp.ee](mailto:plugins@tanelkarp.ee).

Kirjutage, millist pistikprogrammi ja versiooni probleem puudutab, kuidas seda korrata ja mis võib juhtuda. Ärge lisage päris isikuandmeid ega konfidentsiaalseid tekste; kasutage näidisteksti.

Vastan tavaliselt 7 päeva jooksul. Kui probleem leiab kinnitust, parandan selle, avaldan uue versiooni ja kirjutan parandusest failis CHANGELOG.md. Soovi korral nimetan teatajat tänuga.

## Mida pistikprogrammid teevad

| Pistikprogramm | Mida käivitab | Internet | Kirjutab faile |
|---|---|---|---|
| humanizer-et | ainult juhised (`SKILL.md`), koodi ei käivita | ei | ei |
| valikuline skanner (`tools/humanizer-et`) | Pythoni skript, mis loeb ainult talle antud faili; .docx-failide jaoks pandoc piiratud režiimis | ei | ei |
| kava | ainult juhised (`SKILL.md`) ja tekstifailid, koodi ei käivita | ei | ei |

Pistikprogrammides ei ole skripte, konksusid (*hooks*), MCP-servereid ega väliseid sõltuvusi. Kogu kood on loetav lähtekood.

---

## Reporting a vulnerability

Please don't open a public issue. Use GitHub's private reporting (**Security → Report a vulnerability**), or email [plugins@tanelkarp.ee](mailto:plugins@tanelkarp.ee) if that isn't possible. Say which plugin and version is affected, how to reproduce the problem and what could happen. Use sample text, not real personal data or confidential documents.

I usually reply within 7 days. Confirmed problems are fixed in a new version and noted in the plugin's CHANGELOG.md, with credit to the reporter if they wish.

## What the plugins do

humanizer-et is instructions only (`SKILL.md`) and runs no code. kava is instructions and text reference files only and runs no code. The optional scanner in `tools/humanizer-et` is a separate Python script that reads only the file it is given, plus pandoc in sandbox mode for .docx files; it makes no network connections and writes no files. The plugins contain no scripts, hooks, MCP servers or external dependencies, and all code is readable source.
