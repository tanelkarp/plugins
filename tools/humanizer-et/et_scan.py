#!/usr/bin/env python3
"""Candidate scanner for humanizer-et.

Finds candidates for Estonian AI tells, tõlkekeel, kantseliit, punctuation
norms and plain language (selge keel) problems. It only finds candidates:
every hit needs a human or model judgement in context.

Usage: python3 -I et_scan.py FILE [FILE ...]
Accepts .md, .txt and .docx (.docx needs pandoc).

Security: reads the given files only. No network access, no file writes,
no shell. .docx files are converted by pandoc in sandbox mode with a timeout.

Companion tool for the humanizer-et skill. Licence: MIT (see LICENSE in this folder).
"""
import os
import re
import shutil
import subprocess  # nosec B404: used only to run pandoc with a fixed argument list, no shell
import sys

I = re.IGNORECASE
UP = "A-ZÕÄÖÜŠŽ"
LO = "a-zõäöüšž"

# (section, strength, label, regex, flags)
P = [
    # A. Lavastamine
    ("§1", "tugev", "mitte X, vaid Y", r"\bmitte\b[^.!?]{0,80}?,\s*vaid\b", I),
    ("§1", "tugev", "mitte ainult/üksnes", r"\bmitte (ainult|üksnes|lihtsalt|pelgalt)\b", I),
    ("§1", "tugev", "ei ole (pelgalt) X, vaid Y",
     r"\b(ei ole|pole|ei olnud)\b[^.!?]{0,80}?,\s*vaid\b", I),
    ("§1", "tugev", "see ei ole X. see on Y",
     r"\b(see|tegemist|probleem|küsimus)\s+ei\s+ole\b[^.]{0,80}\.\s+(See|Tegemist|Probleem|Küsimus)\s+on\b", I),
    ("§2", "nõrk", "kokkuvõttev lõpulause?",
     r"(^|[.!?]\s+)(Kokkuvõttes|Üldiselt|Kokku võttes)\b", 0),
    ("§3", "tugev", "sügavamõtteline ütlus",
     r"\b(tegelik küsimus|sisuliselt|põhimõtteliselt|lõppkokkuvõttes|kõige olulisem on|asja tuum)\b", I),
    ("§4", "tugev", "hoovõtt",
     r"\b(vaatame lähemalt|sukeldume|alljärgnevalt|järgnevalt (anname|käsitleme|vaatame)|siin on, mida|ausalt öeldes|asi on selles, et)\b", I),
    ("§5", "tugev", "vaidlemine eikellegagi",
     r"\b(see ei tähenda, et|selguse huvides|ei saa öelda, et|ei tasu arvata|võiks arvata, et)\b", I),
    # B. Rütm
    ("§8", "vorm", "pikk kriips (—)", r"—", 0),
    ("§8", "vorm", "sidekriips kriipsu asemel", r"(?<=\S)\s(-|--)\s(?=\S)", 0),
    ("§8", "nõrk", "mõttekriips (vaata tihedust)", r"\s–\s", 0),
    ("§9", "nõrk", "kuhjatud kõhklus",
     r"\b(võib potentsiaalselt|teatud määral|mõningal juhul võib|ilmselt võib)\b", I),
    # C. Paisutus
    ("§10", "nõrk", "AI-sõnavara",
     r"\b(oluline|olulise|olulist|võtmetähtsus\w*|võtme\w*roll\w*|keskse(l)? kohal|seeläbi|ühtlasi|sujuv\w*|läbimõeldud|mitmekülgse?|rikkalik\w*|tähelepanuväärse?|märkimisväärse?|rõhuta\w*|peegelda\w*|esile tõst\w*|tõsta\w* esile|tõi\w* esile|edenda\w*|soodusta\w*|nurgakivi\w*|tõeli(ne|selt|st)|süvitsi|sukeldu\w*|\w*maastik(u|ul|ule|ult|us|ust|ku|ud|ke|el|ele)?|unikaals?\w*|ainulaadse?)\b", I),
    ("§11", "tugev", "tähtsuse paisutus",
     r"\b(mängi\w*\s+(\w+\s+)?(rolli|osa)|sillut\w* teed|pöördepunkt\w*|kustumatu\w*|laiem\w* trend\w*|samm õiges suunas|tulevik paistab)\b", I),
    ("§12", "nõrk", "hägune seos", r"\b(on seotud|seostu\w*|seoses)\b", I),
    ("§13", "tugev", "-des-sabalause",
     r",\s*(rõhutades|peegeldades|tagades|aidates kaasa|soodustades|tugevdades|edendades|näidates|kujundades)\b", I),
    ("§13", "tugev", "mis-sabalause", r",\s*mis (rõhutab|peegeldab|tõstab esile|aitab kaasa)\b", I),
    ("§14", "tugev", "reklaamikeel",
     r"\b(südames|hingematv\w*|looduse keskel|rikkaliku pärandi\w*|pakub mitmekülgseid|maailmatasemel)\b", I),
    ("§15", "tugev", "laenatud autoriteet",
     r"\b(uuringud näitavad|eksperdid (on seisukohal|leiavad|rõhutavad)|üldteada|on leitud, et)\b", I),
    ("§16", "tugev", "olema-verbi vältimine",
     r"\b(kujuta\w* endast|näol on tegemist|on tegemist|toimib kui)\b", I),
    # D. Tõlkekeel
    ("§17", "tugev", "toorlaen (-eerima jm)",
     r"\b(adresseeri|implementeeri|kommunikeeri|fokus+eeri|prioriti?seeri|aktiviseeri|initsieeri|briifi|optimaliseeri|maksimaliseeri|minimaliseeri|analüseeri|piloteeri)\w*", I),
    ("§17", "tugev", "toorlaen",
     r"\b(proaktiiv|innovatiiv|efektiiv|initsiatiiv|perspektiiv|agiil|holisti|krutsiaal|fleksibiil|kredibiil|sünergi|dramaatili|relevant|potentsiaal|fookus|insight|stakeholder|debrief|buddy|workshop|feedback|mindset|deadline|follow-up|talendipool|coaching)\w*", I),
    ("§18", "tugev", "tähenduslaen",
     r"\b(väljakutse\w*|navigeeri\w*|võimesta\w*|valupunkt\w*|tugisüsteem\w*|te(eb|ha) mõtet|pikas perspektiivis|ole(ma)? kindel, et|päeva lõpuks|ühine nägemus\w*)\b", I),
    ("§18", "tugev", "osa = the part",
     r"\b(keeruli(ne|sem)|raske(m)?|parim|halvim|uus|huvitavam|tähtsa(im|m)|olulise(im|m)) osa on\b|\bosa, mis (loeb|loevad|on oluline)\b", I),
    ("§18", "nõrk", "jagama/kogema/testima",
     r"\b(jaga(sid|vad|ma|ti|takse|nud)|koge(sid|vad|s)|testi(ma|takse|ti|tud|da))\b", I),
    ("§19", "tugev", "poolt-passiiv",
     r"(?<!teiselt )(?<!ühelt )(?<!kahelt )(?<!mõlemalt )(?<!igalt )\bpoolt\b", I),
    ("§19", "nõrk", "läbi (kaudu/abil/jooksul?)",
     r"\bläbi\s+(?!(tege|tein|teh|proov|vaa|mõel|mõtl|rääk|arut|loe|luge|kukk|vii|käi|enne))\w+", I),
    ("§19", "tugev", "osas", r"\b(?!suures\b|väikeses\b|mingis\b|teatud\b)\w+\s+osas\b", I),
    ("§19", "tugev", "antud (= see)", r"\bantud\s+(?!on\b|ka\b)\w+", I),
    ("§19", "tugev", "vastavalt", r"\bvastavalt\b", I),
    ("§19", "tugev", "omama", r"\boma(b|vad|ma|nud|takse|tud)\b", I),
    ("§19", "tugev", "leidma aset", r"\b(lei\w*\s+aset|aset\s+lei\w*)\b", I),
    ("§19", "tugev", "olema võimeline", r"\bvõimeli(ne|sed|seks)\b", I),
    ("§19", "nõrk", "erinevad (= eri)", r"\berineva?(d|te|tel?|id)?\b", I),
    ("§19", "nõrk", "mitmed/enamikel", r"\b(mitmed|mitmete|mitmeid|mitmetel?|enamikel|enamikes)\b", I),
    ("§19", "nõrk", "seal on / on olemas", r"\b(seal on|on olemas|oli olemas)\b", I),
    ("§19", "nõrk", "rektsioon", r"\b(põhine\w*|kohane\w*|sarnane\w*)\s+\w+(le|tele)\b", I),
    ("§19", "nõrk", "muutuma + omadussõna", r"\bmuutu\w*\s+\w+(maks|seks|ks)\b", I),
    ("§19", "nõrk", "peale (= pärast?)", r"\bpeale\s+\w+(st|mist|ust|ut)\b", I),
    ("§20", "nõrk", "-mise ahel", r"\b\w+mise\s+\w+mi(ne|se|st)\b", I),
    ("§20", "tugev", "teostama / läbi viima",
     r"\b(teosta(?!tav)\w*|läbi\s+vii\w*|vii\w*\s+läbi|läbiviimi\w*)\b", I),
    # E. Kantseliit
    ("§21", "tugev", "kantseliit",
     r"\b(koheselt|käesolev\w*|alljärgnev\w*|eesmärgil|raames|tulenevalt|kohustuslik nõue|(suve|kevad|sügis|talve)periood\w*)\b", I),
    # F. Kirjavahemärgid ja vormistus
    ("§22", "vorm", "vale jutumärk", r"[”«»]|(^|[\s(])“|\"", 0),
    ("§23", "vorm", "koma enne ja/ning/või/ega (kontrolli)", r",\s+(ja|ning|või|ega)\s", 0),
    ("§23", "vorm", "koma lausealgulise määrsõna järel",
     r"(^|[.!?]\s+)(Lisaks|Samas|Seega|Samuti|Siiski|Ometi|Seejuures|Lõpuks|Eelkõige|Tegelikult|Ühtlasi|Näiteks|Sellegipoolest|Seetõttu|Lisaks sellele),", 0),
    ("§24", "vorm", "suurtäht kuu/päeva/keele nimes",
     r"(?<![.!?]\s)(?<!^)(?<!\*\*)(?<!^#\s)(?<!^- )(?<!^\* )\b(Jaanuar|Veebruar|Märts|Aprill|Juuni|Juuli|Septemb|Oktoob|Novemb|Detsemb|Esmaspäev|Teisipäev|Kolmapäev|Neljapäev|Laupäev|Pühapäev|Eesti keel|Inglise keel)\w*", 0),
    ("§24", "vorm", "Title Case pealkiri",
     rf"^#+\s+\S+(\s+(ja\s+)?[{UP}][{LO}]+){{2,}}\s*$", 0),
    ("§25", "vorm", "kümnendpunkt/tuhandekoma",
     r"(?<![\w.])\d+\.\d+(?=\s*(%|protsent|korda|eur|€|km|tundi|päeva|minutit))|\b\d{1,3},\d{3}\b", I),
    ("§25", "vorm", "ingliskeelne lühend", r"\b(e\.g\.|i\.e\.|etc\.|et al\.|vs\.|pp?\.\s?\d)", I),
    ("§26", "vorm", "lahku kirjutatud liitsõna?",
     r"\b(eesti|inglise|vene|pere|inimese?|kliendi|kasutaja|andme|tõendus|riski)\s+(keelne|keelse\w*|keskne|keskse\w*|järgne|järgse\w*|põhine|põhise\w*|sõbralik\w*)\b", I),
    # G. Vormistus
    ("§27", "nõrk", "paks silt kooloniga", r"^\s*[-*]\s+\*\*[^*]+:\*\*", 0),
    ("§28", "vorm", "emoji/nool", r"[→⇒➜✅❌🚀💡📌✨🎯]", 0),
    # H. Jäägid
    ("§29", "tugev", "vestlusroboti jääk",
     r"\b(loodan, et (see|sellest)|kas soovi(d|te)|kas taha(d|te),? et ma|suurepärane küsimus|hea meelega|muidugi!|kindlasti!)", I),
    ("§30", "tugev", "teadmiste piir",
     r"\b(minu teadmiste|olemasolevate andmete põhjal|avalikult kättesaadava\w*|teadaolevalt)\b", I),
    # I. Arusaadav lause (kiht 2)
    ("§34", "lugeja", "pikk eestäiend? (kaks kesksõna)",
     r"\b\w+(tud|dud|nud|tav|dav)\s+(ja|ning)\s+(\w+\s+){0,5}?\w+(tud|dud|nud|tav|dav)\s+\w+", I),
    ("§34", "lugeja", "pikk eestäiend? (… alusel/kohaselt)",
     r"\b\w+(tud|dud|nud|tav|dav)\s+(\w+\s+){0,3}?\w+\s+(alusel|kohaselt|järgi)\b", I),
    ("§35", "lugeja", "kes teeb? (tuleb/on vaja + da)",
     r"\b(tuleb|tuleks|on vaja|on kohustatud|on soovitatav|on soovituslik)\s+(\w+\s+){0,2}?\w+(da|ta|a)\b", I),
    ("§35", "lugeja", "kes teeb? (umbisikuline teavitus/otsus)",
     r"\b(teavitatakse|teatatakse|esitatakse|tehakse otsus|otsustatakse|kohustatakse|vaadatakse läbi)\b", I),
    ("§37", "lugeja", "topelteitus",
     r"\b(ei ole|pole|ei oleks|ei saa)\s+(välistatud|võimatu|ebaoluline|vähetähtis|tavatu|harvaesinev|mõeldamatu|ebatõenäoline|ebaharilik)\b|\bmitte\s+eba\w+|\bei\s+saa\s+mitte\b", I),
    ("§38", "lugeja", "ebamäärane aeg või hulk",
     r"\b(lähiajal|esimesel võimalusel|mõistliku aja jooksul|võimalikult kiiresti|õigeaegselt|vajaduse korral|asjakohase(d|id)? dokumen\w*|vajalikud dokumendid|teatud aja jooksul)\b", I),
    ("§39", "lugeja", "ametlik vormel",
     r"\b(teavitame (teid|Teid)|juhime (teie|Teie) tähelepanu|palume arvestada|käesolevaga|anname teada, et|informeerime)\b", I),
]
CP = [(s, st, l, re.compile(r, f | re.MULTILINE)) for s, st, l, r, f in P]

ABBR_COMMON = {"ID", "EL", "ELi", "EU", "USA", "SMS", "PDF", "OK", "TV", "IT", "AI", "COVID"}
ABBR_RX = re.compile(rf"\b[{UP}]{{2,}}(?:-[{LO}]+)?\b(?!\.\w)")  # not file names such as README.md
SENT_SPLIT = re.compile(rf"(?<=[.!?…])\s+(?=[„\"“({UP}])")
WORD_RX = re.compile(r"[\wõäöüšž]+(?:-[\wõäöüšž]+)*", I)


PANDOC_TIMEOUT = 120  # seconds; a damaged or hostile .docx must not hang the scan


def load(path):
    """Read a text file, or convert a .docx with pandoc.

    The scanner only reads: it never writes files and makes no network calls.
    """
    path = os.path.abspath(path)  # an absolute path can't be mistaken for a pandoc option
    if path.lower().endswith(".docx"):
        pandoc = shutil.which("pandoc")
        if not pandoc:
            sys.exit("pandoc puudub: .docx-faili lugemiseks paigalda pandoc või salvesta tekst .md/.txt-failina.")
        base = [pandoc, path, "-t", "gfm", "--wrap=none"]
        try:
            # --sandbox (pandoc 2.15+) stops pandoc from reading other files or the network.
            out = subprocess.run(base + ["--sandbox"], capture_output=True, text=True, timeout=PANDOC_TIMEOUT)
            if out.returncode != 0 and "sandbox" in out.stderr.lower():
                print("Hoiatus: vana pandoc ilma --sandbox võimaluseta.", file=sys.stderr)
                out = subprocess.run(base, capture_output=True, text=True, timeout=PANDOC_TIMEOUT)
        except subprocess.TimeoutExpired:
            sys.exit(f"pandoc ei lõpetanud {PANDOC_TIMEOUT} sekundiga: kontrolli faili.")
        if out.returncode != 0:
            sys.exit(f"pandoc ei saanud faili lugeda: {out.stderr.strip()[:300]}")
        return out.stdout
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def is_table(line):
    s = line.strip()
    return s.startswith("|") and s.endswith("|")


def is_heading(line):
    return bool(re.match(r"^#{1,6}\s", line))


def is_quote(line):
    return line.lstrip().startswith(">")


def strip_md(line):
    line = re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", line)  # list markers
    line = re.sub(r"[*_`]+", "", line)  # emphasis, code
    line = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)  # links
    return line.strip()


def words(text):
    return WORD_RX.findall(text)


def quoted_spans(line):
    return [(m.start(), m.end()) for m in re.finditer(r"„[^“\"]*[“\"]", line)]


CLAUSE_START = re.compile(r",\s+(kes|mis|mida|mille|millest|millel|kus|kust|kuhu|kui|et|sest|kuna|kuigi|nagu|kuidas|millal|kelle|keda|kellel)\b", re.I)


def closes_clause(line, pos):
    """True if the comma at pos most likely closes a subordinate clause."""
    start = max(line.rfind(". ", 0, pos), line.rfind("? ", 0, pos), line.rfind("! ", 0, pos), 0)
    opens = list(CLAUSE_START.finditer(line, start, pos))
    if not opens:
        return False
    return "," not in line[opens[-1].end():pos]


def mention_spans(line):
    """Italic or code spans: usually a word being discussed, not used."""
    spans = [(m.start(), m.end()) for m in re.finditer(r"(?<![*\w])\*(?!\*)[^*]+?\*(?!\*)", line)]
    spans += [(m.start(), m.end()) for m in re.finditer(r"`[^`]+`", line)]
    return spans


def scan(path):
    text = load(path)
    lines = text.splitlines()
    in_code = False
    hits, counts = 0, {}
    print(f"== {path}")

    # Pattern hits, line by line
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        bq = is_quote(line)
        qs = quoted_spans(line)
        ms = mention_spans(line)
        for sec, st, label, rx in CP:
            for m in rx.finditer(line):
                inside = bq or any(a <= m.start() < b for a, b in qs)
                mention = any(a <= m.start() < b for a, b in ms)
                tag = " [TSITAAT, ära muuda]" if inside else (" [MAINIMINE?]" if mention else "")
                if sec == "§23" and "ja/ning" in label and closes_clause(line, m.start()):
                    tag += " [sulgeb ilmselt kõrvallause: tõenäoliselt õige]"
                ctx = line[max(0, m.start() - 40): m.end() + 40]
                print(f"{n:>5} {sec:<4} {st:<6} {label}: «{m.group(0)}» … {ctx}{tag}")
                hits += 1
                counts[sec] = counts.get(sec, 0) + 1

    # Paragraphs and sentences (prose only: no headings, tables, code, quotes)
    paras, cur, cur_start, in_code = [], [], 0, False
    headings = []
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or is_table(line) or is_quote(line):
            if cur:
                paras.append((cur_start, " ".join(cur)))
                cur = []
            continue
        if is_heading(line):
            if cur:
                paras.append((cur_start, " ".join(cur)))
                cur = []
            headings.append((n, re.sub(r"^#+\s*", "", line).strip()))
            continue
        if not line.strip():
            if cur:
                paras.append((cur_start, " ".join(cur)))
                cur = []
            continue
        if re.match(r"^\s*([-*+]|\d+[.)])\s+", line):
            # each list item is its own unit
            if cur:
                paras.append((cur_start, " ".join(cur)))
                cur = []
            paras.append((n, strip_md(line)))
            continue
        if not cur:
            cur_start = n
        cur.append(strip_md(line))
    if cur:
        paras.append((cur_start, " ".join(cur)))

    sentences = []
    for start, p in paras:
        for s in SENT_SPLIT.split(p):
            w = len(words(s))
            if w:
                sentences.append((start, w, s))

    total_words = len(words(text))
    dashes = len(re.findall(r"\s–\s|—", text))
    print(f"\n{path}: {hits} kandidaati, {total_words} sõna, "
          f"mõttekriipse {dashes} ({dashes / max(total_words, 1) * 1000:.1f} / 1000 sõna)")
    if counts:
        print("Jaotus:", ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda x: int(x[0][1:]))))

    # §33 sentence statistics
    if sentences:
        lens = [w for _, w, _ in sentences]
        over25 = sum(1 for x in lens if x > 25)
        over35 = sum(1 for x in lens if x > 35)
        print(f"\n§33 laused: {len(lens)}, keskmiselt {sum(lens) / len(lens):.1f} sõna; "
              f"üle 25 sõna {over25} ({over25 / len(lens) * 100:.0f}%), üle 35 sõna {over35}")
        longest = sorted(sentences, key=lambda x: -x[1])[:5]
        for start, w, s in longest:
            if w > 25:
                short = s if len(s) <= 140 else s[:137] + "…"
                print(f"  lõik real {start}: {w} sõna: {short}")

    # §43 long paragraphs
    long_paras = [(start, len(words(p))) for start, p in paras if len(words(p)) > 120]
    if long_paras:
        print("\n§43 pikad lõigud (üle 120 sõna): " +
              ", ".join(f"rida {s} ({w} sõna)" for s, w in long_paras))

    # §42 short headings
    short_h = [(n, h) for n, h in headings if 0 < len(words(h)) <= 2]
    if short_h:
        print("\n§42 ühe-kahesõnalised pealkirjad (kas ütlevad midagi?): " +
              "; ".join(f"rida {n}: {h}" for n, h in short_h))

    # §36 abbreviations
    first = {}
    for n, line in enumerate(lines, 1):
        line = re.sub(r"\]\([^)]*\)|`[^`]*`|https?://\S+", " ", line)  # link targets, code, URLs
        for m in ABBR_RX.finditer(line):
            base = m.group(0).split("-")[0]
            if base in ABBR_COMMON or re.fullmatch(r"[IVXLCDM]+", base):
                continue
            if base not in first:
                explained = bool(re.search(rf"\(\s*{re.escape(base)}\s*\)", line)) or \
                    bool(re.search(rf"{re.escape(base)}\s*\(", line))
                first[base] = [n, 0, explained]
            first[base][1] += 1
    if first:
        print("\n§36 lühendid (esimene rida, kordi, kas lahti seletatud esimesel korral):")
        for a, (n, c, ex) in sorted(first.items(), key=lambda x: x[1][0]):
            print(f"  {a}: rida {n}, {c}×, {'jah' if ex else 'kontrolli'}")

    # §39 Teie/teie consistency
    cap = len(re.findall(r"(?<![.!?]\s)(?<!^)\bTei(e|d|le|l|lt|ega|ks|eni)\b", text, re.MULTILINE))
    low = len(re.findall(r"\btei(e|d|le|l|lt|ega|ks|eni)\b", text))
    if cap and low:
        print(f"\n§39 pöördumine: suure tähega Teie-vorme {cap}, väikesega {low} – kontrolli ühtsust")
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Kasutus: python3 et_scan.py FAIL [FAIL ...]")
    for path in sys.argv[1:]:
        scan(path)
