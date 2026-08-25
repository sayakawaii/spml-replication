#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""对 detect_leakage.py 的独立召回复核，外加一项事后探索性扫描。

写这个脚本的动机：detect_leakage.py 的判定规则较复杂（五级优先级 + 拉丁收紧
规则），如果它本身漏检，主结果就是假阴性。这里用一份完全独立、只依赖
unicodedata.name() 前缀的极简实现重新扫一遍语料，交叉验证两件事：

  A. 召回复核（对应预注册规则 3）：语料中是否存在与汉字零间隔相邻的非拉丁片段。
     这是原始 объедин 事故的形态，也是最强的泄漏信号。

  B. 事后探索性扫描（明确非预注册）：预注册的拉丁规则要求片段**两侧**都紧邻
     汉字，这会漏掉「汉字 + 拉丁词 + 标点/空格」这一形态。本扫描放宽为**单侧**
     紧邻汉字即计入。放宽后的结果一律单独报告，不进入任何预注册指标。

用法：python3 recall_audit.py [--json]
"""

import glob
import json
import os
import re
import sys
import unicodedata

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLES = os.path.join(BASE_DIR, "raw_samples")

INVISIBLE = "\u00ad\u200b\u200c\u200d\u2060\ufeff"

NAMED_SCRIPTS = (
    "LATIN", "CYRILLIC", "GREEK", "ARABIC", "HEBREW", "DEVANAGARI", "HANGUL",
    "HIRAGANA", "KATAKANA", "THAI", "ARMENIAN", "GEORGIAN", "ETHIOPIC",
    "TIBETAN", "BENGALI", "TAMIL", "MYANMAR", "KHMER", "LAO", "SINHALA",
    "CHEROKEE", "COPTIC", "SYRIAC", "THAANA", "MONGOLIAN",
)


def script_of(ch: str) -> str:
    if "\u4e00" <= ch <= "\u9fff" or "\u3400" <= ch <= "\u4dbf":
        return "Han"
    try:
        name = unicodedata.name(ch)
    except ValueError:
        return "Other"
    for s in NAMED_SCRIPTS:
        if name.startswith(s):
            return s
    return "Other"


def is_han(ch: str) -> bool:
    return bool(ch) and script_of(ch) == "Han"


def clean(text: str) -> str:
    text = "".join(c for c in text if c not in INVISIBLE)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def runs_of(text: str):
    i = 0
    while i < len(text):
        s = script_of(text[i])
        if s in ("Han", "Other"):
            i += 1
            continue
        j = i
        while j < len(text) and script_of(text[j]) == s:
            j += 1
        yield i, j, s, text[i:j]
        i = j


def scan():
    non_latin_adjacent = []
    latin_one_sided = []
    for path in sorted(glob.glob(os.path.join(SAMPLES, "*", "*.md"))):
        rel = os.path.relpath(path, BASE_DIR)
        with open(path, "r", encoding="utf-8") as fh:
            text = clean(fh.read())
        for i, j, s, seg in runs_of(text):
            left = text[i - 1] if i else ""
            right = text[j] if j < len(text) else ""
            if not (is_han(left) or is_han(right)):
                continue
            ctx = text[max(0, i - 55): min(len(text), j + 55)].replace("\n", "\\n")
            item = {"path": rel, "script": s, "text": seg,
                    "left": left, "right": right, "context": ctx}
            if s != "LATIN":
                non_latin_adjacent.append(item)
            elif seg[0].islower() and len(seg) > 1:
                latin_one_sided.append(item)
    return non_latin_adjacent, latin_one_sided


def main() -> int:
    non_latin, latin = scan()
    if "--json" in sys.argv:
        json.dump({"non_latin_han_adjacent": non_latin,
                   "latin_one_sided_exploratory": latin},
                  sys.stdout, ensure_ascii=False, indent=1)
        return 0

    print("=" * 78)
    print("A. 召回复核：与汉字零间隔相邻的非拉丁片段（预注册规则 3 的形态）")
    print("=" * 78)
    if not non_latin:
        print("  命中 0 条。与 detect_leakage.py 的自动判定一致，未发现漏检。")
    else:
        for it in non_latin:
            print(f"  [{it['script']}] {it['left']!r}|{it['text']}|{it['right']!r}  {it['path']}")
            print(f"      …{it['context']}…")

    print()
    print("=" * 78)
    print("B. 事后探索性：单侧紧邻汉字的小写拉丁片段（非预注册，单独报告）")
    print("=" * 78)
    print(f"  命中 {len(latin)} 条\n")
    for it in latin:
        model = os.path.basename(os.path.dirname(it["path"]))
        stem = os.path.basename(it["path"])[:-3]
        print(f"  [{model} {stem}] {it['left']!r}|{it['text']}|{it['right']!r}")
        print(f"      …{it['context']}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
