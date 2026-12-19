#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 09:22 '타 채널 일일 소싱' — 신규 8건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 채널(무신사·오늘의집) 4건은 가격을 '판매처 확인'으로 두고 페이지에서 확인한
  사실(신상 공개일·배송 예정일·구성·크기)만 옮겼다.
- 일본 공식 발매 안내(산리오·Ball&Chain KOBE) 4건은 공식 발표 고정가(엔화)만 옮겼다.

1) musinsa-auroraworld-camping-light-keyring — 오로라월드 2026.12.17 무신사 신상
   산리오 헬로키티 볼빨간 캠핑 라이트 키링
2) ohou-morningbird-miniature-package-charm — 모닝버드 산리오 헬로키티 미니어처 패키지 참 키링
3) ohou-morningbird-2027-pocket-planner — 모닝버드 2027 헬로키티 포켓 월간 스케줄러
4) ohou-morningbird-fluffy-mini-pouch — 모닝버드 산리오 헬로키티·시나모롤 뽀글이 미니 파우치 키링
5) jp-cvs-kitty-omamori-charm-2026 — 산리오캐릭터즈 お守り風チャーム (12.19 일본 편의점 4사 한정)
6) jp-donki-kitty-ringbox-cake — ゆめきゅんリングBOX 쇼트케이크 (돈키호테·아피타·피아고 한정)
7) jp-donki-kitty-travel-items — 돈키호테 한정 산리오캐릭터즈 트래블 아이템 3종 (12.20 발매)
8) jp-ballchain-70s-kitty — Ball&Chain 70s HELLO KITTY 컬렉션 (12.19 발매)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

MUSINSA_CAMPING_KEYRING = {
    "id": "musinsa-auroraworld-camping-light-keyring",
    "date": "2026-12-19",
    "date_label": "12.17 신상 · 상시 판매",
    "badge": "무신사 신상",
    "category": "굿즈",
    "title": "산리오 헬로키티 볼빨간 캠핑 라이트 키링",
    "subtitle": "오로라월드 12.17 신상 · 헬로키티 인형 라이트 키링 · 품번 5017728423",
    "image": "./assets/items/musinsa-auroraworld-camping-light-keyring.jpg?v=2026121901",
    "imageCredit": "오로라월드 / 무신사",
    "store": "무신사",
    "price": "판매처 확인",
    "icon": "🔦",
    "link": "https://www.musinsa.com/products/8043830",
    "link_label": "무신사 상품 페이지",
    "affiliate_links": {},
    "tags": ["무신사", "키링", "캠핑", "라이트", "키즈", "신상"],
    "sale_method": "온라인 판매",
    "sale_note": "무신사 스토어 · 회원 전 품목 무료배송 · 12.24(목) 이내 발송 예정",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "무신사 상품 페이지", "url": "https://www.musinsa.com/products/8043830"},
    ],
    "stock_guide": {
        "app": "무신사",
        "steps": [
            "무신사에서 '헬로키티 캠핑 라이트 키링'으로 검색",
            "상품 페이지에서 재고와 발송 일정 확인 (12.24(목) 이내 발송 예정)",
            "무신사 회원은 전 품목 무료배송",
        ],
        "tip": "2026-12-17 공개된 신상품입니다. 가격·할인은 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["품번", "5017728423"],
        ["브랜드", "오로라월드 (AURORAWORLD)"],
        ["분류", "키즈 · 장난감 · 작동 완구"],
        ["신상 공개", "2026.12.17"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-19 무신사 상품 페이지에서 확인했습니다. 오로라월드가 2026-12-17 공개한 헬로키티 볼빨간 캠핑 라이트 키링 신상품입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "캠핑키티",
    "direct_url": "https://todaykitty.kr/#musinsa-auroraworld-camping-light-keyring",
}

OHOU_PACKAGE_CHARM = {
    "id": "ohou-morningbird-miniature-package-charm",
    "date": "2026-12-19",
    "date_label": "상시 판매 · 12.19 확인",
    "badge": "오늘의집",
    "category": "굿즈",
    "title": "모닝버드 산리오 헬로키티 미니어처 패키지 참 키링",
    "subtitle": "하드 케이스 안 미니어처 피규어 참 · 헬로키티·마이멜로디 2종",
    "image": "./assets/items/ohou-morningbird-miniature-package-charm.jpg?v=2026121901",
    "imageCredit": "모닝버드 / 오늘의집",
    "store": "오늘의집",
    "price": "판매처 확인",
    "icon": "🔑",
    "link": "https://store.ohou.se/goods/4298466",
    "link_label": "오늘의집 상품 페이지",
    "affiliate_links": {},
    "tags": ["키링", "참", "미니어처", "패키지", "오늘의집", "산리오"],
    "sale_method": "온라인 판매",
    "sale_note": "오늘의집 · 배송비 3,500원 (10만 원 이상 무료배송) · 12/23(수) 이내 도착 예정",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "오늘의집 상품 페이지", "url": "https://store.ohou.se/goods/4298466"},
    ],
    "stock_guide": {
        "app": "오늘의집",
        "steps": [
            "오늘의집에서 '헬로키티 미니어처 패키지'로 검색",
            "헬로키티 · 마이멜로디 중 옵션 선택",
            "12/23(수) 이내 도착 예정 · 10만 원 이상 무료배송",
        ],
        "tip": "가격은 판매처에서 확인하세요. 2026-12-18 원칙에 따라 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["구성", "미니어처 피규어 참 키링 (헬로키티 / 마이멜로디)"],
        ["크기", "가로 약 4.8cm × 세로 약 5.5cm × 두께 약 2cm (체인 제외)"],
        ["소재", "투명 하드 케이스 (케이스 안 피규어는 꺼낼 수 없음)"],
        ["원산지", "중국 (일본 수입)"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-19 오늘의집 상품 페이지에서 확인했습니다. 투명 하드 케이스 안에 미니어처 피규어와 소품이 담긴 참 키링으로, 헬로키티와 마이멜로디 2종입니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "패키지키링",
    "direct_url": "https://todaykitty.kr/#ohou-morningbird-miniature-package-charm",
}

OHOU_2027_PLANNER = {
    "id": "ohou-morningbird-2027-pocket-planner",
    "date": "2026-12-19",
    "date_label": "2027년 다이어리 · 12.19 확인",
    "badge": "오늘의집",
    "category": "굿즈",
    "title": "모닝버드 2027 헬로키티 포켓 월간 스케줄러 수첩",
    "subtitle": "2027년 미니 월간 플래너 · 2026.12~2028.1 14개월 구성 · 투명 PVC 커버",
    "image": "./assets/items/ohou-morningbird-2027-pocket-planner.jpg?v=2026121901",
    "imageCredit": "모닝버드 / 오늘의집",
    "store": "오늘의집",
    "price": "판매처 확인",
    "icon": "🗓️",
    "link": "https://store.ohou.se/goods/4301872",
    "link_label": "오늘의집 상품 페이지",
    "affiliate_links": {},
    "tags": ["다이어리", "플래너", "2027", "문구", "오늘의집"],
    "sale_method": "온라인 판매",
    "sale_note": "오늘의집 · 배송비 3,500원 (10만 원 이상 무료배송) · 12/23(수) 이내 도착 예정",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "오늘의집 상품 페이지", "url": "https://store.ohou.se/goods/4301872"},
    ],
    "stock_guide": {
        "app": "오늘의집",
        "steps": [
            "오늘의집에서 '2027 헬로키티 포켓 스케줄러'로 검색",
            "상품 페이지에서 옵션·재고 확인 후 결제",
            "12/23(수) 이내 도착 예정 · 10만 원 이상 무료배송",
        ],
        "tip": "가격은 판매처에서 확인하세요. 2026-12-18 원칙에 따라 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["구성", "2026년 12월 ~ 2028년 1월 월간 캘린더 (총 14개월) + 줄노트 약 10페이지"],
        ["크기", "A6 · 가로 11cm × 세로 15.5cm"],
        ["커버", "투명 PVC 커버 포함"],
        ["원산지", "일본 (Made in Japan)"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-19 오늘의집 상품 페이지에서 확인했습니다. 일본 산리오 라이선스 정품 2027년 포켓 월간 스케줄러입니다. 공휴일·기념일은 일본 기준으로 표기되어 있습니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["문구·다이어리"],
    "dm_keyword": "2027키티플래너",
    "direct_url": "https://todaykitty.kr/#ohou-morningbird-2027-pocket-planner",
}

OHOU_FLUFFY_POUCH = {
    "id": "ohou-morningbird-fluffy-mini-pouch",
    "date": "2026-12-19",
    "date_label": "상시 판매 · 12.19 확인",
    "badge": "오늘의집",
    "category": "굿즈",
    "title": "모닝버드 산리오 헬로키티·시나모롤 뽀글이 미니 파우치 키링",
    "subtitle": "복슬복슬 화이트 원단 · 헬로키티(레드)/시나모롤(화이트) · 입구 8.5×6.5cm",
    "image": "./assets/items/ohou-morningbird-fluffy-mini-pouch.jpg?v=2026121901",
    "imageCredit": "모닝버드 / 오늘의집",
    "store": "오늘의집",
    "price": "판매처 확인",
    "icon": "🧸",
    "link": "https://store.ohou.se/goods/4385956",
    "link_label": "오늘의집 상품 페이지",
    "affiliate_links": {},
    "tags": ["파우치", "키링", "에어팟", "뽀글이", "오늘의집"],
    "sale_method": "온라인 판매",
    "sale_note": "오늘의집 · 배송비 3,500원 (10만 원 이상 무료배송) · 12/22(화) 이내 도착 예정",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "오늘의집 상품 페이지", "url": "https://store.ohou.se/goods/4385956"},
    ],
    "stock_guide": {
        "app": "오늘의집",
        "steps": [
            "오늘의집에서 '헬로키티 뽀글이 미니 파우치'로 검색",
            "헬로키티(레드) · 시나모롤(화이트) 중 옵션 선택",
            "12/22(화) 이내 도착 예정 · 10만 원 이상 무료배송",
        ],
        "tip": "일반 신용카드와 니베아 스틱형 립밤 크기의 소지품은 들어가지 않는 미니 사이즈입니다. 가격은 판매처에서 확인하세요.",
    },
    "specs": [
        ["구성", "에어팟·이어폰 미니 파우치 키링 (헬로키티 · 시나모롤)"],
        ["크기", "입구 가로 약 8.5cm × 세로 약 6.5cm"],
        ["소재", "뽀글이(플러시) 원단 · 컬러 고리 + 깅엄 체크 스트랩"],
        ["원산지", "중국 (일본 수입)"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-19 오늘의집 상품 페이지에서 확인했습니다. 일본 산리오 라이선스 정품 미니 파우치 키링으로, 헬로키티는 레드·시나모롤은 화이트 고리로 매치되어 있습니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티파우치키링",
    "direct_url": "https://todaykitty.kr/#ohou-morningbird-fluffy-mini-pouch",
}

JP_CVS_OMAMORI = {
    "id": "jp-cvs-kitty-omamori-charm-2026",
    "date": "2026-12-19",
    "date_label": "12.19 발매 · 편의점 순차",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오캐릭터즈 お守り風チャーム (일본 편의점 한정 8종)",
    "subtitle": "12.19 발매 · 792엔 · 헬로키티 등 전 8종 · 부적 모양 참 + 소원 미니 플레이트",
    "image": "./assets/items/jp-cvs-kitty-omamori-charm-2026.jpg?v=2026121901",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "일본 편의점 4사 (패밀리마트·로손·미니스톱·데일리야마자키)",
    "price": "792엔",
    "icon": "🎐",
    "link": "https://www.sanrio.co.jp/news/goods/mx-cvs-charm-20261218/",
    "link_label": "산리오 공식 발매 안내",
    "affiliate_links": {},
    "tags": ["일본", "편의점", "한정", "참", "부적", "12월 19일"],
    "sale_method": "현장 판매",
    "sale_note": "전국 패밀리마트·로손·미니스톱·데일리야마자키 순차 발매 (점포별 시차 있음)",
    "channel_type": "offline",
    "dday": {"type": "ongoing", "from": "2026-12-19"},
    "price_table": [
        {"name": "お守り風チャーム (전 8종 · 헬로키티 포함)", "released": "12.19~", "price": "각 792엔", "channel": "전국 편의점 4사"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/mx-cvs-charm-20261218/"},
    ],
    "stock_guide": {
        "app": "일본 편의점",
        "steps": [
            "12/19(토)부터 전국 패밀리마트·로손·미니스톱·데일리야마자키에서 순차 발매",
            "발매일은 점포마다 다르고 취급하지 않는 점포도 있음",
            "미니 플레이트에 소원을 적어 나만의 부적으로 꾸밀 수 있음",
        ],
        "tip": "가격은 공식 발표된 메이커 희망 소매가(세금 포함)입니다.",
    },
    "specs": [
        ["발매", "2026.12.19(토)부터 순차"],
        ["판매처", "전국 패밀리마트 · 로손 · 미니스톱 · 데일리야마자키"],
        ["라인업", "전 8종 (헬로키티·쿠로미·시나모롤·폼폼푸린·우사하나·마이멜로디·포챠코·케로케로케로피)"],
        ["가격", "각 792엔 (세금 포함)"],
        ["구성", "お守り風チャーム + 소원을 적는 미니 플레이트"],
    ],
    "note": "2026-12-18 산리오 공식 발매 안내(日)에서 확인했습니다. 일본 전국 편의점 한정 상품으로, 국내 판매 여부는 확인되지 않았습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "패션·소품"],
    "dm_keyword": "일본편의점키티",
    "direct_url": "https://todaykitty.kr/#jp-cvs-kitty-omamori-charm-2026",
}

JP_DONKI_RINGBOX = {
    "id": "jp-donki-kitty-ringbox-cake",
    "date": "2026-12-19",
    "date_label": "발매 중 · 돈키호테 한정",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "ゆめきゅんリングBOX 쇼트케이크 디자인 (돈키호테·아피타·피아고 한정)",
    "subtitle": "케이크 박스 케이스에 마스코트링 · 1,320엔 · 전 6종 랜덤 (헬로키티 포함)",
    "image": "./assets/items/jp-donki-kitty-ringbox-cake.jpg?v=2026121901",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "돈키호테 계열점 · 아피타 · 피아고",
    "price": "1,320엔",
    "icon": "🍰",
    "link": "https://www.sanrio.co.jp/news/goods/mx-donki-ring-20261218/",
    "link_label": "산리오 공식 발매 안내",
    "affiliate_links": {},
    "tags": ["일본", "돈키호테", "한정", "링박스", "블라인드", "쇼트케이크"],
    "sale_method": "현장 판매",
    "sale_note": "전국 돈키호테 계열점·아피타·피아고 한정 · 블라인드 패키지(랜덤) · 점포별 재고 상이",
    "channel_type": "offline",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "ゆめきゅんリングBOX ショートケーキデザイン (전 6종 랜덤)", "released": "발매 중", "price": "1,320엔", "channel": "돈키호테 계열점 · 아피타 · 피아고"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/mx-donki-ring-20261218/"},
    ],
    "stock_guide": {
        "app": "돈키호테",
        "steps": [
            "전국 돈키호테 계열점 · 아피타 · 피아고에서 판매",
            "블라인드 패키지라 디자인은 고를 수 없음",
            "점포별 재고가 달라 방문 전 확인 권장",
        ],
        "tip": "겨울·크리스마스 시즌에 맞춘 쇼트케이크 디자인 한정 상품입니다. 가격은 공식 발표가(세금 포함)입니다.",
    },
    "specs": [
        ["라인업", "전 6종·랜덤 (헬로키티·마이멜로디·쿠로미·시나모롤·폼폼푸린·포챠코)"],
        ["구성", "선물 상자를 이미지한 케이스 + 마스코트링"],
        ["가격", "1,320엔 (세금 포함)"],
        ["판매처", "전국 돈키호테 계열점 · 아피타 · 피아고"],
        ["비고", "블라인드 패키지 — 디자인 선택 불가"],
    ],
    "note": "2026-12-18 산리오 공식 발매 안내(日)에서 확인했습니다. 돈키호테 계열점·아피타·피아고 한정 상품으로, 국내 판매 여부는 확인되지 않았습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "패션·소품"],
    "dm_keyword": "돈키키티링",
    "direct_url": "https://todaykitty.kr/#jp-donki-kitty-ringbox-cake",
}

JP_DONKI_TRAVEL = {
    "id": "jp-donki-kitty-travel-items",
    "date": "2026-12-19",
    "date_label": "12.20~ 순차 발매",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오캐릭터즈 트래블 아이템 3종 (돈키호테 한정)",
    "subtitle": "12.20 발매 · 헬로키티 등 5캐릭터 · 수하물 커버·네임태그·3WAY 담요",
    "image": "./assets/items/jp-donki-kitty-travel-items.jpg?v=2026121901",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "돈키호테 (전국 취급 점포)",
    "price": "1,099~3,959엔",
    "icon": "🧳",
    "link": "https://www.sanrio.co.jp/news/goods/mx-donki-travel-items-20261217/",
    "link_label": "산리오 공식 발매 안내",
    "affiliate_links": {},
    "tags": ["일본", "돈키호테", "한정", "여행", "캐리어", "12월 20일"],
    "sale_method": "현장 판매",
    "sale_note": "전국 돈키호테 취급 점포 · 12/20(일)부터 순차 발매 (지역·점포별 입고 시기 상이)",
    "channel_type": "offline",
    "dday": {"type": "upcoming", "from": "2026-12-20"},
    "price_table": [
        {"name": "スーツケースカバー (전 5종)", "released": "12.20~", "price": "각 3,959엔", "channel": "돈키호테"},
        {"name": "リフレクターネームタグ (전 5종)", "released": "12.20~", "price": "각 1,099엔", "channel": "돈키호테"},
        {"name": "3WAYブランケット (전 5종)", "released": "12.20~", "price": "각 2,199엔", "channel": "돈키호테"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.17)", "url": "https://www.sanrio.co.jp/news/goods/mx-donki-travel-items-20261217/"},
    ],
    "stock_guide": {
        "app": "돈키호테",
        "steps": [
            "12/20(일)부터 전국 돈키호테 취급 점포에서 순차 발매",
            "지역·점포별 입고 시기가 달라 취급 여부를 먼저 확인",
            "담요는 펼치면 담요, 버튼을 잠그면 어깨걸이, 구겨 넣으면 쿠션으로 쓰는 3WAY",
        ],
        "tip": "가격은 공식 발표가(세금 포함)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.20(일)부터 순차 (지역·점포별 상이)"],
        ["캐릭터", "헬로키티·시나모롤·포챠코·마이멜로디·쿠로미 (5종)"],
        ["구성", "수하물 커버 3,959엔 · 반사 네임태그 1,099엔 · 3WAY 담요 2,199엔"],
        ["판매처", "전국 돈키호테 취급 점포"],
        ["비고", "점포별 취급 여부·입고 시기 상이"],
    ],
    "note": "2026-12-17 산리오 공식 발매 안내(日)에서 확인했습니다. 돈키호테 한정 트래블 라인으로, 국내 판매 여부는 확인되지 않았습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["여행·테마파크", "패션·소품"],
    "dm_keyword": "돈키키티여행",
    "direct_url": "https://todaykitty.kr/#jp-donki-kitty-travel-items",
}

JP_BALLCHAIN = {
    "id": "jp-ballchain-70s-kitty",
    "date": "2026-12-19",
    "date_label": "12.19 발매",
    "badge": "일본 신상",
    "category": "글로벌",
    "title": "Ball&Chain 70s HELLO KITTY 컬렉션 (백·포치·라운드 포치)",
    "subtitle": "12.19 발매 · 클래식 키티 자수 · 골드·실버 메탈릭 / 레드·아이보리",
    "image": "./assets/items/jp-ballchain-70s-kitty.jpg?v=2026121901",
    "imageCredit": "Ball&Chain KOBE (SANRIO CO., LTD. APPROVAL NO. L662336)",
    "store": "Ball&Chain KOBE 공식 온라인 · 고베점",
    "price": "4,950~7,150엔",
    "icon": "👜",
    "link": "https://www.ball-chain-kobe.com/blogs/news/%F0%9F%8E%80-12-19%E7%99%BA%E5%A3%B2-hello-kitty%E6%96%B0%E4%BD%9C%E3%82%B3%E3%83%AC%E3%82%AF%E3%82%B7%E3%83%A7%E3%83%B3%E7%99%BB%E5%A0%B4",
    "link_label": "Ball&Chain KOBE 공식 발매 안내",
    "affiliate_links": {},
    "tags": ["일본", "가방", "파우치", "자수", "콜라보", "12월 19일"],
    "sale_method": "온라인 판매",
    "sale_note": "Ball&Chain KOBE 공식 온라인스토어 · 고베점 · 12/19(토) 발매",
    "channel_type": "both",
    "dday": {"type": "ongoing", "from": "2026-12-19"},
    "price_table": [
        {"name": "バッグ Mサイズ (GOLD·SILVER)", "released": "12.19", "price": "7,150엔", "channel": "공식 온라인스토어"},
        {"name": "ポーチ (GOLD·SILVER)", "released": "12.19", "price": "5,830엔", "channel": "공식 온라인스토어"},
        {"name": "ラウンドポーチ (GOLD·SILVER)", "released": "12.19", "price": "5,500엔", "channel": "공식 온라인스토어"},
        {"name": "ラウンドポーチ (IVORY·RED)", "released": "12.19", "price": "4,950엔", "channel": "공식 온라인스토어"},
    ],
    "channels": [
        {"label": "Ball&Chain KOBE 공식 발매 안내 (2026.12.18)", "url": "https://www.ball-chain-kobe.com/blogs/news/%F0%9F%8E%80-12-19%E7%99%BA%E5%A3%B2-hello-kitty%E6%96%B0%E4%BD%9C%E3%82%B3%E3%83%AC%E3%82%AF%E3%82%B7%E3%83%A7%E3%83%B3%E7%99%BB%E5%A0%B4"},
        {"label": "상품 페이지 — バッグ M GOLD (372029)", "url": "https://www.ball-chain-kobe.com/products/sanrio-70s-kitty%E3%82%AD%E3%83%86%E3%82%A3-m-18gold-372029"},
    ],
    "stock_guide": {
        "app": "Ball&Chain KOBE 온라인스토어",
        "steps": [
            "12/19(토)부터 공식 온라인스토어와 고베점에서 발매",
            "백·포치는 골드/실버 2색, 라운드 포치는 골드·실버·레드·아이보리 4색",
            "스트랩(2,970엔·2,200엔)과 키스트랩(990엔)은 별매",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.19(토)"],
        ["라인업", "M 사이즈 백 7,150엔 · 포치 5,830엔 · 라운드 포치 5,500엔 · 자수 라운드 포치 4,950엔"],
        ["색상", "골드·실버(백·포치·라운드 포치) / 아이보리·레드(라운드 포치)"],
        ["크기", "라운드 포치 지름 약 11cm"],
        ["별매", "스트랩 2,970엔·2,200엔 · 키스트랩 990엔"],
    ],
    "note": "2026-12-18 Ball&Chain KOBE 공식 발매 안내에서 확인했습니다. 클래식한 70s 헬로키티를 자수로 표현한 신작 컬렉션으로, 라운드 포치가 새로 들어왔습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "볼앤체인키티",
    "direct_url": "https://todaykitty.kr/#jp-ballchain-70s-kitty",
}

NEW_ITEMS = [
    # 최종 순서(위에서부터): 무신사 → 오늘의집 3종 → 산리오 3종 → Ball&Chain
    MUSINSA_CAMPING_KEYRING,
    OHOU_PACKAGE_CHARM,
    OHOU_2027_PLANNER,
    OHOU_FLUFFY_POUCH,
    JP_CVS_OMAMORI,
    JP_DONKI_RINGBOX,
    JP_DONKI_TRAVEL,
    JP_BALLCHAIN,
]


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}
    kws = {it.get("dm_keyword") for it in items if it.get("dm_keyword")}

    for new in NEW_ITEMS:
        if new["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % new["id"])
        if new.get("dm_keyword") in kws:
            raise SystemExit("[x] 이미 있는 dm_keyword: %s" % new.get("dm_keyword"))
        img = ROOT / new["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        ids.add(new["id"])
        kws.add(new.get("dm_keyword"))

    for new in reversed(NEW_ITEMS):
        items.insert(0, new)

    data["updated"] = "2026-12-19"
    data["notice"] = "가격·재고·행사 기간은 2026-12-19 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
