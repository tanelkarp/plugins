# Privaatsuspoliitika

**humanizer-et** · kehtib alates 2026. aasta detsembrist · [English below](#privacy-policy)

## Lühidalt

humanizer-et ei kogu, salvesta ega saada teie andmeid. Oskuse autor ei näe tekste, mida te sellega toimetate.

## Mis on humanizer-et?

humanizer-et on juhiste kogum, mis aitab tehisaru tööriistal (nt Claude'il) eestikeelset teksti kontrollida ja toimetada. Oskus ise ei käivita koodi. Oskus ise ei ole teenus: sellel ei ole serverit, kontot ega andmebaasi.

## Mis juhtub teie tekstiga?

**Tehisaru teenus töötleb teie teksti.** Kui kasutate oskust Claude'is või mõnes muus tehisaru tööriistas, saadate teksti sellele teenusele. Teksti töötleb teenuse pakkuja (nt Anthropic) oma tingimuste ja privaatsuspoliitika järgi. humanizer-et ei saada teksti kuhugi mujale.

**Valikuline skanner loeb ainult faili, mille ise annate.** Skanner ei kuulu pistikprogrammi: see on eraldi Pythoni skript GitHubi kaustas `tools/humanizer-et` ja Releases-lehe zip-failis. Kui seda kasutate, töötab see seal, kus teie tehisaru tööriist koodi käivitab: Claude'i rakenduses teenuse pakkuja turvalises keskkonnas, Claude Code'is teie arvutis. Skanner

- loeb ainult faili, mille nimi talle antakse;
- ei loo internetiühendust;
- ei kirjuta ega salvesta faile;
- kasutab .docx-failide lugemiseks programmi pandoc, mis töötab piiratud režiimis (*sandbox*).

## Kui tekstis on teiste inimeste andmed

Tekstid sisaldavad sageli teiste inimeste andmeid, näiteks uuringus osalejate tsitaate või taotlejate nimesid. Teie vastutate selle eest, et teil on õigus neid andmeid tehisaru teenusele saata. Soovitame:

1. Asendage nimed ja muud tunnused enne toimetamist varjunimedega, eriti terviseandmete puhul.
2. Kontrollige oma organisatsiooni reegleid tehisaru kasutamise kohta.
3. Vaadake oma tehisaru teenuse andmeseadeid, näiteks seda, kas teie vestlusi kasutatakse mudeli treenimiseks ja kui kaua neid säilitatakse.

Oskus on juhendatud mitte kordama auditi tabelis nimesid, kontaktandmeid ega isikukoode ning kasutama isikuandmeid ainult toimetamiseks.

## Paigaldamine ja uuendused

Oskuse failid asuvad GitHubis. Kui paigaldate oskuse GitHubist, töötleb GitHub tehnilisi andmeid (nt IP-aadressi) oma [privaatsustingimuste](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) järgi.

Kui paigaldate oskuse Anthropicu kataloogist (claude.ai), näitab Anthropic autorile koondnumbreid: mitu kontot on oskuse paigaldanud ja seda kasutab, milliseid versioone kasutatakse, kui sageli oskust käivitatakse ja kas laadimisel tekib vigu. Autor ei näe nende numbrite kaudu teie tekste.

## Tagasiside ja vigadest teatamine

Kui avate GitHubis *issue*'i, on see avalik. Ärge lisage sinna isikuandmeid ega konfidentsiaalseid tekste. Turvaprobleemist teatage privaatselt, nagu on kirjas failis [SECURITY.md](../../SECURITY.md).

Kui võtate autoriga ühendust, kasutab autor teie nime, kasutajanime ja sõnumit ainult teie pöördumisele vastamiseks ja oskuse parandamiseks (õiguslik alus: õigustatud huvi projekti hallata). Avalikud *issue*'d jäävad GitHubi nii kauaks, kui projekt seal on; privaatsed teated kustutab autor pärast probleemi lahendamist.

Teil on õigus küsida, milliseid teie andmeid autoril on, ning paluda neid parandada või kustutada. Kui leiate, et teie õigusi on rikutud, võite pöörduda [Andmekaitse Inspektsiooni](https://www.aki.ee).

## Lapsed

humanizer-et on mõeldud täiskasvanutele, kes kirjutavad või toimetavad teksti tööalaselt.

## Muudatused

Selle poliitika muudatused on näha failis [CHANGELOG.md](CHANGELOG.md) ja GitHubi muudatuste ajaloos.

## Kontakt

Tanel Kärp, [plugins@tanelkarp.ee](mailto:plugins@tanelkarp.ee)

---

# Privacy policy

**humanizer-et** · effective December 2026

## In short

humanizer-et doesn't collect, store or send your data. Its author never sees the texts you edit with it.

## What humanizer-et is

humanizer-et is a set of instructions that help an AI tool, such as Claude, check and edit Estonian text. The skill itself runs no code. It is not a service: it has no server, no accounts and no database.

## What happens to your text

- **Your AI service processes it.** When you use the skill in Claude or another AI tool, you send your text to that service. The provider (for example Anthropic) processes it under its own terms and privacy policy. humanizer-et sends it nowhere else.
- **The optional scanner reads only the file you give it.** It isn't part of the plugin: it's a separate Python script in the repository's `tools/humanizer-et` folder and in the Releases zip. If you use it, it runs wherever your AI tool runs code: in the provider's sandbox in the Claude app, or on your computer in Claude Code. It reads only the named file, makes no network connections, writes no files, and reads .docx files through pandoc in sandbox mode.

## Other people's data in your text

Texts often contain other people's data, such as research participants' quotes or applicants' names. You are responsible for having the right to send that data to your AI service. Pseudonymise names and other identifiers before editing, especially health data; check your organisation's rules on AI use; and check your AI service's data settings, such as whether chats are used for training and how long they are kept. The skill is instructed not to repeat names, contact details or personal ID codes in its findings and to use personal data only for the editing task.

## Installation and updates

The files are hosted on GitHub, which processes technical data such as IP addresses under its [privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). If you install the skill from Anthropic's directory on claude.ai, Anthropic shows the author aggregate figures: how many accounts install and use it, which versions they run, how often the skill is used, and load errors. These figures don't give the author your texts.

## Feedback and bug reports

GitHub issues are public, so don't include personal data or confidential text. Report security problems privately, as described in [SECURITY.md](../../SECURITY.md). If you contact the author, your name, username and message are used only to reply and to improve the skill (legal basis: legitimate interest in maintaining the project). Public issues stay on GitHub for as long as the project does; private reports are deleted once the problem is resolved. You can ask what data the author holds about you and ask for it to be corrected or deleted, and you can complain to the Estonian Data Protection Inspectorate ([Andmekaitse Inspektsioon](https://www.aki.ee)).

## Children

humanizer-et is intended for adults who write or edit text professionally.

## Changes

Changes to this policy are recorded in [CHANGELOG.md](CHANGELOG.md) and in the GitHub history.

## Contact

Tanel Kärp, [plugins@tanelkarp.ee](mailto:plugins@tanelkarp.ee)
