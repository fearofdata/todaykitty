#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 아카이브 2번째 1건 — 키디랜드 × 에투알 에 그리오트 'PARTY DECORATING' (12.18 발매, D-1).

출처: 키디랜드 공식 이벤트 페이지(2026.11.25) · 산리오 공식 발표(2026.11.25)
      · 하라주쿠 키디랜드 온라인 상품 페이지(2026.12.17 재확인 — 3,960엔·발매예정일 2026/12/18)
이미지: 키디랜드/산리오 상품 이미지(봉제인형 S) → ./assets/archive/2026-12-kiddyland-etoile.jpg

    python3 tools/apply_1217_04_archive.py
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive.json"
SRC_IMG = ROOT / "assets" / "items" / "jp-kiddyland-etoile-plush-s.jpg"
DST_IMG = ROOT / "assets" / "archive" / "2026-12-kiddyland-etoile.jpg"

ENTRY = {
    "id": "2026-12-17-kiddyland-etoile",
    "date": "2026-12-17",
    "date_label": "2026.12.17",
    "category": "collab",
    "title": "키티가 파티를 꾸민다, 키디랜드×에투알 에 그리오트 12월 18일",
    "summary": ("키디랜드 24개 매장에서 12월 18일 헬로키티×에투알 에 그리오트 "
                "'PARTY DECORATING' 16종이 나온다. 660~3,960엔, 2,500엔마다 홀로그램 스티커."),
    "place": "키디랜드 24개 매장 · 하라주쿠 키디랜드 온라인숍 (일본)",
    "image": "./assets/archive/2026-12-kiddyland-etoile.jpg",
    "image_credit": "키디랜드 / 산리오",
    "docent": (
        "파티를 꾸미는 키티를 그린 헬로키티×에투알 에 그리오트 콜라보 'HELLO KITTY PARTY DECORATING'이 "
        "12월 18일 일본 키디랜드 24개 매장에 들어옵니다. 봉제인형 S 3,960엔, 페어 마스코트 3,630엔, "
        "클리어 파우치 3,080엔, 긴차쿠 토트 3,850엔, 서모 보틀 3,520엔, 플레이트 3,630엔처럼 "
        "가방과 식탁에 쓰는 물건이 많고, 트레이딩 하트 캔배지 660엔·아크릴 마커 참 990엔·"
        "아크릴 카라비너 1,320엔은 블라인드 포장이라 디자인을 고를 수 없습니다. 모두 세금 포함 "
        "660~3,960엔이고, 2,500엔 이상 구매할 때마다 전 4종 중 하나인 홀로그램 스티커를 1장(최대 4장) 받습니다. "
        "하라주쿠 키디랜드 온라인숍은 12월 14일 12시부터 선행예약을 받고 있고, 매장에 따라 취급하지 않는 "
        "상품이 있으니 가기 전에 매장 공지를 확인하는 편이 좋습니다."
    ),
    "facts": [
        ["발매", "2026.12.18(금) · 키디랜드 24개 매장, 하라주쿠 키디랜드 온라인숍"],
        ["구성", "16종 660~3,960엔 — 봉제인형 S 3,960엔 · 페어 마스코트 3,630엔 · 클리어 파우치 3,080엔 · 긴차쿠 토트 3,850엔 · 서모 보틀 3,520엔 · 플레이트 3,630엔"],
        ["트레이딩", "하트 캔배지(전 5종) 660엔 · 아크릴 마커 참(전 4종) 990엔 · 아크릴 카라비너(전 4종) 1,320엔 — 블라인드 포장"],
        ["특전", "2,500엔(세금 포함) 이상 구매마다 홀로그램 스티커 전 4종 중 1장 (1회 최대 4장)"],
        ["예약", "하라주쿠 키디랜드 온라인숍 2026.12.14(월) 12:00부터 선행예약"],
        ["주의", "매장에 따라 일부 상품 미취급 · 가격은 모두 세금 포함 엔화"],
    ],
    "sources": [
        {"label": "키디랜드 공식 이벤트 페이지 (2026.11.25)",
         "url": "https://www.kiddyland.co.jp/event/kitty_etoile/"},
        {"label": "산리오 공식 발표 (2026.11.25)",
         "url": "https://www.sanrio.co.jp/news/goods/kt-etoile-et-griotte-20261125/"},
        {"label": "하라주쿠 키디랜드 온라인 상품 페이지 (2026.12.17 확인 · 3,960엔)",
         "url": "https://store.shopping.yahoo.co.jp/harajuku-kiddyland/4580873032309.html"},
    ],
    "related": [],
}


def main() -> int:
    d = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    ids = {i["id"] for i in d["items"]}
    if ENTRY["id"] in ids:
        raise SystemExit("[x] 이미 있는 아카이브 id: %s" % ENTRY["id"])
    DST_IMG.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC_IMG, DST_IMG)
    d["items"].append(ENTRY)
    d["updated"] = "2026-12-17"
    d["checkline"] = "2026.12.17 확인 기준"
    ARCHIVE.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("archive total", len(d["items"]), "· image", DST_IMG.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
