#!/usr/bin/env python3
"""Verify every arXiv ID cited in PAPER.md against the live arXiv API.

arXiv imposes a one-year submission ban for hallucinated references, so each
cited identifier is checked for existence and title/author agreement before the
manuscript is packaged.
"""
import json
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

ATOM = "{http://www.w3.org/2005/Atom}"
API = "http://export.arxiv.org/api/query?id_list="

# (ref number, arXiv id, expected first author surname, expected title fragment)
REFS = [
    (1,  "2406.20052", "Marchisio", "Language Confusion"),
    (2,  "2410.13237", "Chen",      "Easily Confused"),
    (3,  "2503.13620", "Moumoula",  "Programming Language Confusion"),
    (4,  "2501.09512", "Ugan",      "PIER"),
    (5,  "2507.14894", "Deng",      "Code-Switching"),
    (6,  "2510.13849", "Goncharov", "steering"),
    (7,  "2505.16538", "Nie",       "Language Confusion"),
    (8,  "2509.14814", "Sterz",     "ReCoVeR"),
    (9,  "2510.17555", "Zhang",     "Language Confusion Gate"),
    (10, "2506.12450", "Lopo",      "Language Surgery"),
    (11, "2606.08994", "Ukarapol",  "Token Boosting"),
    (12, "2604.26553", "Choo",      "TLPO"),
    (13, "2507.15849", "Li",        "Language Mixing"),
    (14, "2501.12948", "DeepSeek",  "DeepSeek-R1"),
    (15, "2506.05850", "Park",      "Cross-lingual Collapse"),
    (16, "2004.05160", "Libovick",  "Language Neutrality"),
    (17, "2205.10964", "Chang",     "Geometry of Multilingual"),
    (18, "2404.12444", "Hua",       "mOthello"),
    (19, "2404.06228", "mmerl",     "Cross-Lingual Alignment"),
    (20, "2409.18199", "Liu",       "LangSAMP"),
    (21, "1904.01989", "Mager",     "Intra-Word Code-Switching"),
    (22, "2602.11181", "Gupta",     "Code Mixologist"),
]


def fetch(ids):
    url = API + ",".join(ids) + "&max_results=100"
    with urllib.request.urlopen(url, timeout=60) as fh:
        return ET.fromstring(fh.read())


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


def main():
    found = {}
    # arXiv rate-limits bulk queries; fetch in small batches.
    for i in range(0, len(REFS), 8):
        batch = REFS[i:i + 8]
        root = fetch([r[1] for r in batch])
        for entry in root.iter(ATOM + "entry"):
            eid = norm(entry.findtext(ATOM + "id"))
            m = re.search(r"abs/([0-9]{4}\.[0-9]{4,5})", eid)
            if not m:
                continue
            authors = [norm(a.findtext(ATOM + "name"))
                       for a in entry.iter(ATOM + "author")]
            found[m.group(1)] = {
                "title": norm(entry.findtext(ATOM + "title")),
                "authors": authors,
                "published": norm(entry.findtext(ATOM + "published")),
            }
        time.sleep(3)

    report, bad = [], 0
    for num, aid, author, frag in REFS:
        rec = found.get(aid)
        if rec is None:
            status, detail = "MISSING", "no such arXiv ID"
            bad += 1
        else:
            title_ok = frag.lower() in rec["title"].lower()
            author_ok = any(author.lower() in a.lower() for a in rec["authors"])
            if title_ok and author_ok:
                status, detail = "OK", rec["title"]
            else:
                status = "MISMATCH"
                detail = (f"title_ok={title_ok} author_ok={author_ok} | "
                          f"actual: {rec['title']} | {rec['authors'][:3]}")
                bad += 1
        report.append({"ref": num, "id": aid, "status": status,
                       "detail": detail,
                       "published": (rec or {}).get("published", "")})
        print(f"[{num:2d}] {aid}  {status:8s}  {detail[:110]}")

    with open("refs_verification.json", "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print(f"\n{len(REFS) - bad}/{len(REFS)} verified, {bad} problem(s).")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
