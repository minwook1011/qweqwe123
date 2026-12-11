# -*- coding: utf-8 -*-
"""IH 선행지표 복사 — 200억(zxczxc123) docs 의 선행지표 페이지·자료를 IH 루트로(2026-12-11 사용자).

  python3 tools/lead_sync.py <200억 클론 경로>
  · lead.html 은 위쪽 줄(브랜드·탭)만 IH 것(선행지표 · 리포트)으로 바꾼다
  · data/jp/lead/** 전부, data/jp/scr.json, 선행지표 회사 주가 data/jp/px/<코드>.json(그 회사만)
"""
import json
import os
import re
import shutil
import sys

SRC = os.path.join(sys.argv[1], "docs")
DST = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAV = '''<a class="brand" href="lead.html">IH</a>
    <nav class="market" aria-label="IH">
      <a href="lead.html" class="on" aria-current="page">선행지표</a>
      <a href="list-7q2m/">리포트</a>
    </nav>'''

for f in ("lead.js", "lead.css", "lead-theme.js", "gate.js"):
    if os.path.exists(os.path.join(SRC, f)):
        shutil.copy2(os.path.join(SRC, f), os.path.join(DST, f))
h = open(os.path.join(SRC, "lead.html"), encoding="utf-8").read()
h = re.sub(r'<a class="brand"[^>]*>.*?</a>\s*<nav class="market"[^>]*>.*?</nav>', NAV, h, count=1, flags=re.S)
h = re.sub(r"<title>.*?</title>", "<title>선행지표 — IH</title>", h, count=1)
open(os.path.join(DST, "lead.html"), "w", encoding="utf-8").write(h)

src_lead, dst_lead = os.path.join(SRC, "data", "jp", "lead"), os.path.join(DST, "data", "jp", "lead")
if os.path.isdir(dst_lead):
    shutil.rmtree(dst_lead)
shutil.copytree(src_lead, dst_lead)
os.makedirs(os.path.join(DST, "data", "jp", "px"), exist_ok=True)
if os.path.exists(os.path.join(SRC, "data", "jp", "scr.json")):
    shutil.copy2(os.path.join(SRC, "data", "jp", "scr.json"), os.path.join(DST, "data", "jp", "scr.json"))

codes = sorted(json.load(open(os.path.join(src_lead, "index.json"), encoding="utf-8"))["cos"])
ok = 0
for c in codes:
    f = os.path.join(SRC, "data", "jp", "px", f"{c}.json")
    if os.path.exists(f):
        shutil.copy2(f, os.path.join(DST, "data", "jp", "px", f"{c}.json"))
        ok += 1
print(f"선행지표 {len(codes)}곳 · 주가 {ok}곳 복사")
