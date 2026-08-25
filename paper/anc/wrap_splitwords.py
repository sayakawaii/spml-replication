#!/usr/bin/env python3
"""Wrap quoted split words in \\splitword so xeCJK glue is suppressed.

The paper's central claim is that a transliteration prefix is followed directly
by source-language orthography with nothing in between. xeCJK's default
Han/Western glue would insert a visible space and misrepresent the data, so
every span where a Han character abuts Latin or Cyrillic is wrapped.
"""
import re
import sys

HAN = r"\u4e00-\u9fff"
CYR = r"\u0400-\u04FF"
LAT = r"A-Za-z\u00C0-\u024F\u1E00-\u1EFF"

# Ordered: the most specific pattern must win, otherwise a shorter match would
# split a word that a longer pattern should have captured whole.
PATTERNS = [
    # 诺\cyr{менкла}图拉 - Han, Cyrillic, Han
    (rf"(?<!\\splitword\{{)([{HAN}]+\\cyr\{{[{CYR} ]+\}}[{HAN}]+)", r"\\splitword{\1}"),
    # \leak{普}ueblo / \leak{马}aml\=uk - marked Han prefix, Latin tail
    (rf"(\\leak\{{[{HAN}]+\}}(?:\\=)?[{LAT}]+(?:\\=[{LAT}])?[{LAT}]*)", r"\\splitword{\1}"),
    # 达\leak{éné}人 / 桑坦\leak{ander} - Han prefix, marked Latin tail
    (rf"([{HAN}]+\\leak\{{[{LAT}]+\}}(?:[{HAN}]+)?)", r"\\splitword{\1}"),
]


def already_wrapped(text, start):
    """True if position `start` already sits inside a \\splitword{...}."""
    for m in re.finditer(r"\\splitword\{", text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        if m.end() <= start < i - 1:
            return True
    return False


def main(paths):
    total = 0
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for pat, repl in PATTERNS:
            out, last, n = [], 0, 0
            for m in re.finditer(pat, text):
                if already_wrapped(text, m.start()):
                    continue
                out.append(text[last:m.start()])
                out.append(re.sub(pat, repl, m.group(0)))
                last = m.end()
                n += 1
            out.append(text[last:])
            text = "".join(out)
            total += n
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        c = len(re.findall(r"\\splitword\{", text))
        print(f"{path}: {c} \\splitword spans")
    print(f"wrapped {total} new span(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
