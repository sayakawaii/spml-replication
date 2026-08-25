#!/usr/bin/env python3
"""Cross-check every headline figure in the manuscript against pipeline output.

Each claim is verified twice: once against the source of truth (an analysis
summary or an adjudication JSON produced by the released code) and once for
agreement between the English and Chinese versions, which must state the same
numbers.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXP = ROOT.parent / "experiment"


def read(p):
    return Path(p).read_text(encoding="utf-8")


def kappa_from(path, key="kappa"):
    data = json.loads(read(path))
    if isinstance(data, dict):
        for k in (key, "fleiss_kappa", "summary"):
            if k in data:
                v = data[k]
                return v.get(key, v.get("fleiss_kappa")) if isinstance(v, dict) else v
    return None


def main():
    en, zh = read(ROOT / "paper_en.tex"), read(ROOT / "paper_zh.tex")
    r2 = read(EXP / "analysis_summary_r2.md")
    h5 = read(EXP / "analysis_h5_r2.md")
    r1 = read(EXP / "analysis_summary.md")

    # (label, regex that must match the source, literal that must appear in both
    #  language versions)
    checks = [
        ("R2 total samples",      r"1260",                    ["1260"],        r2),
        ("R2 arm A n",            r"1008",                    ["1008"],        r2),
        ("Main kappa",            r"0\.9305",                 ["0.9305"],      r2),
        ("Split rate 4.37%",      r"44/1008\s*=\s*0\.0437",   ["44/1008", "4.37"], r2),
        ("Wilson CI 3.27-5.81",   r"0\.0327\s*~\s*0\.0581",   ["3.27", "5.81"], r2),
        ("C5 rate 19.05%",        r"48/252\s*=\s*0\.1905",    ["48/252", "19.05"], r2),
        ("R1 pooled 1/200",       r"1\s*/\s*200|0\.005",      ["1/200"],       r1),
        # The pipeline prints sample-level rates as decimals, not as n/N.
        ("H5 automatic 0.79%",    r"\*\*0\.0079\*\*.*0\.0043\s*~\s*0\.0145",
         ["10/1260", "0.79", "0.43", "1.45"], h5),
        ("H5 adjudicated 1.03%",  r"\*\*0\.0103\*\*.*0\.0060\s*~\s*0\.0176",
         ["13/1260", "1.03", "0.60", "1.76"], h5),
        ("H5 C4 vs C1 automatic", r"\| C4 \| 252 \| 3 \|",    ["3/252", "1/252"], h5),
        ("grok-4.6 non-Latin 5/180", r"grok-4\.6-xhigh` \| 180 \| 5 \|",
         ["5/180"], h5),
        ("grok-4.5 non-Latin 3/180", r"grok-4\.5-high` \| 180 \| 3 \|",
         ["3/180"], h5),
        ("H3 adjudicated p=0.1863", r"0\.1863",               ["0.1863"],      h5),
        ("H3 automatic p=0.3118", r"0\.3118",                 ["0.3118"],      h5),
    ]

    fails = 0
    for label, src_pat, literals, src in checks:
        src_ok = re.search(src_pat, src) is not None
        en_ok = all(l in en for l in literals)
        zh_ok = all(l in zh for l in literals)
        ok = src_ok and en_ok and zh_ok
        fails += not ok
        flag = "OK  " if ok else "FAIL"
        print(f"[{flag}] {label:26s} source={src_ok!s:5s} en={en_ok!s:5s} zh={zh_ok!s:5s}")

    # Figures asserted in prose that must agree across the two language versions.
    print("\n--- EN/ZH agreement on standalone figures ---")
    for lit in ["0.6130", "99.28", "0.7196", "698", "1460", "0/1260", "22.22",
                "6.94", "1.39", "0/252", "159", "0.71", "125", "1{,}092",
                "740{,}540", "20260820", "0.0834", "0.6235", "0.95"]:
        e, z = lit in en, lit in zh
        if not (e and z):
            print(f"[WARN] {lit!r:14s} en={e} zh={z}")
            fails += 1
    else:
        print("(only mismatches shown)")

    # A leftover conversational artefact is grounds for an arXiv ban.
    print("\n--- LLM meta-commentary scan ---")
    bad = [r"as an AI", r"I cannot", r"here is (a|the)", r"would you like",
           r"let me know", r"\[insert", r"\bTODO\b", r"\bFIXME\b",
           r"fill in with", r"placeholder", r"lorem ipsum"]
    hits = 0
    for pat in bad:
        for txt, name in ((en, "en"), (zh, "zh")):
            for m in re.finditer(pat, txt, re.I):
                print(f"[HIT] {name}: {txt[max(0,m.start()-50):m.start()+60]!r}")
                hits += 1
    print("clean" if not hits else f"{hits} suspicious span(s)")

    print(f"\n{'FAILURES: ' + str(fails) if fails else 'All checks passed.'}")
    return 1 if fails or hits else 0


if __name__ == "__main__":
    sys.exit(main())
