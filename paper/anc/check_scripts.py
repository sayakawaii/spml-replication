#!/usr/bin/env python3
"""Fail the build if a non-Latin fragment is not wrapped in its font macro.

Termes covers Latin and Greek but not Cyrillic, and xeCJK routes every CJK
codepoint through the Han face, which has no Hangul or Katakana glyphs. Those
three scripts must therefore be wrapped in \\cyr, \\kor and \\kana. A bare
codepoint compiles without error and silently prints a blank box, so this check
guards against a defect that proofreading the source would not reveal.
"""
import re
import sys

MACROS = {
    "cyr":  ("Cyrillic", re.compile(r"[\u0400-\u04FF\u0500-\u052F]")),
    "gk":   ("Greek",    re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]")),
    "kor":  ("Hangul",   re.compile(r"[\uAC00-\uD7AF\u1100-\u11FF]")),
    "kana": ("Kana",     re.compile(r"[\u3040-\u30FF]")),
}


def wrapped_spans(text, macro):
    """Character ranges covered by \\macro{...}, honouring nested braces."""
    spans = []
    for m in re.finditer(r"\\" + macro + r"\{", text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        spans.append((m.end(), i - 1))
    return spans


def main(paths):
    problems = 0
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        # Comments are not typeset, so ignore them.
        masked = re.sub(r"(?<!\\)%.*", lambda m: " " * len(m.group()), text)
        line_of = [0] + [i for i, c in enumerate(masked) if c == "\n"]

        for macro, (label, pattern) in MACROS.items():
            spans = wrapped_spans(masked, macro)
            for m in pattern.finditer(masked):
                if any(a <= m.start() < b for a, b in spans):
                    continue
                lineno = sum(1 for p in line_of if p < m.start())
                ctx = masked[max(0, m.start() - 40):m.start() + 40]
                ctx = ctx.replace("\n", " ").strip()
                print(f"{path}:{lineno}: bare {label} {m.group()!r} "
                      f"(needs \\{macro}{{}}) ... {ctx}")
                problems += 1

    if problems:
        print(f"\n{problems} unwrapped fragment(s) -> would render as blanks.")
        return 1
    print(f"OK: all Cyrillic/Hangul/Kana wrapped in {len(paths)} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
