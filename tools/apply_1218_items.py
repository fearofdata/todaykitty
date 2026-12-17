#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 01:00 회차 — 신규 2건 등록 + 확인일 갱신.

2026-12-18부터 적용되는 원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
그래서 이번 회차 신규 2건은 가격을 새로 크롤링하지 않았고,
공식 발표에 적힌 고정가(엔화)만 그대로 옮겼다.

1) emart-kitty-gift-set — 산리오코리아 공식 게시물(2026-12-17 보도)로 확인한
   이마트 한정 헬로키티 스페셜 기프트 세트. 가격은 매장 확인(미확인).
2) jp-heralbony-puroland-wear — 2026-12-18 퓨어로랜드 발매
   헬로키티 × 헤랄보니 티셔츠·파커. 공식 발표 고정가 4,180엔·9,900엔.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

EMART = {
    "id": "emart-kitty-gift-set",
    "date": "2026-12-17",
    "date_label": "12.17~ 한정 1만 개",
    "badge": "마트 한정",
    "category": "편의점·마트",
    "title": "헬로키티 스페셜 기프트 세트 (미용티슈 6종 + 무릎담요)",
    "subtitle": "전국 이마트 한정 1만 개 · 산타 키티 티슈 6종 + 130×80cm 담요",
    "image": "./assets/items/emart-kitty-gift-set.jpg?v=2026121801",
    "imageCredit": "산리오코리아(@sanrio_kr) / K-TREND TIMES",
    "store": "이마트",
    "price": "매장 확인",
    "icon": "🎁",
    "link": "https://www.instagram.com/p/DhCfE8sE_xL/",
    "link_label": "산리오코리아 공식 게시물",
    "affiliate_links": {},
    "coupang_keyword": "헬로키티 무릎담요 미용티슈 기프트세트",
    "tags": ["이마트", "크리스마스", "한정", "선물세트", "리빙"],
    "sale_method": "현장 판매",
    "sale_note": "전국 이마트 매장 · 전점 합계 1만 개 한정 (이름이 비슷한 편의점 emart24와 다른 매장)",
    "channel_type": "offline",
    "dday": {"type": "ongoing", "from": "2026-12-17"},
    "price_table": [],
    "channels": [
        {"label": "산리오코리아 공식 인스타그램", "url": "https://www.instagram.com/p/DhCfE8sE_xL/"},
        {"label": "상품 소개 (K-TREND TIMES, 2026.12.17)", "url": "https://www.k-trendtimes.com/articles/261217-4h61"},
    ],
    "stock_guide": {
        "app": "이마트 매장",
        "steps": [
            "가까운 이마트 매장에 방문 (편의점 emart24가 아닙니다)",
            "판매대에서 '헬로키티 스페셜 기프트 세트' 이름으로 확인",
            "방문 전 매장 재고를 전화로 확인해 두면 헛걸음을 줄일 수 있어요",
        ],
        "tip": "전점 합계 1만 개 한정이라 일정보다 빨리 동날 수 있습니다. 가격은 매장에서 확인하세요.",
    },
    "specs": [
        ["구성", "미용티슈 60매 × 6입 + 무릎담요 1장"],
        ["담요 크기", "1300 × 800mm"],
        ["판매처", "전국 이마트 (emart24 편의점과 다름)"],
        ["수량", "전점 합계 1만 개 한정"],
        ["가격", "매장 확인"],
    ],
    "note": "2026-12-17 산리오코리아 공식 게시물·보도로 확인. 크리스마스 시즌 한정 구성이며, 가격은 공식 채널에 안내되지 않아 매장 확인으로 남깁니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "리빙·데코"],
    "dm_keyword": "이마트키티",
    "direct_url": "https://todaykitty.kr/#emart-kitty-gift-set",
}

HERALBONY = {
    "id": "jp-heralbony-puroland-wear",
    "date": "2026-12-18",
    "date_label": "12.18 발매",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "헬로키티 × 헤랄보니 티셔츠·파커 (퓨어로랜드)",
    "subtitle": "4,180엔·9,900엔 · 퓨어로랜드 3층 엔트런스 왜건",
    "image": "./assets/items/jp-heralbony-puroland-wear.jpg?v=2026121801",
    "imageCredit": "헤랄보니 / 산리오 (WEB DIGVII)",
    "store": "산리오 퓨어로랜드",
    "price": "4,180엔 ~ 9,900엔",
    "icon": "👕",
    "link": "https://digvii.com/entertainment/hello-kitty-heralbony-puroland-goods-2026",
    "link_label": "발매 소개 (WEB DIGVII)",
    "affiliate_links": {},
    "coupang_keyword": "헬로키티 티셔츠 파카",
    "tags": ["일본", "퓨어로랜드", "헤랄보니", "콜라보", "어패럴"],
    "sale_method": "현장 판매",
    "sale_note": "퓨어로랜드 3층 엔트런스 왜건 · 재고 소진 시 종료",
    "channel_type": "offline",
    "dday": {"type": "until", "from": "2026-12-18", "to": "2026-12-31"},
    "price_table": [
        {"name": "티셔츠 (M·XL)", "released": "12.18", "price": "4,180엔", "channel": "퓨어로랜드 현장"},
        {"name": "긴팔 파커 (L)", "released": "12.18", "price": "9,900엔", "channel": "퓨어로랜드 현장"},
    ],
    "channels": [
        {"label": "발매 소개 (WEB DIGVII, 2026.12.17)", "url": "https://digvii.com/entertainment/hello-kitty-heralbony-puroland-goods-2026"},
    ],
    "stock_guide": {
        "app": "퓨어로랜드",
        "steps": [
            "퓨어로랜드 3층 '엔트런스 왜건'에서 판매",
            "재고가 소진되면 기간과 상관없이 판매 종료",
            "파크 입장권이 있어야 매장을 이용할 수 있어요",
        ],
        "tip": "토트백은 2027년 2월 발매 예정으로 아직 나오지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.18(금)"],
        ["구성", "티셔츠 M·XL 각 4,180엔 · 긴팔 파커 L 9,900엔 (세금 포함)"],
        ["장소", "산리오 퓨어로랜드 3층 엔트런스 왜건"],
        ["주의", "재고 소진 시 종료 · 토트백은 2027년 2월 예정"],
    ],
    "note": "헤랄보니 계약 작가 쿠도 미도리(工藤みどり)의 작품 《무제(청)》를 헬로키티와 겹친 디자인입니다. 일본 현지 판매로 국내 정식 판매처는 확인되지 않았습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "헤랄보니",
    "direct_url": "https://todaykitty.kr/#jp-heralbony-puroland-wear",
}


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}

    for new in (EMART, HERALBONY):
        if new["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % new["id"])
        img = ROOT / new["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)

    items.insert(0, HERALBONY)
    items.insert(0, EMART)
    data["updated"] = "2026-12-18"
    data["notice"] = "가격·재고·행사 기간은 2026-12-18 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in (EMART, HERALBONY):
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
