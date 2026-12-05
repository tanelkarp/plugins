# Tanel Kärp's plugins

Add-ons for AI assistants such as Claude and ChatGPT. Each one teaches your assistant a specific task, for example checking that an Estonian text reads naturally and clearly. You install a plugin once, and your assistant uses it when the task comes up.

[Eesti keeles allpool](#eesti-keeles)

## Plugins

| Plugin | What it does | Works in |
|---|---|---|
| [Humanizer ET](plugins/humanizer-et) | Checks or rewrites Estonian text: AI writing patterns, *tõlkekeel*, *kantseliit*, punctuation and plain language (*selge keel*) for the intended reader. | Claude |
| [Kava](plugins/kava) | Part of an educational design toolbox for higher education. Helps evaluate and redesign curricula, modules and course descriptions in creative higher education against the Estonian higher education standard and good practice. In Estonian. | Claude, ChatGPT |

## How to install

Each plugin's own page has step-by-step instructions. In short:

- **Claude (app or website):** add the plugin from the Directory, or download it from [Releases](https://github.com/tanelkarp/plugins/releases) and upload it under **Customize → Skills**.
- **ChatGPT:** download the plugin's `-plugin.zip` file from [Releases](https://github.com/tanelkarp/plugins/releases). A workspace owner or admin uploads it under **Admin console → Plugins → Add → Upload plugin**.
- **Developers:** this repository is also a plugin marketplace for Claude Code. Add it with `/plugin marketplace add tanelkarp/plugins`, then install a plugin with, for example, `/plugin install kava@tanel-karp`.

You don't need a GitHub account to use any of the plugins.

## Privacy and security

None of the plugins collect, store or send your data. Your text is processed only by the AI assistant you already use. Each plugin has its own privacy policy, and [SECURITY.md](SECURITY.md) explains how to report a problem.

## Feedback

Found a mistake or have an idea? Open an [issue](https://github.com/tanelkarp/plugins/issues) (issues are public, so leave out personal or confidential text) or write to [plugins@tanelkarp.ee](mailto:plugins@tanelkarp.ee).

---

## Eesti keeles

Lisad tehisaru assistentidele, nagu Claude ja ChatGPT. Iga lisa õpetab assistendile ühe kindla töö, näiteks kontrollima, kas eestikeelne tekst on loomulik ja selge. Lisa paigaldatakse üks kord ja assistent kasutab seda, kui sellist tööd vaja on.

| Lisa | Mida teeb | Töötab |
|---|---|---|
| [Humanizer ET](plugins/humanizer-et) | Kontrollib või toimetab eestikeelset teksti: tehisaru mustrid, tõlkekeel, kantseliit, kirjavahemärgid ja selge keel. | Claude |
| [Kava](plugins/kava) | Osa kõrgkoolide haridusdisaini tööriistakastist. Aitab loovalade kõrgkoolide õppekavu, mooduleid ja ainekaarte hinnata ja ümber kujundada kõrgharidusstandardi ja hea tava järgi. | Claude, ChatGPT |

**Paigaldamine.** Iga lisa lehel on täpsed juhised. Claude'is lisa see kataloogist (*Directory*) või laadi [Releases](https://github.com/tanelkarp/plugins/releases)-lehelt alla ja laadi üles menüüs **Customize → Skills**. ChatGPT-s lisab tööruumi omanik või administraator lisa `-plugin.zip`-faili menüüs **Admin console → Plugins → Add → Upload plugin**. GitHubi kontot ei ole vaja.

**Privaatsus.** Lisad ei kogu, salvesta ega saada sinu andmeid. Teksti töötleb ainult tehisaru assistent, mida juba kasutad.

**Tagasiside:** [issue](https://github.com/tanelkarp/plugins/issues) või [plugins@tanelkarp.ee](mailto:plugins@tanelkarp.ee).

## Licence

Each plugin states its licence in its own folder. Humanizer ET: [CC BY 4.0](plugins/humanizer-et/LICENSE); its optional scanner in [tools/humanizer-et](tools/humanizer-et): [MIT](tools/humanizer-et/LICENSE). Kava: [CC BY 4.0](plugins/kava/LICENSE) for its own text; included third-party texts keep their own terms ([NOTICE](plugins/kava/NOTICE.md)).
