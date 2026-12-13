#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""발행 전 금지 용어 검사 — 카드·릴스 캡션/메타, 발행 대기실 데이터·화면 문구.

사용: python3 tools/check_terms.py [YYYY-MM-DD ...]
종료 코드 1 = 위반 있음(발행 금지).
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOARD = ROOT.parent / "kitty-publish-board" / "index.html"

PATTERNS = [
    (r"[\w-]+\.json\b", "내부 json 파일명"),
    (r"\bJSON\b", "JSON"),
    (r"\bAPI\b", "API"),
    (r"\bDB\b", "DB"),
    (r"\bendpoint\b", "endpoint"),
    (r"\bSSOT\b", "SSOT"),
    (r"스크립트", "스크립트"),
    (r"\bscript\b", "script"),
]
# 근거 URL·파일 목록 필드는 화면에 나가지 않으므로 검사에서 뺀다
SKIP_KEYS = {"source_urls", "files", "real_photo_note"}


def hits(text: str) -> list[str]:
    out = []
    for pat, label in PATTERNS:
        for m in re.finditer(pat, text):
            out.append("%s(%s)" % (m.group(0), label))
    return out


def check_text(label: str, text: str, res: list[str]) -> None:
    for h in hits(text):
        res.append("%s: %s" % (label, h))


def check_day(day: str, res: list[str]) -> None:
    for kind in ("cards", "reels"):
        base = ROOT / "assets" / kind / day
        if not base.exists():
            continue
        for cap in sorted(base.glob("*/caption.txt")):
            check_text(str(cap.relative_to(ROOT)), cap.read_text(encoding="utf-8"), res)
        for meta in sorted(base.glob("*/meta.json")):
            d = json.loads(meta.read_text(encoding="utf-8"))
            for k, v in d.items():
                if k in SKIP_KEYS:
                    continue
                if isinstance(v, str):
                    check_text("%s[%s]" % (meta.relative_to(ROOT), k), v, res)
                elif isinstance(v, list):
                    for item in v:
                        if isinstance(item, str):
                            check_text("%s[%s]" % (meta.relative_to(ROOT), k), item, res)


def check_board(res: list[str]) -> None:
    html = BOARD.read_text(encoding="utf-8")
    m = re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S)
    if m:
        for e in json.loads(m.group(1)):
            for k in ("caption", "memo", "title", "subtitle"):
                if e.get(k):
                    check_text("board:%s[%s]" % (e.get("id", "?"), k), e[k], res)
    body = re.sub(r"<script.*?</script>", "", html, flags=re.S)
    check_text("board:html", body, res)


def main(argv: list[str]) -> int:
    days = argv[1:] or ["2026-12-13"]
    res: list[str] = []
    for day in days:
        check_day(day, res)
    check_board(res)
    if res:
        print("위반 %d건" % len(res))
        for r in res:
            print(" -", r)
        return 1
    print("금지 용어 0건 (%s)" % ", ".join(days))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
