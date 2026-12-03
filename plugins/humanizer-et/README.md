# humanizer-et

Claude'i oskus (*skill*), mis aitab muuta eestikeelse teksti loomulikuks ja selgeks. See leiab tehisaru, tõlkekeele ja kantseliidi jäljed ning kontrollib, kas lugeja saab tekstist aru ja teab, mida edasi teha.

[English below](#english)

> **Enne:** Vallavalitsuse poolt 2025. aastal kinnitatud ja tänavu jaanuaris muudetud korra alusel makstavat toetust on võimalik taotleda kõigil vähemalt aasta vallas elanud peredel.
>
> **Pärast:** Toetust saavad taotleda pered, kes on vallas elanud vähemalt aasta. Toetust makstakse korra järgi, mille vallavalitsus kinnitas 2025. aastal ja mida muudeti tänavu jaanuaris.

## Mida see teeb?

Oskus vaatab teksti kolmes kihis:

1. **Sõnastus.** Tehisaru mustrid (*mitte ainult …, vaid ka*, lõpulaused, *-des*-sabad), tõlkekeel (*poolt*, *läbi*, *osas*, *jagasid kogemusi*), kantseliit ning eesti kirjavahemärgid ja vormistus.
2. **Lause lugeja jaoks.** Lause pikkus, pikad eestäiendid, kes mida teeb, terminid, eitused ja ebamäärased tähtajad.
3. **Tekst tervikuna.** Kas peamine on eespool, kas pealkirjad ütlevad midagi ja kas lugeja teab, mida edasi teha.

Kahe esimese kihi vead saab oskus ise parandada. Kolmanda kihi muudatused pakub see autorile ettepanekutena. Selge keel sõltub lugejast, seega küsib oskus vajaduse korral, kellele tekst on mõeldud.

Kasuta näiteks nii:

- „Kontrolli seda teksti.“
- „Toimeta see kiri ümber. Lugejad on valla elanikud, kes taotlevad toetust esimest korda.“

## Millele see tugineb?

- Eesti keele reeglid põhinevad Eesti Keele Instituudi ja justdigi.ee avalikel materjalidel kantseliidi, tõlkelaenude ja tehisaru keelevigade kohta.
- Selge keele osa järgib rahvusvahelisi selge keele põhimõtteid (tekst on asjakohane, leitav, arusaadav ja kasutatav) ning eestikeelseid avalikke selge keele materjale.
- Tehisaru mustrite osa on kohandatud ingliskeelsest oskusest [humanizer](https://github.com/blader/humanizer).

Kõik allikad on loetletud [oskuse failis](skills/humanizer-et/SKILL.md#allikad).

Oskuse koostas teenusedisainer Tanel Kärp, kes osales eesti selge keele standardi kohandamisel.

## Kuidas paigaldada?

**Claude'i rakendus (claude.ai, Cowork):** otsi kataloogist (*Directory*) „Humanizer ET“ ja vali **Add**. Kuni oskus pole kataloogis, laadi [Releases](https://github.com/tanelkarp/plugins/releases)-lehelt alla `humanizer-et.zip`, ava **Customize → Skills**, vajuta **+** ja vali **Upload a skill**.

**Claude Code:**

```
/plugin install humanizer-et --marketplace tanelkarp/plugins
```

**Muud agendid:** kopeeri kaust `skills/humanizer-et` agendi oskuste kausta.

## Mida see käivitab?

Oskus koosneb ainult juhistest (`SKILL.md`): see ei käivita koodi ega saada sinu teksti kuhugi. Teksti töötleb tehisaru teenus, mida kasutad.

Pikkade tekstide jaoks on olemas valikuline skanner, mis on GitHubis eraldi kaustas [`tools/humanizer-et`](https://github.com/tanelkarp/plugins/tree/main/tools/humanizer-et) ja Releases-lehe zip-failis. Skanner loeb ainult faili, mille talle annad, ega loo internetiühendust ega kirjuta faile. Täpsemalt: [privaatsuspoliitika](PRIVACY.md) ja [turvalisus](../../SECURITY.md).

## Mida see ei tee?

- See ei asenda toimetajat. Oskus teeb ettepanekuid, otsuse teeb autor.
- See ei ütle kunagi, et tekst on tehisaru kirjutatud. See näitab ainult mustreid.
- See ei muuda uurimisaruannetes osalejate tsitaate.
- See ei lihtsusta sisu: tingimused, erandid ja arvud jäävad alles.

## Tagasiside

Kui oskus jätab mustri leidmata või pakub midagi, mis eesti keelde ei sobi, ava [issue](https://github.com/tanelkarp/plugins/issues). Lisa võimalusel allikas, aga ära lisa isikuandmeid ega konfidentsiaalseid tekste: *issue*'d on avalikud.

## Litsents

[CC BY 4.0](LICENSE); valikuline skanner [MIT](https://github.com/tanelkarp/plugins/blob/main/tools/humanizer-et/LICENSE). Autorsus ja allikad: [NOTICE.md](NOTICE.md).

---

## English

**humanizer-et** is a skill for Claude that makes Estonian text read naturally and clearly. It finds AI writing patterns, *tõlkekeel* (English structures under Estonian words) and *kantseliit* (officialese), fixes Estonian punctuation, and checks against plain language principles whether the intended reader can find, understand and act on the text.

The rules are based on public material from the Institute of the Estonian Language (EKI), articles on justdigi.ee, the international plain language principles, and the English [humanizer](https://github.com/blader/humanizer) skill. Made by Tanel Kärp, a service designer who helped localise the Estonian plain language standard.

**Install:** in the Claude app, find "Humanizer ET" in the Directory, or download `humanizer-et.zip` from [Releases](https://github.com/tanelkarp/plugins/releases) and upload it under **Customize → Skills**. In Claude Code: `/plugin install humanizer-et --marketplace tanelkarp/plugins`.

**What it runs:** nothing. The skill is instructions only (`SKILL.md`) and sends your text nowhere; your AI service processes it. An optional Python scanner for long texts lives separately in [`tools/humanizer-et`](https://github.com/tanelkarp/plugins/tree/main/tools/humanizer-et) and in the Releases zip; it reads only the file you give it, with no network access and no file writes. See the [privacy policy](PRIVACY.md) and [security policy](../../SECURITY.md).

**Licence:** [CC BY 4.0](LICENSE); optional scanner [MIT](https://github.com/tanelkarp/plugins/blob/main/tools/humanizer-et/LICENSE).
