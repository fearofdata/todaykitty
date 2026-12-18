#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 01:00 회차 — 신규 1건 등록 + 확인일 갱신.

2026-12-18부터 적용되는 원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
이번 회차 신규 1건은 아베일(しまむらグループ) 산리오캐릭터즈 복주머니(福袋) 2027로,
산리오 공식 발매 안내(2026-11-25)와 2026-12-18 보도(마이나비 뉴스)에서 확인한
공식 공지·발표 가격만 옮겼다. 새로 크롤링한 가격은 없다.

- jp-avail-fukubukuro-2027 — 2026-12-19(토)부터 전국 아베일 매장에서 판매 시작.
  온라인 '시마무라 파크' 선행 판매(12/1 11:00~)는 일부 조기 완판.
  가격은 공개된 공식 발표값(세금 포함 엔화, 1,100~7,700엔).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

AVAIL = {
    "id": "jp-avail-fukubukuro-2027",
    "date": "2026-12-19",
    "date_label": "12.19 매장 판매 (온라인 12.1~)",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "아베일 헬로키티 복주머니 2027 (산리오캐릭터즈 후쿠부쿠로)",
    "subtitle": "12월 19일 매장 판매 시작 · 30종 1,100~7,700엔 · 1인 1점",
    "image": "./assets/items/jp-avail-fukubukuro-2027.jpg?v=2026121901",
    "imageCredit": "산리오 공식",
    "store": "아베일 매장 · 시마무라 파크",
    "price": "1,100~7,700엔",
    "icon": "🎁",
    "link": "https://www.sanrio.co.jp/news/goods/mx-avail-20261125/",
    "link_label": "산리오 공식 발매 안내",
    "affiliate_links": {},
    "coupang_keyword": "헬로키티 복주머니",
    "tags": ["일본", "아베일", "복주머니", "후쿠부쿠로", "12월 19일"],
    "sale_method": "현장 판매",
    "sale_note": "전국 아베일 매장 · 온라인 '시마무라 파크' 선행 판매는 12/1 11:00 시작(일부 조기 완판)",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-19"},
    "price_table": [
        {"name": "헬로키티 레이디스 복주머니 A (6점 세트)", "released": "12.19", "price": "7,700엔", "channel": "아베일 매장"},
        {"name": "헬로키티 레이디스 복주머니 C (6점 세트·호피)", "released": "12.19", "price": "7,700엔", "channel": "아베일 매장"},
        {"name": "헬로키티 레이디스 복주머니 B (6점 세트·블랙)", "released": "12.19", "price": "5,500엔", "channel": "아베일 매장"},
        {"name": "양 모양 잡화 복주머니 4점 세트", "released": "12.19", "price": "3,300엔", "channel": "아베일 매장"},
        {"name": "신발 복주머니 (샤워·클로그 샌들 + 토트백 3점)", "released": "12.19", "price": "2,200엔", "channel": "아베일 매장"},
        {"name": "멘즈 삭스 복주머니 (양말 5켤레 + 긴차쿠)", "released": "12.19", "price": "1,100엔", "channel": "아베일 매장"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.11.25)", "url": "https://www.sanrio.co.jp/news/goods/mx-avail-20261125/"},
        {"label": "보도 (마이나비 뉴스, 2026.12.18)", "url": "https://news.mynavi.jp/article/20261218-5564734/"},
        {"label": "라인업 정리 (コラボファン, 2026.12.18 갱신)", "url": "https://collabofan.com/posts/avail-sanrio-fukubukuro-2027.html"},
    ],
    "stock_guide": {
        "app": "아베일 매장",
        "steps": [
            "12월 19일(토) 아베일 매장 판매 시작 (점포 오픈 시간 기준)",
            "매장 전단·점포별 취급 여부와 점수 제한 확인 (전단은 12/18 20:00 공개)",
            "1상품명 당 1인 1점까지 · 온라인 선행 판매분은 일부 조기 완판",
        ],
        "tip": "국내 판매와 해외 배송 공지는 없습니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["발매", "2026.12.19(토) · 전국 아베일 매장"],
        ["온라인", "시마무라 파크 12.1(화) 11:00 선행 판매 시작 · 일부 조기 완판"],
        ["라인업", "산리오캐릭터즈 복주머니 30종 (레이디스 6점 5,500·7,700엔 · 잡화 3,300엔 · 신발 2,200엔 · 멘즈삭스 1,100엔)"],
        ["가격", "1,100~7,700엔 (세금 포함)"],
        ["제한", "1상품명 당 1인 1점까지 · 점포별 취급 수량 상이"],
    ],
    "note": "산리오 공식 발매 안내(2026-11-25 게시)와 2026-12-18 보도(마이나비 뉴스)·라인업 정리를 확인해 2026-12-19 01:00에 정리했습니다. 가격은 공개된 공식 발표값(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "패션·소품"],
    "dm_keyword": "아베일",
    "direct_url": "https://todaykitty.kr/#jp-avail-fukubukuro-2027",
}


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}

    if AVAIL["id"] in ids:
        raise SystemExit("[x] 이미 있는 id: %s" % AVAIL["id"])
    img = ROOT / AVAIL["image"].split("?")[0].lstrip("./")
    if not img.exists():
        raise SystemExit("[x] 이미지 없음: %s" % img)

    items.insert(0, AVAIL)
    data["updated"] = "2026-12-19"
    data["notice"] = "가격·재고·행사 기간은 2026-12-19 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    print("  +", AVAIL["id"], "|", AVAIL["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
