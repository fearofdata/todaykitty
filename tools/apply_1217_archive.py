#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 아카이브 1건 추가 — 산리오 윈터엔젤 디자인 시리즈 8종 (12.17 일본 발매).

출처: 산리오 공식 발표(sanrio.co.jp/news/goods/mx-winter-angel-202612/, 2026.12.09 게시·12.16 갱신)
      · 산리오 12월 3주차 신상 안내(goods-release-202612-week3)
이미지: 산리오 공식 키비주얼 → ./assets/archive/2026-12-winter-angel.jpg

    python3 tools/apply_1217_archive.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive.json"

ENTRY = {
    "id": "2026-12-17-winter-angel",
    "date": "2026-12-17",
    "date_label": "2026.12.17",
    "category": "new",
    "title": "산리오가 키티를 천사로, 윈터엔젤 8종 일본 발매",
    "summary": "12월 17일 일본 산리오 직영점과 온라인숍에서 윈터엔젤 디자인 시리즈 8종이 발매됐다. 693~3,300엔, 1인 2개까지.",
    "place": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
    "image": "./assets/archive/2026-12-winter-angel.jpg",
    "image_credit": "산리오 공식",
    "docent": (
        "캐릭터들이 하얀 천사 옷을 입고 눈송이 지팡이를 든 윈터엔젤 디자인 시리즈가 12월 17일 일본에서 발매됐습니다. "
        "마스코트홀더(전 5종)와 키홀더(전 5종)가 각 2,497엔·1,793엔이고, 포치 1,980엔, 숄더백 3,300엔, 에코백 1,496엔, "
        "빅타월 3,300엔, 씰 693엔, 시크릿 미니미러(전 8종) 990엔으로 모두 693~3,300엔입니다. "
        "직영점·백화점 코너는 12월 17~20일, 온라인숍은 12월 23일까지 1인 각 아이템 각 캐릭터 2개까지 살 수 있고, "
        "온라인숍은 9시 30분부터 상품을 확인해 10시에 판매를 시작합니다. 오키나와는 항공편 지연으로 발매가 연기됐습니다."
    ),
    "facts": [
        ["발매", "2026.12.17(목) · 산리오 직영점·백화점 코너, 산리오 온라인숍"],
        ["구성", "8종 — 마스코트홀더 2,497엔 · 키홀더 1,793엔 · 포치 1,980엔 · 숄더백 3,300엔 · 에코백 1,496엔 · 빅타월 3,300엔 · 씰 693엔 · 시크릿 미니미러 990엔"],
        ["구매 제한", "1인 각 아이템 각 캐릭터 2개까지 · 시크릿 미니미러 8개까지"],
        ["기간", "직영점·백화점 12/17~12/20 · 온라인숍 12/17~12/23"],
        ["주의", "오키나와는 항공편 지연으로 연기 · 일부 매장·아울렛·산리오카페 취급 없음"],
    ],
    "sources": [
        {"label": "산리오 공식 발표 (2026.12.09·12.16 갱신)",
         "url": "https://www.sanrio.co.jp/news/goods/mx-winter-angel-202612/"},
        {"label": "산리오 12월 3주차 신상 안내 (2026.12.11)",
         "url": "https://www.sanrio.co.jp/news/goods/goods-release-202612-week3/"},
    ],
    "related": [],
}


def main() -> int:
    d = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    ids = {i["id"] for i in d["items"]}
    if ENTRY["id"] in ids:
        raise SystemExit("[x] 이미 있는 아카이브 id: %s" % ENTRY["id"])
    d["items"].append(ENTRY)
    d["updated"] = "2026-12-17"
    d["checkline"] = "2026.12.17 확인 기준"
    ARCHIVE.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("archive total", len(d["items"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
