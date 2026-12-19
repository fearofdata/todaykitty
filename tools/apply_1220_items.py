#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 01:00 회차 — 신규 3건 등록 (산리오 일본 정품 신상·복주머니).

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
여기 적힌 금액은 모두 산리오 공식 발표(공식몰·정품) 고정 엔화 가격이고,
새로 크롤링한 실시간 가격은 없다.

1) jp-sanrio-fukubukuro-2027 — 산리오 2027 복주머니(헬로키티).
   예약 12/1~13 종료 · 매장 수령 12/26(토)~ · 온라인 12/25(금)~ 순차 발송 · 4,990엔.
   출처: 산리오 공식 예약 안내 2026-11-20 (mx-happybag-20261120)
2) jp-manekineko-design-2026 — 산리오 마네키네코 디자인 시리즈.
   12/24(목) 발매 · 440~3,696엔 (헬로키티 봉제인형 3,696엔 등).
   출처: 산리오 공식 12월 4주 신상 안내 2026-12-16 (mx-maneki-neko-202612)
3) jp-cherry-rouge-design-2026 — 산리오 사쿠란보 루주 디자인 시리즈.
   12/24(목) 발매 · 693~2,497엔.
   출처: 산리오 공식 12월 4주 신상 안내 2026-12-16 (mx-cherry-rouge-202612)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

NEW_ITEMS = [
    {
        "id": "jp-sanrio-fukubukuro-2027",
        "date": "2026-12-20",
        "date_label": "12.1~13 예약 · 12.25 발송 · 12.26 매장 수령",
        "badge": "일본 현지",
        "category": "글로벌",
        "title": "산리오 헬로키티 복주머니 2027 (후쿠부쿠로)",
        "subtitle": "12.1~13 예약 종료 · 12.25 온라인 발송 · 12.26 매장 수령 · 4,990엔",
        "image": "./assets/items/jp-sanrio-fukubukuro-2027.jpg?v=2026122001",
        "imageCredit": "산리오 공식",
        "store": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
        "price": "4,990엔",
        "icon": "🎍",
        "link": "https://www.sanrio.co.jp/news/goods/mx-happybag-20261120/",
        "link_label": "산리오 공식 예약 안내 (11.20)",
        "affiliate_links": {},
        "coupang_keyword": "헬로키티 복주머니 2027",
        "search_keyword": "산리오 2027 복주머니 헬로키티",
        "tags": ["일본", "산리오", "복주머니", "후쿠부쿠로", "2027"],
        "sale_method": "사전 예약",
        "sale_note": "예약 12/1~12/13 종료 · 매장 수령 12/26(토)~ · 온라인 12/25(금)~ 순차 발송",
        "channel_type": "both",
        "dday": {"type": "upcoming", "from": "2026-12-25", "label": "온라인 발송"},
        "price_table": [
            {"name": "福袋（2027）ハローキティ", "released": "12.25 발송 / 12.26 수령", "price": "4,990엔", "channel": "산리오 온라인숍·매장"},
        ],
        "channels": [
            {"label": "산리오 공식 예약 안내 (2026.11.20)", "url": "https://www.sanrio.co.jp/news/goods/mx-happybag-20261120/"},
            {"label": "산리오 온라인숍 상품 페이지 (헬로키티)", "url": "https://shop.sanrio.co.jp/item/detail/1_1_2612155004_90/KT_-/-"},
        ],
        "stock_guide": {
            "app": "산리오 온라인숍 (일본)",
            "steps": [
                "예약은 12월 1일(화)~12월 13일(일)로 종료 (온라인은 Sanrio+ 회원 한정)",
                "매장 예약분은 12월 26일(토)부터 수령",
                "온라인 주문분은 12월 25일(금)부터 순차 발송 (배송일 지정 불가)",
                "1인당 캐릭터별 1개까지 · 각 점 수량 한정",
            ],
            "tip": "예약이 끝난 상품입니다. 매장 예약 정원이 차지 않은 경우에 한해 초매출 이후 점포 판매 가능성이 있다고 공지되어 있습니다. 가격은 세금 포함 엔화입니다.",
        },
        "specs": [
            ["가격", "4,990엔 (세금 포함)"],
            ["예약", "2026.12.1(화)~12.13(일) · 매장 및 산리오 온라인숍(본점, Sanrio+ 회원 한정)"],
            ["수령·발송", "매장 12.26(토)~ 수령 · 온라인 12.25(금)~ 순차 발송"],
            ["구성", "지퍼 토트백 · 2027년 양(히츠지) 연도 표기 봉제인형 · 마스코트홀더 · 티슈박스커버 · 모코모코 룸소크 · 바스타올 등"],
            ["라인업", "헬로키티·마이멜로디·폼폼푸린·시나모롤·쿠로미·포차코·마이스위트피아노 (7종)"],
            ["제한", "1인당 캐릭터별 1개까지 · 수량 소진 시 조기 종료"],
        ],
        "note": "산리오 공식 예약 안내(2026-11-20 게시)를 2026-12-20 01:00에 확인했습니다. 예약은 12월 13일에 종료됐고, 매장 수령은 12월 26일부터, 온라인 주문은 12월 25일부터 순차 발송됩니다. 가격은 세금 포함 엔화입니다.",
        "content_type": "global",
        "role": "bait",
        "season_themes": ["연말 선물"],
        "curation_themes": ["선물·파티", "패션·소품"],
        "dm_keyword": "산리오복주머니",
        "direct_url": "https://todaykitty.kr/#jp-sanrio-fukubukuro-2027",
    },
    {
        "id": "jp-manekineko-design-2026",
        "date": "2026-12-20",
        "date_label": "12.24 발매 · 일본",
        "badge": "12.24 발매",
        "category": "글로벌",
        "title": "산리오 마네키네코 디자인 시리즈 (헬로키티 봉제인형·마스코트홀더)",
        "subtitle": "12월 24일 발매 · 헬로키티 누이구루미 3,696엔 · 440~3,696엔",
        "image": "./assets/items/jp-manekineko-design-2026.jpg?v=2026122001",
        "imageCredit": "산리오 공식",
        "store": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
        "price": "440~3,696엔",
        "icon": "🐱",
        "link": "https://www.sanrio.co.jp/news/goods/mx-maneki-neko-202612/",
        "link_label": "산리오 공식 발표",
        "affiliate_links": {},
        "coupang_keyword": "산리오 마네키네코 헬로키티",
        "search_keyword": "산리오 마네키네코 디자인 시리즈",
        "tags": ["일본", "산리오", "마네키네코", "신년", "봉제인형"],
        "sale_method": "현장 판매",
        "sale_note": "12/24(목) 발매 · 산리오 직영점·백화점 산리오 코너, 산리오 온라인숍(일본) · 일부 점포 제외",
        "channel_type": "both",
        "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
        "price_table": [
            {"name": "헬로키티 봉제인형", "released": "12.24", "price": "3,696엔", "channel": "산리오"},
            {"name": "마스코트홀더 (전 6종)", "released": "12.24", "price": "각 2,497엔", "channel": "산리오"},
            {"name": "백 참 (전 6종)", "released": "12.24", "price": "각 990엔", "channel": "산리오"},
            {"name": "씰", "released": "12.24", "price": "440엔", "channel": "산리오"},
            {"name": "캐릭터형 킨차쿠 (전 3종)", "released": "12.24", "price": "각 1,650엔", "channel": "산리오"},
        ],
        "channels": [
            {"label": "산리오 공식 발표 (2026.12.16)", "url": "https://www.sanrio.co.jp/news/goods/mx-maneki-neko-202612/"},
            {"label": "산리오 12월 4주차 신상 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/goods-release-202612-week4/"},
        ],
        "stock_guide": {
            "app": "산리오 온라인숍 (일본)",
            "steps": [
                "12월 24일(목) 9:30부터 온라인숍에서 상품 확인 (판매 시작 10:00)",
                "산리오 직영점·백화점 산리오 코너에서도 같은 날 발매",
                "일부 점포·아울렛·산리오카페는 취급하지 않음",
            ],
            "tip": "국내 판매처는 확인되지 않았습니다. 일본 현지 판매가·세금 포함 엔화 기준입니다.",
        },
        "specs": [
            ["발매", "2026.12.24(목) · 산리오 직영점·백화점 산리오 코너, 산리오 온라인숍"],
            ["가격", "440~3,696엔 (헬로키티 봉제인형 3,696엔 · 마스코트홀더 2,497엔 · 백 참 990엔 · 씰 440엔 · 킨차쿠 1,650엔)"],
            ["캐릭터", "헬로키티·마이멜로디·폼폼푸린·시나모롤·쿠로미·포차코"],
            ["비고", "일부 점포·아울렛·산리오카페 취급 없음 · 온라인 12.24 9:30 상품 공개, 10:00 판매"],
        ],
        "note": "산리오 공식 발표(2026-12-16 게시, 12월 4주 신상 안내)를 2026-12-20 01:00에 확인했습니다. 가격은 세금 포함 엔화입니다.",
        "content_type": "global",
        "role": "bait",
        "season_themes": ["연말 선물", "신년"],
        "curation_themes": ["선물·파티"],
        "dm_keyword": "마네키네코",
        "direct_url": "https://todaykitty.kr/#jp-manekineko-design-2026",
    },
    {
        "id": "jp-cherry-rouge-design-2026",
        "date": "2026-12-20",
        "date_label": "12.24 발매 · 일본",
        "badge": "12.24 발매",
        "category": "글로벌",
        "title": "산리오 사쿠란보 루주 디자인 시리즈 (마스코트홀더·키홀더)",
        "subtitle": "12월 24일 발매 · 693~2,497엔 · 산리오 정품",
        "image": "./assets/items/jp-cherry-rouge-design-2026.jpg?v=2026122001",
        "imageCredit": "산리오 공식",
        "store": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
        "price": "693~2,497엔",
        "icon": "🍒",
        "link": "https://www.sanrio.co.jp/news/goods/mx-cherry-rouge-202612/",
        "link_label": "산리오 공식 발표",
        "affiliate_links": {},
        "coupang_keyword": "산리오 체리 헬로키티",
        "search_keyword": "산리오 사쿠란보 루주 디자인 시리즈",
        "tags": ["일본", "산리오", "체리", "사쿠란보", "12월 24일"],
        "sale_method": "현장 판매",
        "sale_note": "12/24(목) 발매 · 산리오 직영점·백화점 산리오 코너, 산리오 온라인숍(일본) · 1인 각 아이템 각 캐릭터 2개까지",
        "channel_type": "both",
        "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
        "price_table": [
            {"name": "마스코트홀더 (전 6종)", "released": "12.24", "price": "각 2,497엔", "channel": "산리오"},
            {"name": "키홀더 (전 4종)", "released": "12.24", "price": "각 1,397엔", "channel": "산리오"},
            {"name": "토트백", "released": "12.24", "price": "2,497엔", "channel": "산리오"},
            {"name": "포치", "released": "12.24", "price": "1,980엔", "channel": "산리오"},
            {"name": "킨차쿠", "released": "12.24", "price": "990엔", "channel": "산리오"},
            {"name": "스티커 세트", "released": "12.24", "price": "693엔", "channel": "산리오"},
            {"name": "시크릿 브로치 (전 8종)", "released": "12.24", "price": "990엔", "channel": "산리오"},
        ],
        "channels": [
            {"label": "산리오 공식 발표 (2026.12.16)", "url": "https://www.sanrio.co.jp/news/goods/mx-cherry-rouge-202612/"},
            {"label": "산리오 12월 4주차 신상 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/goods-release-202612-week4/"},
        ],
        "stock_guide": {
            "app": "산리오 온라인숍 (일본)",
            "steps": [
                "12월 24일(목) 9:30부터 온라인숍에서 상품 확인 (판매 시작 10:00)",
                "산리오 직영점·백화점 산리오 코너에서도 같은 날 발매",
                "매장 12/24~12/27, 온라인 12/24~12/28 1인 각 아이템 각 캐릭터 2개까지 (시크릿 브로치 8개까지)",
            ],
            "tip": "국내 판매처는 확인되지 않았습니다. 일본 현지 판매가·세금 포함 엔화 기준입니다.",
        },
        "specs": [
            ["발매", "2026.12.24(목) · 산리오 직영점·백화점 산리오 코너, 산리오 온라인숍"],
            ["가격", "693~2,497엔"],
            ["캐릭터", "헬로키티·마이멜로디·시나모롤·쿠로미·마론크림·마이스위트피아노·위시미멜·코기뮨"],
            ["제한", "1인 각 아이템 각 캐릭터 2개까지 · 시크릿 브로치 8개까지"],
            ["구성", "마스코트홀더·키홀더·토트백·포치·킨차쿠·스티커세트·시크릿브로치"],
        ],
        "note": "산리오 공식 발표(2026-12-16 게시, 12월 4주 신상 안내)를 2026-12-20 01:00에 확인했습니다. 가격은 세금 포함 엔화입니다.",
        "content_type": "global",
        "role": "bait",
        "season_themes": ["연말 선물"],
        "curation_themes": ["선물·파티"],
        "dm_keyword": "사쿠란보루주",
        "direct_url": "https://todaykitty.kr/#jp-cherry-rouge-design-2026",
    },
]


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    ids = {it["id"] for it in data["items"]}
    for it in NEW_ITEMS:
        if it["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % it["id"])
        img = ROOT / it["image"].lstrip("./").split("?")[0]
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        data["items"].append(it)
    data["updated"] = "2026-12-20"
    data["notice"] = "가격·재고·행사 기간은 2026-12-20 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("data items", len(data["items"]))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
