#!/usr/bin/env python3
"""Smoke tests for et_scan.py. Run: python3 tools/humanizer-et/tests/test_et_scan.py"""
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCAN = HERE.parent / "et_scan.py"


def run_path(path):
    out = subprocess.run([sys.executable, "-I", str(SCAN), str(path)],
                         capture_output=True, text=True, check=True, timeout=60).stdout
    m = re.search(r"Jaotus: (.*)", out)
    counts = {}
    if m:
        for part in m.group(1).split(", "):
            sec, n = part.split()
            counts[sec] = int(n)
    return out, counts


def run(name):
    return run_path(HERE / name)


def line_hits(out, lineno):
    return [l for l in out.splitlines() if re.match(rf"\s*{lineno}\s+§", l)]


def test_problem_text():
    out, c = run("naide_probleemne.md")
    expected = ["§1", "§4", "§10", "§13", "§19", "§21", "§23", "§24", "§29",
                "§34", "§35", "§37", "§38", "§39"]
    missing = [s for s in expected if s not in c]
    assert not missing, f"Probleemses näites jäid leidmata: {missing}\n{out}"
    assert "§33 laused" in out and "üle 35 sõna 1" in out, out
    assert "§42" in out and "Üldist" in out, out
    assert "KOV" in out and "HTK" in out, out


def test_clean_text():
    out, c = run("naide_puhas.md")
    total = sum(c.values())
    assert total <= 2, f"Puhtas näites liiga palju kandidaate ({total}):\n{out}"
    assert "§42" not in out, out


def test_cases():
    out, _ = run("naide_juhtumid.md")
    assert any("osa = the part" in l for l in line_hits(out, 1)), out          # calque found
    assert not any("§29" in l for l in line_hits(out, 3)), out                  # "Andke teada" is fine
    assert not any("§10" in l for l in line_hits(out, 5)), out                  # literal landscape
    assert any("§10" in l for l in line_hits(out, 7)), out                      # abstract "-maastik"
    assert any("sulgeb ilmselt" in l for l in line_hits(out, 9)), out           # comma closes a clause
    assert any("§23" in l and "sulgeb" not in l for l in line_hits(out, 11)), out  # Oxford comma
    assert any("§2 " in l for l in line_hits(out, 13)), out                     # closing verdict


def test_no_slow_patterns():
    """Long or hostile input must not make any pattern hang."""
    lines = [
        "a" * 50000,
        ("sõna " * 20000).strip(),
        ("kinnitatud ja " * 5000).strip(),
        ("mitte " + "x" * 79 + " ") * 500,
        "„" + "tsitaat " * 10000,
        ("*" + "x" * 50 + "* ") * 1000,
    ]
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "pikk.md"
        p.write_text("\n".join(lines), encoding="utf-8")
        t = time.time()
        run_path(p)
        took = time.time() - t
    assert took < 20, f"Skanner oli liiga aeglane: {took:.1f} s"


def main():
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"ok  {name}")
    print("OK")


if __name__ == "__main__":
    main()
