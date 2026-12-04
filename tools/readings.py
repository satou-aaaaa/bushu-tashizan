"""答えの字に添える読み（音読み・訓読み）を選ぶ（make-data.py と fix-readings.py が使う。標準ライブラリだけ）。

読みは常用漢字表の音訓だけから選ぶ。表は tools/joyo-onkun.csv：文部科学省「音訓の小・中・高等学校段階別割り振り表（平成29年3月）」
https://www.mext.go.jp/a_menu/shotou/new-cs/1385768.htm を npm の onkun（MIT、© 2023 marmooo）が CSV にしたもの。
1行 = 字,小学校で習う音訓,中学校,高校（空白区切り。訓の送りがなは「-」の後）。

前は KANJIDIC2 の先頭の読みをそのまま出していて、志「シリング」・粉「デシメートル」・対「あいて」・字「あざ」・兄「ケイ」など、
単位の読みや常用漢字表に無い読みが出ていた（2026-12-04 読み合わせで見つけた）。
- 音読み：熟語の読みに入っているものを先に（兄弟 きょうだい → キョウ）。無ければ、早い段階で習うもの。
- 訓読み：早い段階で習うものの先頭。常用漢字表に訓が無い字は出さない。
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))


def kata2hira(s):
    return "".join(chr(ord(ch) - 0x60) if "ァ" <= ch <= "ヶ" else ch for ch in s)


def is_on(v):
    return all("ァ" <= ch <= "ヶ" or ch == "ー" for ch in v)


class Readings:
    def __init__(self, path=os.path.join(HERE, "joyo-onkun.csv")):
        self.t = {}
        for row in csv.reader(open(path, encoding="utf-8")):
            if row:
                self.t[row[0]] = [v.split() for v in row[1:4]]  # [小学, 中学, 高校]

    def _all(self, k):
        return [v for stage in self.t.get(k, []) for v in stage]

    def on(self, k, wr=""):
        ons = [v for v in self._all(k) if is_on(v)]
        for o in ons:
            if kata2hira(o) in (wr or ""):
                return o
        return ons[0] if ons else ""

    def kun(self, k):
        kuns = [v for v in self._all(k) if not is_on(v)]
        return kuns[0].replace("-", "") if kuns else ""
