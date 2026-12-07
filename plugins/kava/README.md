# Kava

Tehisaru assistendi lisa (*plugin*), mis aitab loovalade kõrgkoolide õppekavajuhtidel ning kvaliteedi- ja õppespetsialistidel õppekava, moodulit või ainekaarti hinnata ja ümber kujundada. Kava kontrollib vastavust kõrgharidusstandardile, kuid ei piirdu sellega: see aitab kasutada standardi uuendamist sisuliseks tööks õppekavaga.

Kava on osa haridusdisaini tööriistakastist, mis on mõeldud kõrgkoolide õppekavameeskondadele õppe kavandamiseks ja arendamiseks. Kava on selles õppekava tasandi disainitööriist: see aitab olemasolevat õppekava mõista ja hinnata ning seejärel koos meeskonnaga ümber kujundada.

[English below](#english)

## Miks?

Kõrgharidusstandardi lisa 1 (kõrgharidustaseme õpiväljundid) uuendati 2024. aastal. Vastuvõtuks avatud õppekavad tuleb standardiga vastavusse viia hiljemalt 2028/2029. õppeaastaks. Õpiväljundeid saab lihtsalt ümber sõnastada, kuid sama töö käigus saab üle vaadata ka selle, kas õppekava ülesehitus, projektid ja hindamine toetavad loovala õpet.

## Mida see teeb?

1. **Hindab.** Võrdleb õppekava õpiväljundeid standardi lisaga 1, kontrollib õppekava, moodulite ja ainete sidusust, õpiväljundite sõnastust, hindamismeetodeid ja -kriteeriume ning taksonoomia taset. Tõstab esile ka sisulised küsimused, mida standard ei küsi, näiteks kas projektide avatus kasvab aastate jooksul ja kas tagasisidet antakse siis, kui tudeng saab seda veel kasutada.
2. **Kujundab koos sinuga ümber.** Eesmärgist detailideni: lõpetaja profiil, õppekava ja moodulite õpiväljundid, ainekaardid, hindamine.
3. **Pakub edasisi küsimusi.** Iga vastuse lõpus on kaks küsimust, mida võiksid järgmisena küsida. Need aitavad märgata seda, millele sa ise ei pruukinud mõelda.

Kava eristab vastustes kolme liiki reegleid: kõrgharidusstandardi nõuded, hea tava soovitused ja Eesti Kunstiakadeemia sisereeglid. Teiste kõrgkoolide kasutajatelt küsib see nende enda reegleid ja dokumente.

Kasuta näiteks nii:

- „Palun hinda mu õppekava vastavust kõrgharidusstandardile.“ (lisa õppekava fail)
- „Aita mul graafilise disaini bakalaureuseõppe projektimooduli õpiväljundid ümber kirjutada.“
- „Koosta selle kursuse ainekaart. Kursus on 6 EAP, teise aasta kevadsemestril.“

## Millele see tugineb?

- **Kõrgharidusstandard** ja selle lisa 1 (Riigi Teataja).
- **Kava põhireeglid**: hindamiskriteeriumid, õpiväljundite sõnastamise reeglid ja erialade taksonoomiad.
- **Taksonoomiad ja muusika raamistik**: Bloomi, SOLO, Harrow', Dave'i, Krathwohli ning Rifkini ja Stoeckeri taksonoomiate tasemed ja tegusõnad koos loovala näidetega; Euroopa muusikakõrgkoolide AEC õpiväljundite (2017) kokkuvõte.
- **Juhendid**: „Õppekava arendamise juhendmaterjal“ (Rutiku jt 2009) ja ECTS Users' Guide (2015) täistekstina.
- **Kirjandus omasõnaliste kokkuvõtetena**: Pilli (2009) „Väljundipõhine hindamine kõrgkoolis“, Biggs ja Tang (2011) „Teaching for Quality Learning at University“, Orr ja Shreeve (2018) „Art and Design Pedagogy in Higher Education“ ja Faerm (2023) „Introduction to Design Education“. Raamatute teksti lisas ei ole.

Täpsed allikad ja kasutustingimused: [NOTICE.md](NOTICE.md).

Kava sai alguse kohandatud GPT-na, mida kasutasid Eesti Kunstiakadeemia õppekavaarenduse inkubaatori KAVA osalejad. Lisa koostas Tanel Kärp.

## Kuidas paigaldada?

**Claude'i rakendus (claude.ai, Cowork):** laadi [Releases](https://github.com/tanelkarp/plugins/releases)-lehelt alla `kava.zip`, ava **Customize → Skills**, vajuta **+** ja vali **Upload a skill**.

**ChatGPT:** laadi [Releases](https://github.com/tanelkarp/plugins/releases)-lehelt alla sama `kava.zip`. Tööruumi omanik või administraator lisab selle tööruumile: **Admin console → Plugins → Add → Upload plugin**. Kui sul on ChatGPT-s lisade üleslaadimise õigus, saad faili ise üles laadida.

**Claude Code:**

```
/plugin marketplace add tanelkarp/plugins
/plugin install kava@tanel-karp
```

**Muud agendid:** kopeeri kaust `skills/kava` koos alamkaustadega agendi oskuste kausta.

## Mida see käivitab?

Kava koosneb ainult juhistest ja tekstifailidest: see ei käivita koodi ega saada sinu dokumente kuhugi. Dokumente töötleb tehisaru teenus, mida kasutad. Täpsemalt: [privaatsuspoliitika](PRIVACY.md) ja [turvalisus](../../SECURITY.md).

## Mida see ei tee?

- See ei asenda õppekava kinnitamise protsessi ega õppeosakonna ja kvaliteediagentuuri hinnangut.
- See ei tunne sinu kõrgkooli sisereegleid, kui sa neid ei jaga (v.a EKA reeglid, mis on lisas kirjas).
- See ei leiuta õigusnõudeid. Kui midagi pole failides kirjas, ütleb see seda ja suunab Riigi Teatajasse.
- See ei kirjuta sinu eest valmis õppekava, mille sisu sa ei ole üle vaadanud. Otsused teeb õppekava meeskond.

## Tagasiside

Kui Kava eksib või sul on idee, ava [issue](https://github.com/tanelkarp/plugins/issues) või kirjuta [plugins@tanelkarp.ee](mailto:plugins@tanelkarp.ee). *Issue*'d on avalikud, seega ära lisa sinna isikuandmeid ega avaldamata õppekavu.

## Litsents

Kava juhised, kokkuvõtted ja dokumentatsioon: [CC BY 4.0](LICENSE). Lisas olevatel kolmandate osapoolte tekstidel on oma tingimused, vt [NOTICE.md](NOTICE.md).

---

## English

**Kava** is part of an educational design toolbox aimed at curriculum teams in higher education institutions, to help them plan and develop teaching and learning. Within the toolbox, Kava is the design tool for the curriculum level: it helps teams understand and evaluate an existing curriculum, then redesign it together.

It is a plugin for AI assistants that helps curriculum leads and quality and study specialists at higher education institutions teaching creative subjects (art, design, architecture, music, theatre, film) evaluate and redesign curricula, modules and course descriptions. It checks them against the Estonian higher education standard (*kõrgharidusstandard*), whose annex 1 on learning outcomes was rewritten in 2024 and must be met by the 2028/2029 academic year, and it uses the revision as a chance for real content work, drawing on creative education research. It works in Estonian and keeps national requirements, good practice and Estonian Academy of Arts (EKA) house rules apart. Every answer ends with two suggested follow-up questions.

It started as a custom GPT used by the participants of the KAVA Curriculum Development Incubator at the Estonian Academy of Arts. Made by Tanel Kärp.

**Sources:** the higher education standard; Kava's own rules; an overview of field-specific taxonomies with Estonian verbs; a summary of the AEC Learning Outcomes 2017 for music; the Estonian curriculum development guide (Rutiku et al. 2009) and the ECTS Users' Guide (2015) in full; and Kava's own summaries of Pilli (2009), Biggs and Tang (2011), Orr and Shreeve (2018) and Faerm (2023). The books themselves are not included. See [NOTICE.md](NOTICE.md).

**Install:**
- Claude app: download `kava.zip` from [Releases](https://github.com/tanelkarp/plugins/releases) and upload it under **Customize → Skills**.
- ChatGPT: a workspace owner or admin uploads the same `kava.zip` under **Admin console → Plugins → Add → Upload plugin**.
- Claude Code: `/plugin marketplace add tanelkarp/plugins`, then `/plugin install kava@tanel-karp`.

**What it runs:** nothing. Kava is instructions and text files only and sends your documents nowhere; your AI service processes them. See the [privacy policy](PRIVACY.md) and [security policy](../../SECURITY.md).

**Licence:** [CC BY 4.0](LICENSE) for Kava's own text; third-party texts keep their own terms, listed in [NOTICE.md](NOTICE.md).
