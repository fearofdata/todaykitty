#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 01:00 회차 — '오늘 뜬 소식' 1건 추가 (하루 1~2건 상한 안).

2026-12-19-avail-fukubukuro — 아베일(しまむらグループ) 산리오캐릭터즈 복주머니(福袋) 2027,
2026-12-19(토) 매장 판매 시작. 산리오 공식 발매 안내(2026-11-25)와 2026-12-18 보도
(마이나비 뉴스), 라인업 정리(コラボファン)에 적힌 사실만 쓴다. 새로 크롤링한 가격은 없다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive.json"

NEW_ITEMS = [
    {
        "id": "2026-12-19-avail-fukubukuro",
        "date": "2026-12-19",
        "date_label": "2026.12.19",
        "category": "collab",
        "title": "양의 해 키티 복주머니, 아베일 매장에서 12월 19일 열린다",
        "summary": "아베일이 12월 19일부터 산리오캐릭터즈 복주머니 30종을 전국 매장에서 판다. 온라인 선행 판매분 일부는 조기 완판, 1상품명 1인 1점까지.",
        "place": "전국 아베일 매장 (일본)",
        "image": "./assets/archive/2026-12-avail-fukubukuro.jpg",
        "image_credit": "산리오 (아베일 福袋まつり 2026→2027)",
        "docent": "아베일이 2027년 산리오캐릭터즈 복주머니를 12월 19일(토)부터 전국 매장에서 판매합니다. 라인업은 헬로키티 레이디스 6점 세트(5,500~7,700엔), 잡화 복주머니(3,300엔), 샤워·클로그 샌들과 토트백이 든 신발 복주머니(2,200엔), 양말 5켤레와 긴차쿠가 든 멘즈 삭스 복주머니(1,100엔) 등 모두 30종입니다. 2027년이 양의 해라 복슬복슬한 양 모양의 잡화 복주머니 4점 세트도 나왔습니다. 온라인 '시마무라 파크'에서는 12월 1일 11시부터 선행 판매를 시작했는데, 이 양 모양 복주머니 5종은 예약이 바로 완판돼 매장 판매가 남은 기회가 됐습니다. 구매는 1상품명 당 1인 1점까지이며, 가격은 세금 포함 엔화입니다.",
        "facts": [
            ["기간", "2026.12.19(토)~ · 전국 아베일 매장 (온라인 12.1 11:00 선행)"],
            ["라인업", "산리오캐릭터즈 복주머니 30종 · 1,100~7,700엔 (세금 포함)"],
            ["양 세트", "양 모양 잡화 복주머니 4점 세트 3,300엔 · 헬로키티 등 5종"],
            ["제한", "1상품명 당 1인 1점까지 · 점포별 취급 수량 상이"],
            ["유의", "온라인 선행 판매 중 양 모양 5종은 조기 완판 · 매장 전단은 12.18 20:00 공개"],
        ],
        "sources": [
            {"label": "산리오 공식 발매 안내 (2026.11.25)", "url": "https://www.sanrio.co.jp/news/goods/mx-avail-20261125/"},
            {"label": "보도 (마이나비 뉴스, 2026.12.18)", "url": "https://news.mynavi.jp/article/20261218-5564734/"},
            {"label": "라인업 정리 (コラボファン, 2026.12.18 갱신)", "url": "https://collabofan.com/posts/avail-sanrio-fukubukuro-2027.html"},
        ],
        "related": [],
    },
]


def main() -> int:
    data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    ids = {it["id"] for it in data["items"]}
    for it in NEW_ITEMS:
        if it["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % it["id"])
        img = ROOT / it["image"].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        data["items"].append(it)
    data["items"].sort(key=lambda x: x["date"], reverse=True)
    data["updated"] = "2026-12-19"
    data["checkline"] = "2026.12.19 확인 기준"
    ARCHIVE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("archive items", len(data["items"]))
    for it in NEW_ITEMS:
        print("  +", it["id"], "| docent", len(it["docent"]), "자")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
