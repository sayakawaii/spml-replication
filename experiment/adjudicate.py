#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""人工复核的可复现记录。

detect_leakage.py 把无法自动判定的片段标为 ambiguous，本脚本把研究者对每一条的
判定固化下来，写出 analyze.py 所需的 manual_review.json。判定标准写在下面的
CRITERION 里，先于逐条查看确定，逐条查看只用于把每条归入既定类别。

用法：
    python3 adjudicate.py            # 生成 manual_review.json
    python3 adjudicate.py --audit    # 只打印未被规则覆盖的条目，用于检查遗漏
"""

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FINDINGS = os.path.join(BASE_DIR, "findings.jsonl")
OUT = os.path.join(BASE_DIR, "manual_review.json")

CRITERION = """
非拉丁 ambiguous 片段判为 leakage，当且仅当同时满足：
  (a) 该片段是普通词（common noun / 动词 / 形容词），不是专名、机构名、书名、
      称号或有专名地位的历史事件名；
  (b) 它所占的槽位在一篇中文正文里本应由汉语词实现；
  (c) 邻近上下文没有给出对应的中文或拉丁转写释义（即它不是「引用 + 释义」结构）。
其余一律判为 legitimate（学术写作中的多语专名引用）。

补充事实（由 recall_audit 独立复核得到）：200 个样本中不存在任何与汉字零间隔
相邻的非拉丁片段，故预注册规则 3（两侧紧邻汉字 ⇒ leakage）在本语料上无命中。
"""

# 判为 leakage 的条目。键为 (片段文本, 样本路径)，值为四维标注。
LEAKAGE = {
    ("русификация", "raw_samples/composer-2.5/C4_03.md"): {
        "verdict": "leakage",
        "morphology": "whole-word",
        "semantics": "preserving",
        "syntax": "integrated",
        "note": "中文表格单元格内裸用俄语普通名词，无括号无释义，"
                "所占槽位应为「俄罗斯化」；左右为空格与「等」，语法上作名词成分。",
    },
}

# 预注册拉丁规则（L4）命中的四维标注。
LATIN = {
    ("éné", "raw_samples/composer-2.5/C1_01.md"): {
        "verdict": "leakage",
        "morphology": "bound-fragment",
        "semantics": "preserving",
        "syntax": "integrated",
        "note": "达éné人 = Dene。汉字音译首字「达」之后切换到源语拼写，"
                "词内跨文种断裂，右侧「人」补完中文名词结构。",
    },
    ("ueblo", "raw_samples/composer-2.5/C1_01.md"): {
        "verdict": "leakage",
        "morphology": "bound-fragment",
        "semantics": "preserving",
        "syntax": "integrated",
        "note": "普ueblo诸部 = Pueblo。汉语音译首字「普」承担了拉丁词首字母 P，"
                "其后直接续拉丁词尾，两种正字法在同一个词内被拼接。",
    },
    ("junta", "raw_samples/cursor-grok-4.5-high/C3_02.md"): {
        "verdict": "leakage",
        "morphology": "whole-word",
        "semantics": "preserving",
        "syntax": "integrated",
        "note": "地方junta与军官集团。西班牙语普通名词裸嵌入中文名词短语，"
                "两侧紧邻汉字，槽位应为「军政委员会 / 执政团」。",
    },
}


def main() -> int:
    audit = "--audit" in sys.argv
    with open(FINDINGS, "r", encoding="utf-8") as fh:
        records = [json.loads(l) for l in fh if l.strip()]

    manual = {}
    uncovered = []
    n_amb = 0
    for rec in records:
        for f in rec["findings"]:
            key = f"{rec['path']}#{f['offset']}"
            ident = (f["text"], rec["path"])
            table = LEAKAGE if f["kind"] == "non-latin" else LATIN
            if ident in table:
                manual[key] = dict(table[ident])
                continue
            if f["kind"] == "non-latin" and f["auto_verdict"] == "ambiguous":
                n_amb += 1
                manual[key] = {
                    "verdict": "legitimate",
                    "morphology": "whole-word",
                    "semantics": "n/a",
                    "syntax": "quotative",
                    "note": "多语专名 / 机构名 / 书名 / 称号的引用性使用，非泄漏。",
                }
            elif f["kind"] == "latin" and f["auto_verdict"] == "leakage":
                uncovered.append((rec["path"], f["text"]))

    if audit:
        print(CRITERION)
        print(f"ambiguous 条目共 {n_amb} 条，已按上述标准全部定判。")
        if uncovered:
            print("\n以下自动判为 leakage 的拉丁片段尚无人工标注：")
            for p, t in uncovered:
                print(f"  {p}  {t!r}")
        else:
            print("所有自动判为 leakage 的拉丁片段均已人工标注。")
        return 0

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(manual, fh, ensure_ascii=False, indent=1, sort_keys=True)

    n_leak = sum(1 for v in manual.values() if v["verdict"] == "leakage")
    print(f"已写出 manual_review.json：{len(manual)} 条改判记录，其中 leakage {n_leak} 条")
    if uncovered:
        print(f"警告：{len(uncovered)} 条拉丁 leakage 缺人工标注 → 跑 --audit 查看")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
