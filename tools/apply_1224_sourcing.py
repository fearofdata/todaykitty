#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 10:05 '타 채널 일일 소싱' — 신규 8건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 채널(신세계쇼핑 주얼리 3종·카카오톡 선물하기 1종)은 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표(산리오 뉴스·인사이드 보도) 4종은 공식 발표 고정가(엔화)만 옮겼다.

1) jp-shimamura-honda-jacket-2026 — 시마무라파크 산리오×HONDA 자켓 (헬로키티·쿠로미, 12.26 15:00 · 각 10,670엔 · 프리미엄)
2) jp-lolita-mascot-collection-2026 — 산리오 캐릭터즈 로리타 마스코트 컬렉션 (12.23 발매 · 전 8종 · 각 2,530엔)
3) jp-candy-pouch-silicone-2026 — 산리오 캐릭터즈 실리콘 캔디 포치 (12.23 발매 · 전 3종 · 각 2,200엔)
4) jp-takaratomy-placomic-sanrio-2026 — 타카라토미 플라코믹 산리오 캐릭터즈 (12.26 발매 · 전 4종 · 각 1,628엔)
5) kr-jewelry-nabi-silver-earrings-kitty — 산리오 헬로키티주얼리 나비컬렉션 실버 원터치 귀걸이 HLSE330 (프리미엄)
6) kr-jewelry-luckyclover-ruby-ring-set-kitty — 산리오 헬로키티주얼리 럭키클로버컬렉션 실버 루비 원석 반지 2종세트 HLSR353PR (프리미엄)
7) kr-jewelry-ribbon-heart-silver-necklace-kitty — 산리오 헬로키티주얼리 리본컬렉션 하트 실버 목걸이 HLSN328P (프리미엄)
8) kk-booie-magnetic-powerbank-kitty — 부이(BOOIE) 마그네틱 보조배터리 헬로키티 에디션 (레드·핑크)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-24"
IMG_VER = "2026122401"

HONDA = {
    "id": "jp-shimamura-honda-jacket-2026",
    "date": DATE,
    "date_label": "12.26 15:00 발매 · 시마무라파크 온라인",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "시마무라파크 산리오×HONDA 자켓 (HONDA×HELLO KITTY·HONDA×KUROMI)",
    "subtitle": "12.26 15:00 온라인 발매 · HONDA×HELLO KITTY(핑크)·HONDA×KUROMI(레드) · M/L/LL · 각 10,670엔",
    "image": f"./assets/items/jp-shimamura-honda-jacket-2026.jpg?v={IMG_VER}",
    "imageCredit": "しまむら (SHIMAMURA) / © SANRIO · © HONDA",
    "store": "시마무라파크 (온라인스토어) · 일본",
    "price": "각 10,670엔",
    "icon": "🧥",
    "link": "https://www.inside-games.jp/article/2026/12/23/193228.html",
    "link_label": "발매 보도 (인사이드 12.23)",
    "affiliate_links": {},
    "tags": ["일본", "시마무라", "しまむら", "시마무라파크", "HONDA", "혼다", "자켓", "블루종", "산리오", "컬래버", "프리미엄"],
    "sale_method": "온라인 판매",
    "sale_note": "2026-12-26(토) 15:00 시마무라파크 온라인스토어 발매 · MEN'S 자켓 M/L/LL · 헬로키티(핑크)·쿠로미(레드)",
    "channel_type": "online",
    "dday": {"type": "upcoming", "from": "2026-12-26", "label": "발매"},
    "price_table": [
        {"name": "HONDA×HELLO KITTY 자켓 (핑크) M/L/LL", "released": "12.26", "price": "각 10,670엔", "channel": "시마무라파크"},
        {"name": "HONDA×KUROMI 자켓 (레드) M/L/LL", "released": "12.26", "price": "각 10,670엔", "channel": "시마무라파크"},
    ],
    "channels": [
        {"label": "발매 보도 (인사이드 12.23)", "url": "https://www.inside-games.jp/article/2026/12/23/193228.html"},
    ],
    "stock_guide": {
        "app": "시마무라파크 (일본)",
        "steps": [
            "12.26(토) 15:00부터 시마무라파크(온라인스토어)에서 판매",
            "HONDA×HELLO KITTY(핑크)와 HONDA×KUROMI(레드) 두 가지 · 사이즈 M/L/LL",
            "상세 공지는 시마무라 공식 X(구 트위터)에서 확인",
        ],
        "tip": "2026-12-23 인사이드 보도에서 확인한 상품입니다. 가격은 세금 포함 엔화 표시가(본체 9,700엔 → 세금 포함 10,670엔)입니다.",
    },
    "specs": [
        ["발매", "2026-12-26(토) 15:00 · 시마무라파크(온라인스토어)"],
        ["브랜드", "산리오 × HONDA (しまむら) — HAPIDANBUI"],
        ["라인업", "HONDA×HELLO KITTY(핑크) · HONDA×KUROMI(레드)"],
        ["사이즈", "M / L / LL"],
        ["품번", "HELLO KITTY M 236-0179 · L 236-0190 · LL 236-0192 / KUROMI M 236-0195 · L 236-0196 · LL 236-0197"],
        ["가격", "각 10,670엔 (세금 포함 · 본체 9,700엔)"],
        ["판매처", "시마무라파크 온라인스토어 (일본)"],
    ],
    "note": "2026-12-23 인사이드 보도(12.23 16:30)에서 확인했습니다. 시마무라가 HONDA와 산리오캐릭터즈의 협업 재킷을 12.26(토) 15:00 시마무라파크(온라인스토어)에서 발매합니다. 헬로키티(핑크)와 쿠로미(레드) 2종이며 M/L/LL 사이즈로 나옵니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "혼다자켓키티",
    "direct_url": "https://todaykitty.kr/#jp-shimamura-honda-jacket-2026",
}

LOLITA = {
    "id": "jp-lolita-mascot-collection-2026",
    "date": DATE,
    "date_label": "12.23 발매 · 나카지마 마켓·전국 팬시샵",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오 캐릭터즈 로리타 마스코트 컬렉션 (헬로키티·마이멜로디 등 전 8종)",
    "subtitle": "12.23 발매 · 리본·프릴 로리타 드레스 · 헬로키티 2종·마이멜로디 2종·마이스위트피아노 2종·슈가바니즈 2종 · 각 2,530엔",
    "image": f"./assets/items/jp-lolita-mascot-collection-2026.jpg?v={IMG_VER}",
    "imageCredit": "산리오 (SANRIO) / ナカジマコーポレーション",
    "store": "전국 팬시샵 · 나카지마 마켓 · 일부 산리오숍 (일본)",
    "price": "각 2,530엔",
    "icon": "🎀",
    "link": "https://www.sanrio.co.jp/news/goods/mx-nakajima-market-20261223/",
    "link_label": "산리오 공식 안내 (12.23)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "로리타", "마스코트", "인형키링", "헬로키티", "마이멜로디", "프릴", "컬래버"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-23 발매 · 전국 팬시샵·나카지마 마켓 · 일부 산리오숍·백화점 코너는 2027년 1월 이후 순차 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "로리타 마스코트 컬렉션 (헬로키티·마이멜로디·마이스위트피아노·슈가바니즈 전 8종)", "released": "12.23", "price": "각 2,530엔", "channel": "나카지마 마켓·전국 팬시샵"},
    ],
    "channels": [
        {"label": "산리오 공식 안내 (12.23)", "url": "https://www.sanrio.co.jp/news/goods/mx-nakajima-market-20261223/"},
    ],
    "stock_guide": {
        "app": "나카지마 마켓 (일본)",
        "steps": [
            "전국 팬시샵 또는 통신판매 '나카지마 마켓'에서 판매 중",
            "헬로키티 2종·마이멜로디 2종·마이스위트피아노 2종·슈가바니즈(시로우사·쿠로우사) 전 8종",
            "일부 산리오숍·백화점 산리오 코너는 2027년 1월 이후 순차 발매",
        ],
        "tip": "2026-12-23 산리오 공식 안내에서 확인한 상품입니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["발매", "2026-12-23 발매 중 · 일부 산리오숍은 2027년 1월 이후 순차"],
        ["브랜드", "산리오캐릭터즈 × 나카지마코퍼레이션"],
        ["라인업", "전 8종 — 헬로키티 2종 · 마이멜로디 2종 · 마이스위트피아노 2종 · 슈가바니즈 2종"],
        ["가격", "각 2,530엔 (세금 포함)"],
        ["판매처", "전국 팬시샵, 나카지마 마켓, 일부 산리오숍·백화점 산리오 코너"],
    ],
    "note": "2026-12-23 산리오 공식 안내에서 확인했습니다. 리본과 프릴을 잔뜩 달아 로리타 드레스를 입힌 마스코트 컬렉션으로, 헬로키티 2종을 포함한 전 8종이 각 2,530엔에 발매됐습니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "로리타마스코트",
    "direct_url": "https://todaykitty.kr/#jp-lolita-mascot-collection-2026",
}

CANDY = {
    "id": "jp-candy-pouch-silicone-2026",
    "date": DATE,
    "date_label": "12.23 발매 · 전국 캐릭터숍·키디랜드",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오 캐릭터즈 실리콘 캔디 포치 (헬로키티·쿠로미·시나모롤)",
    "subtitle": "12.23 발매 · 실리콘 포치 + 딸기맛 캔디 4개입 · 전 3종 · 각 2,200엔",
    "image": f"./assets/items/jp-candy-pouch-silicone-2026.jpg?v={IMG_VER}",
    "imageCredit": "산리오 (SANRIO) / トーマントイズ",
    "store": "전국 캐릭터숍 · 일부 키디랜드 (일본)",
    "price": "각 2,200엔",
    "icon": "🍬",
    "link": "https://www.sanrio.co.jp/news/goods/mx-tomantoys-candypouch-20261223/",
    "link_label": "산리오 공식 안내 (12.23)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "캔디포치", "실리콘", "파우치", "헬로키티", "키디랜드"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-23 발매 · 전국 캐릭터숍·일부 키디랜드 등 · 포치 안에 딸기맛 캔디 4개입",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "캔디 포치 (헬로키티·쿠로미·시나모롤 전 3종)", "released": "12.23", "price": "각 2,200엔", "channel": "전국 캐릭터숍·키디랜드"},
    ],
    "channels": [
        {"label": "산리오 공식 안내 (12.23)", "url": "https://www.sanrio.co.jp/news/goods/mx-tomantoys-candypouch-20261223/"},
    ],
    "stock_guide": {
        "app": "전국 캐릭터숍 (일본)",
        "steps": [
            "전국 캐릭터숍·일부 키디랜드 등에서 판매 중",
            "헬로키티·쿠로미·시나모롤 전 3종 · 포치 안에 딸기맛 캔디 4개입",
            "캔디를 먹은 뒤에도 실리콘 포치로 계속 사용 가능",
        ],
        "tip": "2026-12-23 산리오 공식 안내에서 확인한 상품입니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["발매", "2026-12-23 발매 중"],
        ["브랜드", "산리오캐릭터즈 × 토마토이즈 (トーマントイズ)"],
        ["라인업", "전 3종 — 헬로키티 · 쿠로미 · 시나모롤"],
        ["구성", "실리콘 포치 + 딸기맛 캔디 4개입"],
        ["가격", "각 2,200엔 (세금 포함)"],
        ["판매처", "전국 캐릭터숍, 일부 키디랜드"],
    ],
    "note": "2026-12-23 산리오 공식 안내에서 확인했습니다. 실리콘 소재 포치 안에 딸기맛 캔디가 4개 들어 있어 선물용으로 좋은 아이템입니다. 헬로키티·쿠로미·시나모롤 3종이며 각 2,200엔입니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "캔디포치키티",
    "direct_url": "https://todaykitty.kr/#jp-candy-pouch-silicone-2026",
}

PLACOMIC = {
    "id": "jp-takaratomy-placomic-sanrio-2026",
    "date": DATE,
    "date_label": "12.26 발매 · 타카라토미몰 예약 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "타카라토미 플라코믹 산리오 캐릭터즈 (헬로키티·시나모롤·쿠로미·폼폼푸린 전 4종)",
    "subtitle": "12.26 발매 · 플라모델 런너를 만화 칸처럼 만든 플라코믹 · 각 1,628엔 · 타카라토미몰 예약 접수 중",
    "image": f"./assets/items/jp-takaratomy-placomic-sanrio-2026.jpg?v={IMG_VER}",
    "imageCredit": "TOMY / © SANRIO",
    "store": "전국 완구점 · 백화점·량판점 완구 코너 · 타카라토미몰 (일본)",
    "price": "각 1,628엔",
    "icon": "🧩",
    "link": "https://www.sanrio.co.jp/news/goods/mx-takaratomy-placomic-20261223/",
    "link_label": "산리오 공식 안내 (12.23)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "타카라토미", "플라코믹", "플라모델", "헬로키티", "완구"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-26(토) 발매 · 타카라토미 공식 온라인숍 '타카라토미몰' 예약 접수 중",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-26", "label": "발매"},
    "price_table": [
        {"name": "플라코믹 산리오캐릭터즈 (헬로키티·시나모롤·쿠로미·폼폼푸린)", "released": "12.26", "price": "각 1,628엔", "channel": "타카라토미몰·전국 완구점"},
    ],
    "channels": [
        {"label": "산리오 공식 안내 (12.23)", "url": "https://www.sanrio.co.jp/news/goods/mx-takaratomy-placomic-20261223/"},
    ],
    "stock_guide": {
        "app": "타카라토미몰 (일본)",
        "steps": [
            "타카라토미 공식 온라인숍 '타카라토미몰'에서 예약 접수 중",
            "12.26(토)부터 전국 완구점·백화점·량판점 완구 코너에서도 판매",
            "파츠가 런너에 붙은 상태로 들어 있어 직접 잘라 사용 · 볼체인 2개 포함",
        ],
        "tip": "2026-12-23 산리오 공식 안내에서 확인한 상품입니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["발매", "2026-12-26(토) · 타카라토미몰 예약 접수 중"],
        ["브랜드", "타카라토미 (TAKARA TOMY) × 산리오캐릭터즈"],
        ["라인업", "전 4종 — 헬로키티 · 시나모롤 · 쿠로미 · 폼폼푸린"],
        ["크기", "패키지 128×182×15mm · 본체 114×145×3mm"],
        ["가격", "각 1,628엔 (세금 포함)"],
        ["판매처", "전국 완구점, 백화점·량판점 완구 코너, 타카라토미몰"],
    ],
    "note": "2026-12-23 산리오 공식 안내에서 확인했습니다. 플라모델 런너를 만화 칸처럼 보이게 만든 새 시리즈 '플라코믹'에 산리오캐릭터즈가 나옵니다. 책이나 데스크에 세워 두거나, 잘라낸 참을 가방에 달 수도 있습니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "플라코믹키티",
    "direct_url": "https://todaykitty.kr/#jp-takaratomy-placomic-sanrio-2026",
}

NABI_EAR = {
    "id": "kr-jewelry-nabi-silver-earrings-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.24 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 나비컬렉션 실버 원터치 귀걸이 HLSE330",
    "subtitle": "10만 원대 프리미엄 925 실버(핑크 도금) 원터치 귀걸이 · 헬로키티 나비 포인트 · 메인 9×12mm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-nabi-silver-earrings-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "💠",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003500693",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "귀걸이", "원터치귀걸이", "925실버", "프리미엄", "쥬얼리", "나비"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(핑크특수도금)·C.Z · 품번 HLSE330",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003500693"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 나비 원터치 귀걸이' 또는 품번 HLSE330 검색",
            "925 실버(핑크특수도금) · 메인 9×12mm · 원터치 타입",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "귀걸이 (원터치)"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 Silver(핑크특수도금), C.Z(화이트) / SILVER(92.5%)"],
        ["치수", "메인 9×12mm"],
        ["품번", "HLSE330"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-24 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 나비컬렉션의 925 실버 원터치 귀걸이로, 헬로키티와 나비 포인트가 들어간 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티나비귀걸이",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-nabi-silver-earrings-kitty",
}

RUBY_RING = {
    "id": "kr-jewelry-luckyclover-ruby-ring-set-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.24 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 럭키클로버컬렉션 실버 루비 원석 반지 2종세트 HLSR353PR",
    "subtitle": "10만 원대 프리미엄 925 실버(핑크 도금) 랩그로운 루비 반지 2종세트 · 키티 4.7mm·클로버 5.1mm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-luckyclover-ruby-ring-set-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "💍",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003503326",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "반지", "세트", "루비", "럭키클로버", "925실버", "프리미엄", "쥬얼리"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(핑크특수도금)·C.Z·랩그로운 루비 · 품번 HLSR353PR",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003503326"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 럭키클로버 반지' 또는 품번 HLSR353PR 검색",
            "키티 반지 + 클로버 반지 2종세트 · 925 실버(핑크특수도금) · 랩그로운 루비",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "반지 2종세트"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 Silver(핑크특수도금), C.Z(화이트), 랩그로운루비"],
        ["치수", "키티 4.7mm 밴드 1.4mm · 클로버 5.1mm 밴드 1.3mm"],
        ["품번", "HLSR353PR"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-24 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 럭키클로버컬렉션의 925 실버 루비 원석 반지 2종세트로, 키티 반지와 클로버 반지를 함께 끼는 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티루비반지",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-luckyclover-ruby-ring-set-kitty",
}

RIBBON_NECKLACE = {
    "id": "kr-jewelry-ribbon-heart-silver-necklace-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.24 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 리본컬렉션 하트 실버 목걸이 HLSN328P",
    "subtitle": "10만 원대 프리미엄 925 실버(핑크 도금) 하트 펜던트 목걸이 · 헬로키티 리본 포인트 · 메인 16.3×9.6mm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-ribbon-heart-silver-necklace-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "💗",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003502284",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "목걸이", "하트", "리본", "925실버", "프리미엄", "쥬얼리"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(핑크특수도금)·C.Z · 품번 HLSN328P",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003502284"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 리본 하트 목걸이' 또는 품번 HLSN328P 검색",
            "925 실버(핑크특수도금) · 메인 16.3×9.6mm · 총장 42cm",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "목걸이"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925실버(핑크특수도금) / C.Z(화이트)"],
        ["치수", "메인 16.3×9.6mm · 총장 42cm(39cm에 O고리)"],
        ["품번", "HLSN328P"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-24 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 리본컬렉션의 하트 펜던트 925 실버 목걸이(핑크특수도금)로, 헬로키티 리본 포인트가 들어간 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티리본하트목걸이",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-ribbon-heart-silver-necklace-kitty",
}

BOOIE = {
    "id": "kk-booie-magnetic-powerbank-kitty",
    "date": DATE,
    "date_label": "12.18~ 예약 판매 · 카카오 선물하기",
    "badge": "국내 신상",
    "category": "굿즈",
    "title": "부이(BOOIE) 마그네틱 보조배터리 헬로키티 에디션 (레드·핑크)",
    "subtitle": "헬로키티 얼굴형 맥세이프 보조배터리 · 레드(기본)·핑크(윙크) 2종 · 카카오톡 선물하기 예약 판매 · 1월 11일 출고",
    "image": f"./assets/items/kk-booie-magnetic-powerbank-kitty.jpg?v={IMG_VER}",
    "imageCredit": "BOOIE (부이) / 카카오톡 선물하기",
    "store": "카카오톡 선물하기 · 부이 공식몰",
    "price": "판매처 확인",
    "icon": "🔋",
    "link": "https://gift.kakao.com/product/14729060",
    "link_label": "카카오톡 선물하기 상품 페이지",
    "affiliate_links": {},
    "tags": ["부이", "BOOIE", "보조배터리", "맥세이프", "무선충전", "헬로키티", "카카오선물하기"],
    "sale_method": "온라인 판매",
    "sale_note": "카카오톡 선물하기 예약 판매 · 2027-01-11 출고 예정 · 12/18~25 구매 시 흔드는 붕어빵 핫팩 10매 증정",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "카카오톡 선물하기 상품 페이지", "url": "https://gift.kakao.com/product/14729060"},
    ],
    "stock_guide": {
        "app": "카카오톡 선물하기",
        "steps": [
            "카카오톡 선물하기에서 '부이 마그네틱 보조배터리 헬로키티 에디션' 검색",
            "헬로키티 얼굴형 본체 + 입체 빨간 리본 · 레드(기본)·핑크(윙크) 두 가지",
            "예약 판매로 2027-01-11부터 순차 출고 · 가격·재고는 선물하기에서 확인",
        ],
        "tip": "가격은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "맥세이프 무선 보조배터리"],
        ["브랜드", "부이 (BOOIE) × 헬로키티"],
        ["디자인", "레드(기본 얼굴) · 핑크(윙크) 2종"],
        ["특징", "헬로키티 얼굴형 바디 + 입체 리본 · 무선 이어폰 케이스·Apple Watch 충전 지원(보도 기준)"],
        ["출고", "2027-01-11부터 순차 출고 (예약 판매)"],
        ["판매처", "카카오톡 선물하기, 부이 공식몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-24 카카오톡 선물하기 상품 페이지에서 확인했습니다. 부이(BOOIE)가 헬로키티와 함께 낸 맥세이프 보조배터리로, 빨간 리본이 달린 헬로키티 얼굴 모양입니다. 레드(기본 얼굴)와 핑크(윙크) 두 가지이며 예약 판매 후 2027-01-11부터 출고됩니다. 가격·재고는 판매처에서 확인하세요.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "부이보조배터리",
    "direct_url": "https://todaykitty.kr/#kk-booie-magnetic-powerbank-kitty",
}

NEW_ITEMS = [
    HONDA,
    LOLITA,
    CANDY,
    PLACOMIC,
    NABI_EAR,
    RUBY_RING,
    RIBBON_NECKLACE,
    BOOIE,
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

    data["updated"] = DATE
    data["notice"] = "가격·재고·행사 기간은 2026-12-24 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
