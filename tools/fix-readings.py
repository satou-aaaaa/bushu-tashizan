#!/usr/bin/env python3
"""data.js の読み（音読み・訓読み）だけを tools/readings.py の選び方で直す（問題・まちがいの札・並びは変えない）。

使い方: python3 tools/fix-readings.py
make-data.py は KanjiVG・JMdict も要るが、読みは常用漢字表（tools/joyo-onkun.csv）だけで決まるので、読みを直すときはこちらでよい。
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from readings import Readings

R = Readings()
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data.js")
src = open(p, encoding="utf-8").read()
n = 0
def fix(m):
    global n
    line = m.group(0)
    it = json.loads(line.rstrip(","))
    on, kun = R.on(it[0], it[8]), R.kun(it[0])
    if (on, kun) != (it[5], it[6]):
        n += 1
        print(f"{it[0]}: {it[5]}/{it[6]} → {on}/{kun}（{it[7]} {it[8]}）", file=sys.stderr)
    it[5], it[6] = on, kun
    return json.dumps(it, ensure_ascii=False, separators=(",", ":")) + ("," if line.endswith(",") else "")
out = re.sub(r'^\["[^\n]*\],?$', fix, src, flags=re.M)
open(p, "w", encoding="utf-8").write(out)
print(f"読みを直した字 {n}", file=sys.stderr)
