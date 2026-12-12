#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 팩 2편 전면 개편 (weekend-popup 7장 · japan-new 7장).

- `insta-pack-2026-12-12.json` 의 두 piece만 교체한다. 나머지 piece(특히 starbucks-rush)는
  읽은 그대로 다시 쓴다(내용·장수 무변경 검증 포함).
- `data.json` 에 일본 신상 3건(CASETiFY·Urban Sophistication·유니클로 UT)을 추가한다.

사용:
    python3 tools/apply_1212_rebuild.py            # 적용
    python3 tools/apply_1212_rebuild.py --check     # 적용 없이 현재 상태만 확인
"""
from __future__ import annotations

import argparse
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
PACK = HERE / "insta-pack-2026-12-12.json"
DATA = HERE / "data.json"
TODAY = "2026-12-12"

POPUP = {
    "id": "pack-1212-weekend-popup",
    "date": TODAY,
    "date_label": "성수 12.01~12.31 / 용산 11.25~12.27",
    "badge": "주말 팝업",
    "category": "팝업·전시",
    "title": "연말 키티 팝업 2곳 · 혜택 총정리",
    "subtitle": "성수 베리시(콜라보 20종) · 용산 물음표 상점",
    "image": "",
    "imageCredit": "",
    "store": "베리시 성수 · 아이파크몰 용산",
    "price": "팝업 2곳 + 살 것 2 + 체크리스트",
    "icon": "🎪",
    "link": "https://popply.co.kr/popup/6912",
    "link_label": "팝업 상세 (팝플리)",
    "coupang_keyword": "헬로키티 팝업",
    "tags": ["팝업", "주말", "성수", "용산"],
    "sale_method": "현장 방문",
    "sale_note": "베리시는 예약 없이 현장 입장, 물음표 상점은 금·토·일 사전예약 병행",
    "channel_type": "offline",
    "dday": {"type": "until", "from": "2026-12-01", "to": "2026-12-31"},
    "price_table": [
        {"name": "베리시 X 헬로키티 팝업 (성수)", "released": "12.01~12.31", "price": "무료 입장", "channel": "성수"},
        {"name": "산리오 물음표 상점 (용산)", "released": "11.25~12.27", "price": "무료 입장", "channel": "용산"},
        {"name": "베리시 키티 트라이앵글 브라렛", "released": "11.27", "price": "42,900원", "channel": "KREAM"},
        {"name": "베리시 키티 코튼 파자마 세트", "released": "11.27", "price": "128,000원", "channel": "KREAM"},
        {"name": "베리시 키티 슬립 그레이", "released": "11.27", "price": "64,000원", "channel": "KREAM"},
    ],
    "channels": [
        {"label": "베리시 팝업 (팝플리)", "url": "https://popply.co.kr/popup/6912"},
        {"label": "물음표 상점 (팝가)", "url": "https://popga.co.kr/popup/17705"},
        {"label": "KREAM 베리시 브랜드샵 (콜라보 20종)", "url": "https://kream.co.kr/brand-stores/verish"},
    ],
    "stock_guide": {
        "app": "네이버 예약",
        "steps": [
            "베리시 성수: 연무장길 36, 예약 없이 11:00~22:00 현장 입장",
            "물음표 상점: 금·토·일·공휴일은 네이버 사전예약 + 현장 웨이팅",
            "물음표 상점 현장 접수는 매일 09:30부터, 호출 후 10분 내 입장",
        ],
        "tip": "KREAM에서 품절된 파우치·코튼 파자마·타월 로브는 베리시 팝업 매장 재고를 직접 확인하는 편이 빠릅니다. 물음표 상점은 현금 없는 매장입니다.",
    },
    "specs": [
        ["정리 기준", "2026.12.12 확인"],
        ["팝업 1", "베리시 X 헬로키티 · 12.01~12.31 · 성동구 연무장길 36"],
        ["팝업 2", "산리오 물음표 상점 · 11.25~12.27 · 용산 아이파크몰 리빙파크 6F"],
        ["베리시 혜택", "전 구매 웰컴 패키징 / 6만 원 이상 프리미엄 패키징 + 럭키 운세 카드"],
        ["입장", "베리시 현장 방문 / 물음표 상점 금·토·일 사전예약"],
    ],
    "note": "팝플리·팝가·KREAM 베리시 브랜드샵·아이파크몰 안내 2026-12-12 확인 기준. 가격은 KREAM 정가이고 일정·증정은 주최 사정으로 바뀔 수 있습니다.",
    "content_type": "popup",
    "caption": (
        "연말 키티 팝업 2곳, 혜택까지 정리\n\n"
        "1. 베리시 X 헬로키티 팝업 (성수)\n"
        "서울 성동구 연무장길 36 · 12.01~12.31 · 매일 11:00~22:00\n"
        "예약 없이 현장 입장, 콜라보 20종을 직접 입어보고 살 수 있어요\n"
        "혜택: 전 구매 웰컴 패키징(포장지+쇼핑백) / 6만 원 이상 프리미엄 패키징 + 럭키 운세 카드 추첨\n"
        "대표 상품: 트라이앵글 브라렛 42,900원 / 슬립 그레이 64,000원 / 코튼 파자마 세트 128,000원\n\n"
        "2. 산리오 물음표 상점 (용산)\n"
        "아이파크몰 용산점 리빙파크 6층 · 11.25~12.27\n"
        "크리스마스 기프트 샵 콘셉트 한정 굿즈 + 포토존\n"
        "일~목 10:30~20:30 / 금·토·공휴일 10:30~21:00, 현금 없는 매장\n"
        "월~목은 현장 웨이팅만, 금·토·일·공휴일은 네이버 사전예약과 현장 웨이팅을 함께 운영해요\n"
        "현장 접수는 매일 09:30부터, 호출 후 10분 안에 입장해야 해요\n\n"
        "방문 전 체크\n"
        "- 성수는 11시 오픈이라 12시 전에 들어가면 여유가 있어요\n"
        "- 주말 용산은 사전예약이 먼저, 못 잡으면 9시 30분 현장 접수\n"
        "- KREAM 품절 3종(파우치·코튼 파자마·타월 로브)은 팝업 매장 재고를 먼저 확인\n\n"
        "가격은 12월 12일 확인 기준 KREAM 정가이고, 매장·행사 사정에 따라 달라질 수 있어요.\n\n"
        "댓글에 [키티] 남겨주시면 지도 링크를 DM으로 보내드려요.\n"
        "프로필 링크: todaykitty.kr\n\n"
        "#헬로키티 #산리오 #키티팝업 #성수팝업 #용산팝업\n"
        "(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
    ),
    "cover_title": "연말 키티 팝업 2곳\n혜택 총정리",
    "count_unit": "건",
    "summary": "5건 · 팝업 2곳 + 베리시 픽 2 + 방문 체크리스트",
    "items": [
        {
            "name": "베리시 X 헬로키티 팝업 (성수)",
            "chip": "성수 베리시",
            "price": "12.01~12.31",
            "store": "베리시 성수",
            "meta": "성동구 연무장길 36 · 매일 11:00~22:00",
            "desc": [
                "콜라보 20종 직접 입어보고 구매 · 예약 없이 입장",
                "6만 원 이상 프리미엄 패키징 + 럭키 카드",
            ],
            "image": "assets/items/popup-verish-lineup.jpg",
            "fit": "cover",
            "cover_fit": "cover",
        },
        {
            "name": "산리오 물음표 상점 (용산)",
            "chip": "용산 물음표 상점",
            "price": "11.25~12.27",
            "store": "아이파크몰 리빙파크 6F",
            "meta": "일~목 10:30~20:30 · 금·토 21:00까지",
            "desc": [
                "크리스마스 기프트 샵 한정 굿즈·포토존",
                "금·토·일은 네이버 사전예약 + 현장 웨이팅",
            ],
            "image": "assets/items/popup-sanrio-question-shop.jpg",
            "fit": "contain",
            "cover_fit": "contain",
        },
        {
            "name": "트라이앵글 브라렛 · 파자마 쇼츠 세트",
            "chip": "브라렛 42,900원",
            "price": "42,900원 / 48,000원",
            "store": "KREAM · 베리시",
            "meta": "핑크·그레이 2색 · 사이즈 S·M·L",
            "desc": [
                "레이스 트리밍 + 잔잔한 키티 패턴, 1순위 픽",
                "코튼 파자마 쇼츠 세트·포인텔 브라탑은 48,000원",
            ],
            "image": "assets/items/verish-bralette-pink.png",
            "fit": "contain",
            "cover_fit": "contain",
        },
        {
            "name": "코튼 파자마 세트 · 슬립",
            "chip": "파자마·슬립",
            "price": "128,000원 / 64,000원",
            "store": "KREAM · 베리시",
            "meta": "코튼 파자마 세트 128,000원 · 슬립 그레이 64,000원",
            "desc": [
                "슬립 하나로 6만 원을 넘겨 프리미엄 패키징",
                "연말 선물 1순위는 핑크 파이핑 코튼 파자마 세트",
            ],
            "image": "assets/items/verish-pajama-set-pink.png",
            "fit": "contain",
            "cover_fit": "contain",
        },
        {
            "name": "방문 전 체크리스트",
            "chip": "체크리스트",
            "store": "성수 → 용산 하루 동선",
            "meta": "2026.12.12 확인 기준",
            "bullets": [
                "성수 11:00 오픈 — 12시 전 입장하면 여유, 연무장길 36 1·2층",
                "용산은 금·토·일 네이버 사전예약 먼저, 없으면 09:30 현장 접수",
                "물음표 상점은 현금 없는 매장 — 카드·간편결제 준비",
                "KREAM 품절 3종(파우치·코튼 파자마·타월 로브)은 매장 재고 먼저 확인",
                "결제 전 KREAM 정가와 매장 가격 비교 (6만 원 기준 혜택 계산)",
            ],
            "note": "베리시 6만 원 이상 = 프리미엄 패키징 + 럭키 운세 카드 추첨",
        },
    ],
    "closing": {
        "title": "이번 주말\n팝업 2곳",
        "page_lines": [
            "팝업 2곳 일정·위치·혜택",
            "베리시 콜라보 20종 가격",
            "재고·예약 링크까지",
        ],
        "cta": "댓글에 [키티] 남기면 지도 DM",
    },
}

JAPAN = {
    "id": "pack-1212-japan-new",
    "date": TODAY,
    "date_label": "12.07~12.11 발매 · 12.12 확인",
    "badge": "예비 · 글로벌",
    "category": "글로벌",
    "title": "일본 키티 12월 신상 5선",
    "subtitle": "메조피아노·오자가·케이스티파이·어반소피스티케이션·유니클로",
    "image": "",
    "imageCredit": "",
    "store": "산리오 재팬 · 히키다시 · 유니클로",
    "price": "1,990엔~28,100엔",
    "icon": "🇯🇵",
    "link": "https://www.sanrio.co.jp/news/goods/mx-mezzo-piano-202612/",
    "link_label": "발매 안내 (산리오 재팬)",
    "coupang_keyword": "일본 헬로키티 신상",
    "tags": ["일본", "발매", "글로벌", "직구"],
    "sale_method": "온라인",
    "sale_note": "일본 현지 판매·예약. 국내 배송 아님(구매대행 이용)",
    "channel_type": "both",
    "dday": {"type": "ongoing", "from": "2026-12-07"},
    "price_table": [
        {"name": "유니클로 UT 헬로키티 박시핏", "released": "12.07", "price": "각 1,990엔", "channel": "유니클로"},
        {"name": "CASETiFY 헬로키티 케이스", "released": "12.08", "price": "6,380~15,180엔", "channel": "CASETiFY"},
        {"name": "메조피아노 마스코트 홀더", "released": "12.10", "price": "3,696엔", "channel": "산리오"},
        {"name": "오자가 카드케이스", "released": "12.10 예약", "price": "13,200엔", "channel": "히키다시"},
        {"name": "Urban Sophistication 파퍼 케이스", "released": "12.11", "price": "20,200엔", "channel": "라포레 하라주쿠"},
        {"name": "Urban Sophistication 소프 케이스", "released": "12.11", "price": "28,100엔", "channel": "공식몰"},
    ],
    "channels": [
        {"label": "메조피아노 X 산리오 (산리오 재팬)", "url": "https://www.sanrio.co.jp/news/goods/mx-mezzo-piano-202612/"},
        {"label": "오자가 X 헬로키티 (히키다시 스토어)", "url": "https://store.hkds.jp/"},
        {"label": "CASETiFY 헬로키티 D4", "url": "https://www.casetify.com/ja_JP/co-lab/hello-kitty-d4"},
        {"label": "Urban Sophistication X 헬로키티 (산리오)", "url": "https://www.sanrio.co.jp/news/goods/kt-urban-sophistication-20261211/"},
        {"label": "유니클로 UT 헬로키티 (산리오)", "url": "https://www.sanrio.co.jp/news/goods/kt-uniqlo-ut-20261207/"},
    ],
    "stock_guide": {
        "app": "산리오 온라인숍 · 유니클로",
        "steps": [
            "유니클로 UT는 일본 전 매장·온라인스토어, XS·XXL·3XL은 온라인만",
            "CASETiFY는 12.08 11:00(JST) 온라인 동시 오픈, 일본 10개 매장",
            "오자가는 히키다시 스토어 예약, 2027년 2월 순차 발송",
        ],
        "tip": "모두 일본 현지 판매가(세금 포함)입니다. 구매대행을 쓰면 수수료·배송비가 더해지니 총액으로 비교하세요.",
    },
    "specs": [
        ["정리 기준", "2026.12.12 확인"],
        ["발매일", "유니클로 12.07 · CASETiFY 12.08 · 메조피아노 12.10 · 오자가 12.10 예약 · US 12.11"],
        ["가격대", "1,990엔(UT) ~ 28,100엔(US 소프 케이스), 세금 포함"],
        ["발송", "오자가는 2027년 2월 상순부터 순차 발송"],
        ["주의", "일본 현지 판매 기준 · 국내 정식 출시 일정은 미확인"],
    ],
    "note": "산리오 재팬 발매 안내(12.07·12.10·12.11), CASETiFY 공식·뉴스와이어(12.07), 유니클로 UT 안내 기준. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "caption": (
        "일본에서 12월에 나온 키티 신상 5선\n\n"
        "1. 메조피아노 X 산리오캐릭터즈 2차 (12.10)\n"
        "마스코트홀더 3,696엔 · 토트백 2,970엔 · 키홀더·플랫파우치 1,793엔\n"
        "산리오 온라인숍 10시 오픈\n\n"
        "2. OJAGA DESIGN X 헬로키티 (12.10 예약)\n"
        "수제 소가죽 24종 · 카드케이스 13,200엔 · 리본 백참 5,500엔 · 키캡 4,950엔\n"
        "도쿄 다치카와 공방 제작, 2027년 2월 순차 발송\n\n"
        "3. CASETiFY X 헬로키티 Y2K (12.08 세계 동시 발매)\n"
        "케이스 6,380~15,180엔 · 테크 액세서리 3,960~16,060엔\n"
        "3D 리본 마그세이프 그립 스탠드, 라인스톤 케이스가 대표작\n"
        "국내는 케이스티파이 도산 포함 15개 매장에서도 판매\n\n"
        "4. Urban Sophistication X 헬로키티 (12.11)\n"
        "파퍼 케이스 20,200엔 · 소프 케이스 28,100엔 · 도 케이스 22,900엔, 4종\n"
        "라포레 하라주쿠 2F와 공식 온라인스토어\n\n"
        "5. 유니클로 UT X 헬로키티 리본 (12.07)\n"
        "박시핏 그래픽 티셔츠 4종 각 1,990엔 (XS~3XL)\n"
        "일본 전 매장·온라인스토어, XS·XXL·3XL은 온라인만\n\n"
        "가격은 세금 포함 엔화이고 일본 현지 판매 기준이에요.\n"
        "구매대행을 쓰면 수수료와 배송비가 더해집니다.\n\n"
        "댓글에 [키티] 남겨주시면 링크를 DM으로 보내드려요.\n"
        "프로필 링크: todaykitty.kr\n\n"
        "#헬로키티 #산리오 #일본신상 #키티굿즈 #해외구매\n"
        "(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
    ),
    "cover_title": "일본 키티\n12월 신상 5선",
    "count_unit": "건",
    "summary": "5건 · 12.07~12.11 발매·예약 · 세금 포함 엔화",
    "items": [
        {
            "name": "메조피아노 X 산리오캐릭터즈 2차",
            "chip": "메조피아노",
            "price": "3,696엔~",
            "store": "산리오 온라인숍",
            "meta": "12.10 10:00 발매 · 세금 포함",
            "desc": [
                "마스코트홀더 3,696엔 · 토트백 2,970엔",
                "키홀더·플랫파우치 1,793엔",
            ],
            "image": "assets/items/global-mezzo-piano-sanrio.jpg",
            "fit": "cover",
        },
        {
            "name": "OJAGA DESIGN X 헬로키티",
            "chip": "오자가 레더",
            "price": "4,950엔~",
            "store": "히키다시 스토어",
            "meta": "12.10 예약 · 2027년 2월 발송",
            "desc": [
                "키캡 4,950엔 · 백참 5,500엔 · 카드케이스 13,200엔",
                "도쿄 다치카와 공방 수제 소가죽 24종",
            ],
            "image": "assets/items/global-ojaga-leather.jpg",
            "fit": "cover",
        },
        {
            "name": "CASETiFY X 헬로키티 Y2K",
            "chip": "케이스티파이",
            "price": "6,380엔~",
            "store": "CASETiFY",
            "meta": "12.08 세계 동시 발매 · 케이스 6,380~15,180엔",
            "desc": [
                "3D 리본 맥세이프 그립 스탠드 · 라인스톤 케이스",
                "액세서리 3,960~16,060엔 · 국내 15개 매장",
            ],
            "image": "assets/items/casetify-hello-kitty-y2k.jpg",
            "fit": "cover",
            "cover_focus": 0.5,
        },
        {
            "name": "Urban Sophistication X 헬로키티",
            "chip": "어반소피스티케이션",
            "price": "20,200엔~",
            "store": "라포레 하라주쿠 2F",
            "meta": "12.11 발매 · 공식몰·UNiCASE",
            "desc": [
                "파퍼 20,200엔 · 소프 28,100엔 · 도 22,900엔 4종",
                "아이폰 16~18 Pro Max 대응",
            ],
            "image": "assets/items/urban-sophistication-hello-kitty.jpg",
            "fit": "cover",
            "cover_focus": 0.62,
        },
        {
            "name": "유니클로 UT X 헬로키티 리본",
            "chip": "유니클로 UT",
            "price": "각 1,990엔",
            "store": "유니클로",
            "meta": "12.07 발매 · 일본 전 매장·온라인",
            "desc": [
                "박시핏 그래픽 티셔츠 4종, 리본 테마",
                "XS·XXL·3XL은 온라인스토어만",
            ],
            "image": "assets/items/uniqlo-ut-hello-kitty.jpg",
            "fit": "cover",
        },
    ],
    "closing": {
        "title": "일본 신상\n5선 정리",
        "page_lines": [
            "엔화 가격은 세금 포함",
            "구매대행 수수료까지 비교",
            "발매일·예약 링크까지",
        ],
        "cta": "댓글에 [키티] 남기면 링크 DM",
    },
}

NEW_ITEMS = [
    {
        "id": "casetify-hello-kitty-y2k",
        "date": "2026-12-08",
        "date_label": "12.08 발매",
        "badge": "해외 발매",
        "category": "글로벌",
        "title": "CASETiFY X 헬로키티 Y2K 컬렉션",
        "subtitle": "라인스톤 케이스 · 3D 리본 맥세이프 그립, 세계 동시 발매",
        "image": "./assets/items/casetify-hello-kitty-y2k.jpg",
        "imageCredit": "CASETiFY 제공",
        "store": "CASETiFY",
        "price": "6,380~16,060엔",
        "icon": "📱",
        "link": "https://www.casetify.com/ja_JP/co-lab/hello-kitty-d4",
        "link_label": "컬렉션 페이지 (CASETiFY)",
        "coupang_keyword": "케이스티파이 헬로키티 케이스",
        "tags": ["일본", "글로벌", "케이스"],
        "sale_method": "온·오프라인",
        "sale_note": "12.08 11:00(JST) 온라인 동시 오픈, 일본 10개 매장·국내 15개 매장",
        "channel_type": "both",
        "dday": {"type": "ongoing", "from": "2026-12-08"},
        "price_table": [
            {"name": "헬로키티 폰 케이스", "released": "12.08", "price": "6,380~15,180엔", "channel": "CASETiFY"},
            {"name": "테크 액세서리", "released": "12.08", "price": "3,960~16,060엔", "channel": "CASETiFY"},
        ],
        "channels": [
            {"label": "CASETiFY 헬로키티 D4", "url": "https://www.casetify.com/ja_JP/co-lab/hello-kitty-d4"},
            {"label": "출시 보도 (뉴스와이어)", "url": "https://www.newswire.co.kr/newsRead.php?no=1048856"},
        ],
        "stock_guide": {
            "app": "CASETiFY Co-Lab",
            "steps": [
                "CASETiFY 공식 사이트·Co-Lab 앱에서 기종 선택",
                "국내는 케이스티파이 도산 포함 15개 오프라인 매장",
                "웨이팅리스트는 12.04 17:00(KST)에 오픈, 발매 알림용",
            ],
            "tip": "케이스와 테크 액세서리 가격대가 다릅니다. 기종별 지원 여부를 먼저 확인하세요.",
        },
        "specs": [
            ["발매", "2026.12.08 (세계 동시, JST 11:00)"],
            ["가격", "케이스 6,380~15,180엔 / 액세서리 3,960~16,060엔 (세금 포함)"],
            ["대표작", "리플 케이스 · 라인스톤 케이스 · 3D 리본 맥세이프 그립 스탠드"],
            ["판매처", "CASETiFY 온라인·Co-Lab 앱·일본 10개 매장·국내 15개 매장"],
        ],
        "note": "CASETiFY 공식 컬렉션 페이지·뉴스와이어 보도자료(12.07) 기준. 가격은 세금 포함 엔화입니다.",
    },
    {
        "id": "urban-sophistication-hello-kitty",
        "date": "2026-12-11",
        "date_label": "12.11 발매",
        "badge": "해외 발매",
        "category": "글로벌",
        "title": "Urban Sophistication X 헬로키티 케이스 4종",
        "subtitle": "파퍼·소프·도 케이스, 라포레 하라주쿠 2F 발매",
        "image": "./assets/items/urban-sophistication-hello-kitty.jpg",
        "imageCredit": "산리오 제공",
        "store": "Urban Sophistication Tokyo",
        "price": "20,200~28,100엔",
        "icon": "🎀",
        "link": "https://www.sanrio.co.jp/news/goods/kt-urban-sophistication-20261211/",
        "link_label": "발매 안내 (산리오 재팬)",
        "coupang_keyword": "어반소피스티케이션 헬로키티 케이스",
        "tags": ["일본", "글로벌", "케이스"],
        "sale_method": "온·오프라인",
        "sale_note": "라포레 하라주쿠 2F·공식 온라인스토어·UNiCASE 공식몰",
        "channel_type": "both",
        "dday": {"type": "ongoing", "from": "2026-12-11"},
        "price_table": [
            {"name": "The Soap Case 리본스톤 (밀키핑크)", "released": "12.11", "price": "28,100엔", "channel": "공식몰"},
            {"name": "The Puffer Case 도트 (블랙·아이스핑크)", "released": "12.11", "price": "각 20,200엔", "channel": "공식몰"},
            {"name": "The Dough Case (화이트)", "released": "12.11", "price": "22,900엔", "channel": "공식몰"},
        ],
        "channels": [
            {"label": "산리오 발매 안내", "url": "https://www.sanrio.co.jp/news/goods/kt-urban-sophistication-20261211/"},
            {"label": "Urban Sophistication 공식 온라인스토어", "url": "https://www.urban-sophistication.com/"},
        ],
        "stock_guide": {
            "app": "Urban Sophistication",
            "steps": [
                "라포레 하라주쿠 2F Urban Sophistication Tokyo 매장",
                "공식 온라인스토어·UNiCASE 공식몰에서도 판매",
                "기종별 지원 여부 확인 (Soap은 iPhone Duo까지)",
            ],
            "tip": "케이스 4종 모두 아이폰 16~18 Pro Max 대응입니다. 표시 가격은 세금 포함.",
        },
        "specs": [
            ["발매", "2026.12.11 판매 중"],
            ["가격", "소프 28,100엔 / 도 22,900엔 / 파퍼 각 20,200엔"],
            ["판매처", "Urban Sophistication Tokyo(라포레 하라주쿠 2F)·공식몰·UNiCASE"],
        ],
        "note": "산리오 재팬 발매 안내(12.11) 기준. 표시 가격은 세금 포함 엔화입니다.",
    },
    {
        "id": "uniqlo-ut-hello-kitty",
        "date": "2026-12-07",
        "date_label": "12.07 발매",
        "badge": "해외 발매",
        "category": "글로벌",
        "title": "유니클로 UT X 헬로키티 리본 컬렉션",
        "subtitle": "박시핏 그래픽 티셔츠 4종, 각 1,990엔",
        "image": "./assets/items/uniqlo-ut-hello-kitty.jpg",
        "imageCredit": "산리오 제공",
        "store": "유니클로",
        "price": "각 1,990엔",
        "icon": "👕",
        "link": "https://www.sanrio.co.jp/news/goods/kt-uniqlo-ut-20261207/",
        "link_label": "발매 안내 (산리오 재팬)",
        "coupang_keyword": "유니클로 UT 헬로키티",
        "tags": ["일본", "글로벌", "티셔츠"],
        "sale_method": "온·오프라인",
        "sale_note": "일본 UT 풀라인업 매장·온라인스토어. 국내 출시 일정은 미확인",
        "channel_type": "both",
        "dday": {"type": "ongoing", "from": "2026-12-07"},
        "price_table": [
            {"name": "헬로키티 UT 박시핏 (4종)", "released": "12.07", "price": "각 1,990엔", "channel": "유니클로"},
        ],
        "channels": [
            {"label": "유니클로 UT 헬로키티 (일본)", "url": "https://www.uniqlo.com/jp/ja/spl/ut-graphic-tees/hello-kitty"},
            {"label": "산리오 발매 안내", "url": "https://www.sanrio.co.jp/news/goods/kt-uniqlo-ut-20261207/"},
        ],
        "stock_guide": {
            "app": "유니클로 앱",
            "steps": [
                "일본 UT 풀라인업 매장과 온라인스토어에서 판매",
                "사이즈 XS·S·M·L·XL·XXL·3XL, XS·XXL·3XL은 온라인만",
                "국내 출시 여부는 유니클로 코리아 공지 확인",
            ],
            "tip": "일부 매장은 판매 시작일이 다를 수 있습니다. 4종 모두 리본을 테마로 한 성인용 디자인입니다.",
        },
        "specs": [
            ["발매", "2026.12.07"],
            ["가격", "각 1,990엔 (세금 포함)"],
            ["사이즈", "XS~3XL (XS·XXL·3XL 온라인 전용)"],
            ["판매처", "일본 UT 풀라인업 매장·유니클로 온라인스토어"],
        ],
        "note": "산리오 재팬(12.07)·유니클로 UT 안내 기준. 국내 정식 출시 일정은 확인되지 않았습니다.",
    },
]


def apply(check_only: bool = False):
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    others_before = {p["id"]: json.dumps(p, ensure_ascii=False, sort_keys=True)
                     for p in pack["pieces"] if p["id"] not in (POPUP["id"], JAPAN["id"])}
    for i, p in enumerate(pack["pieces"]):
        if p["id"] == POPUP["id"]:
            pack["pieces"][i] = POPUP
        elif p["id"] == JAPAN["id"]:
            pack["pieces"][i] = JAPAN
    pack["note"] = ("2026-12-12 오늘의키티 인스타 콘텐츠 팩. 6편 = 스타벅스 · 주말 신상 · 팝업 · "
                    "베리시 언더웨어 · 베리시 라운지웨어 · 일본. render_cards.py --item-json "
                    "insta-pack-2026-12-12.json --item-id <id> 로 그대로 렌더된다. 발행 순서는 "
                    "projects/kitty-publish-board/index.html 참고(추천 #1 스타벅스 → #6 일본, 바이럴 기준).")
    others_after = {p["id"]: json.dumps(p, ensure_ascii=False, sort_keys=True)
                    for p in pack["pieces"] if p["id"] not in (POPUP["id"], JAPAN["id"])}
    if others_before != others_after:
        raise SystemExit("[x] 다른 편이 변경됨 — 중단")

    data = json.loads(DATA.read_text(encoding="utf-8"))
    ids = {it["id"] for it in data["items"]}
    for item in NEW_ITEMS:
        if item["id"] in ids:
            data["items"] = [item if it["id"] == item["id"] else it for it in data["items"]]
        else:
            data["items"].append(item)

    print("pieces:", [(p["id"], len(p.get("items") or []), len(p.get("items") or []) + 2) for p in pack["pieces"]])
    print("data items:", len(data["items"]))
    if check_only:
        return
    PACK.write_text(json.dumps(pack, ensure_ascii=False, indent=1), encoding="utf-8")
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("written")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    apply(a.check)
