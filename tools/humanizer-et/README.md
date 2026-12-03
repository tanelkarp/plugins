# Optional scanner for Humanizer ET

`et_scan.py` lists candidate problems in a long Estonian text, so that the [Humanizer ET](../../plugins/humanizer-et) skill can check them in context. It's optional: the skill works without it.

It isn't part of the plugin in Anthropic's directory. It's included in the `humanizer-et.zip` file on the [Releases](https://github.com/tanelkarp/plugins/releases) page, and you can also run it yourself.

## What it does

- Reads one .md, .txt or .docx file (.docx through [pandoc](https://pandoc.org/installing.html), if installed, in sandbox mode).
- Prints candidate findings by section of the skill, plus sentence, paragraph, heading and abbreviation statistics.
- Makes no network connections and writes no files. Standard library only; no packages to install.

## Run it

```
python3 -I et_scan.py my-text.md
```

## Test it

```
python3 -I tests/test_et_scan.py
```

## Licence

[MIT](LICENSE).
