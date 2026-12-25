#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-25 10:05 '타 채널 일일 소싱' — 신규 7건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 채널(신세계쇼핑 주얼리 5종)은 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표·보도(야마토운수·스케이터) 2종은 공식 발표 고정가(엔화)만 옮긴다.

1) jp-yamato-kitty-collab-2026 — 야마토운수 × 헬로키티 콜라보 신작 5아이템 7종 (12.24 판매 시작 · 1.14~ 발송)
2) jp-skater-choigosim-lunch-kitty-2026 — 최고심(チェゴシム) × 산리오 캐릭터즈 런치·테이블 굿즈 5종 (12.24 발매)
3) kr-jewelry-nabi-silver-open-ring-kitty — 산리오 헬로키티주얼리 나비컬렉션 실버 오픈 반지 HLSR330
4) kr-jewelry-heart-silver-ring-earrings-kitty — 산리오 헬로키티주얼리 하트컬렉션 원터치 링귀걸이 (화이트) HLSE294-W
5) kr-jewelry-moving-silver-necklace-kitty — 산리오 헬로키티주얼리 무빙컬렉션 실버 목걸이 (화이트) HLSN385-W (20만 원대)
6) kr-jewelry-gemstone-shell-bracelet-kitty — 산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 팔찌 HLSBR415PPWR
7) kr-jewelry-signature-silver-necklace-kitty — 산리오 헬로키티주얼리 시그니처 실버 목걸이 (S사이즈) HLSN179-W
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-25"
IMG_VER = "2026122501"

YAMATO = {
    "id": "jp-yamato-kitty-collab-2026",
    "date": DATE,
    "date_label": "12.24 판매 시작 · 1.14~ 순차 발송",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "야마토운수 × 헬로키티 콜라보 신작 (에코백·와펜·테이프·골프 드라이버 커버 5아이템 7종)",
    "subtitle": "12.24 판매 시작 · 헬로키티와 검은고양이(쿠로네코)의 택배 콜라보 마지막 라인 · 660~5,390엔 · Yahoo!숍 예약 판매",
    "image": f"./assets/items/jp-yamato-kitty-collab-2026.jpg?v={IMG_VER}",
    "imageCredit": "ヤマト運輸 (Yamato Transport) / © 2026 SANRIO CO., LTD. APPROVAL NO. L670213",
    "store": "야마토운수 Yahoo!점 (일본)",
    "price": "660~5,390엔",
    "icon": "📦",
    "link": "https://www.kuronekoyamato.co.jp/ytc/info/info_261224_1.html",
    "link_label": "야마토운수 공식 안내 (12.24)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "야마토운수", "クロネコヤマト", "콜라보", "에코백", "골프", "테이프", "굿즈"],
    "sale_method": "온라인 판매",
    "sale_note": "2026-12-24(목) 판매 시작 · 야마토운수 Yahoo!점 예약 판매 · 2027-01-14(목) 이후 순차 발송 · 수량 한정",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "에코백 (도트·스티커 2종)", "released": "12.24", "price": "각 1,870엔", "channel": "야마토운수 Yahoo!점"},
        {"name": "와펜 시트 (2종)", "released": "12.24", "price": "각 660엔", "channel": "야마토운수 Yahoo!점"},
        {"name": "마스킹 테이프 (2개 세트)", "released": "12.24", "price": "880엔", "channel": "야마토운수 Yahoo!점"},
        {"name": "포장 테이프", "released": "12.24", "price": "880엔", "channel": "야마토운수 Yahoo!점"},
        {"name": "드라이버 (헤드) 커버", "released": "12.24", "price": "5,390엔", "channel": "야마토운수 Yahoo!점"},
    ],
    "channels": [
        {"label": "야마토운수 공식 안내 (2026.12.24)", "url": "https://www.kuronekoyamato.co.jp/ytc/info/info_261224_1.html"},
        {"label": "판매소식 (인사이드 12.24)", "url": "https://www.inside-games.jp/article/2026/12/24/193274.html"},
    ],
    "stock_guide": {
        "app": "야마토운수 Yahoo!점 (일본)",
        "steps": [
            "야마토운수 Yahoo!점의 헬로키티 콜라보 캠페인 페이지에서 판매",
            "신작 5아이템(에코백·와펜 시트·마스킹 테이프·포장 테이프·드라이버 커버) 7종",
            "2026-12-24 판매 시작 · 2027-01-14 이후 순차 발송 · 수량 한정",
        ],
        "tip": "가격은 야마토운수 공식 안내(세금 포함 엔화)입니다. 예약 상품과 통상 판매 상품은 함께 구매할 수 없습니다.",
    },
    "specs": [
        ["판매 시작", "2026-12-24(목) · 야마토운수 Yahoo!점"],
        ["구성", "신작 5아이템 전 7종 (에코백 2·와펜 시트 2·마스킹 테이프 1·포장 테이프 1·드라이버 커버 1)"],
        ["에코백", "각 1,870엔 · 幅31×高さ55×マチ9cm · 도트/스티커 2종"],
        ["와펜 시트", "각 660엔 · A 지름 6.5cm / B 幅4.5×高さ7cm"],
        ["마스킹 테이프", "880엔 · 2개 세트 · 幅1.5cm×長さ5m"],
        ["포장 테이프", "880엔 · 幅4cm×長さ10m"],
        ["드라이버 커버", "5,390엔 · 幅18×奥行15×高さ27cm · 460cc 대응"],
        ["발송", "2027-01-14(목) 이후 순차 발송"],
        ["판매처", "야마토운수 Yahoo!점 (영업소·집배원 판매 없음)"],
    ],
    "note": "2026-12-24 야마토운수 공식 안내에서 확인했습니다. 2026년 4월부터 이어온 헬로키티 콜라보의 마지막 라인으로, 택배 취급 스티커를 모티프로 한 에코백·와펜·테이프와 골프 드라이버 헤드 커버가 나옵니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "야마토키티",
    "direct_url": "https://todaykitty.kr/#jp-yamato-kitty-collab-2026",
}

SKATER = {
    "id": "jp-skater-choigosim-lunch-kitty-2026",
    "date": DATE,
    "date_label": "12.24 발매 · 스케이터 공식몰·양판점",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "최고심(チェゴシム) × 산리오 캐릭터즈 런치·테이블 굿즈 5종 (우사고심×헬로키티)",
    "subtitle": "12.24 발매 · 최고심 캐릭터와 산리오 7페어 · 보존용기·멜라민 플레이트·아크릴컵·텀블러 5종 · 770~1,320엔",
    "image": f"./assets/items/jp-skater-choigosim-lunch-kitty-2026.jpg?v={IMG_VER}",
    "imageCredit": "CHOIGOSIM / © 2026 SANRIO CO., LTD. APPROVAL NO. L670644",
    "store": "스케이터 공식 온라인숍 · 전국 양판점·전문점·잡화점 (일본)",
    "price": "770~1,320엔",
    "icon": "🍱",
    "link": "https://www.inside-games.jp/article/2026/12/24/193281.html",
    "link_label": "발매 보도 (인사이드 12.24)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "최고심", "チェゴシム", "스케이터", "런치", "테이블", "완구", "컬래버"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-24(목) 발매 · 스케이터 공식 온라인숍, 전국 양판점·전문점·잡화점 등",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "실 박스(シールボックス) 500ml (2개입)", "released": "12.24", "price": "1,320엔", "channel": "스케이터·양판점"},
        {"name": "조인트식 얇은 보존용기 3P 세트", "released": "12.24", "price": "1,320엔", "channel": "스케이터·양판점"},
        {"name": "얇은 멜라민 플레이트", "released": "12.24", "price": "770엔", "channel": "스케이터·양판점"},
        {"name": "아크릴 컵", "released": "12.24", "price": "880엔", "channel": "스케이터·양판점"},
        {"name": "멜라민 텀블러", "released": "12.24", "price": "825엔", "channel": "스케이터·양판점"},
    ],
    "channels": [
        {"label": "발매 보도 (인사이드 12.24)", "url": "https://www.inside-games.jp/article/2026/12/24/193281.html"},
    ],
    "stock_guide": {
        "app": "스케이터 (일본)",
        "steps": [
            "스케이터 공식 온라인숍, 전국 양판점·전문점·잡화점에서 판매",
            "최고심 캐릭터(우사고심·곰고심·고양이고심 등)와 산리오 7페어 디자인",
            "헬로키티는 우사고심 × 헬로키티 페어로 등장",
        ],
        "tip": "가격은 보도에 인용된 공식 표시가(세금 포함 엔화)입니다.",
    },
    "specs": [
        ["발매", "2026-12-24(목) 발매 중"],
        ["브랜드", "스케이터 (SKATER) × 최고심 (チェゴシム) × 산리오캐릭터즈"],
        ["라인업", "5종 — 실 박스(シールボックス) 500ml 2개입 · 조인트식 얇은 보존용기 3P · 얇은 멜라민 플레이트 · 아크릴 컵 · 멜라민 텀블러"],
        ["디자인", "우사고심×헬로키티 외 7페어"],
        ["가격", "770~1,320엔 (세금 포함)"],
        ["판매처", "스케이터 공식 온라인숍, 전국 양판점·전문점·잡화점"],
    ],
    "note": "2026-12-24 인사이드 보도에서 확인했습니다. 한국에서 태어난 최고심 캐릭터와 산리오 캐릭터즈가 식기·보존용기로 만났습니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티"],
    "dm_keyword": "최고심키티",
    "direct_url": "https://todaykitty.kr/#jp-skater-choigosim-lunch-kitty-2026",
}

NABI_RING = {
    "id": "kr-jewelry-nabi-silver-open-ring-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.25 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 나비컬렉션 실버 오픈 반지 HLSR330",
    "subtitle": "10만 원대 프리미엄 925 실버(핑크 도금) 오픈 반지 · 헬로키티 나비 포인트 · 메인 8.4mm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-nabi-silver-open-ring-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "💍",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003503331",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "반지", "오픈반지", "925실버", "프리미엄", "쥬얼리", "나비"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(핑크특수도금)·C.Z · 품번 HLSR330",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003503331"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 나비 오픈 반지' 또는 품번 HLSR330 검색",
            "925 실버(핑크특수도금) · 메인 8.4mm · 밴드 1.6mm 오픈 타입",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "반지 (오픈 반지)"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 Silver(핑크특수도금), C.Z(화이트) / SILVER 92.5%"],
        ["치수", "메인 8.4mm · 밴드 1.6mm"],
        ["품번", "HLSR330"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-25 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 나비컬렉션의 925 실버 오픈 반지로, 헬로키티와 나비 포인트가 들어간 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티오픈반지",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-nabi-silver-open-ring-kitty",
}

HEART_RING_EAR = {
    "id": "kr-jewelry-heart-silver-ring-earrings-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.25 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 하트컬렉션 원터치 링귀걸이 (화이트) HLSE294-W",
    "subtitle": "10만 원대 프리미엄 925 실버(화이트로듐 도금) 원터치 링 귀걸이 · 메인 5.2×12.2mm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-heart-silver-ring-earrings-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "💞",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003500682",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "귀걸이", "링귀걸이", "원터치귀걸이", "하트", "925실버", "프리미엄", "쥬얼리"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(화이트로듐도금)·C.Z · 품번 HLSE294-W",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003500682"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 하트 링귀걸이' 또는 품번 HLSE294-W 검색",
            "925 실버(화이트로듐도금) · 메인 5.2×12.2mm · 원터치 링 타입",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "귀걸이 (원터치 링귀걸이)"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 실버(화이트로듐도금), C.Z"],
        ["치수", "메인 5.2×12.2mm"],
        ["품번", "HLSE294-W"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-25 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 하트컬렉션의 925 실버 원터치 링귀걸이로, 화이트 컬러 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티하트링귀걸이",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-heart-silver-ring-earrings-kitty",
}

MOVING_NECKLACE = {
    "id": "kr-jewelry-moving-silver-necklace-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.25 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 무빙컬렉션 실버 목걸이 (화이트) HLSN385-W",
    "subtitle": "20만 원대 프리미엄 925 실버(화이트골드 도금) 무빙 펜던트 목걸이 · 메인 8.2×11.9mm · 총장 45cm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-moving-silver-necklace-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "💎",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003502062",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "목걸이", "무빙", "925실버", "프리미엄", "쥬얼리", "화이트골드"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(화이트골드특수도금)·C.Z · 품번 HLSN385-W",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003502062"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 무빙 목걸이' 또는 품번 HLSN385-W 검색",
            "925 실버(화이트골드특수도금) · 메인 8.2×11.9mm · 총장 45cm(+보조체인 3cm)",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "목걸이"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 Silver(화이트골드특수도금), C.Z"],
        ["치수", "메인 8.2×11.9mm · 총장 45cm(+보조체인 3cm)"],
        ["품번", "HLSN385-W"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-25 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 무빙컬렉션의 925 실버(화이트골드 도금) 목걸이로, 움직이는 펜던트가 들어간 20만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티무빙목걸이",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-moving-silver-necklace-kitty",
}

GEM_BRACELET = {
    "id": "kr-jewelry-gemstone-shell-bracelet-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.25 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 팔찌 HLSBR415PPWR",
    "subtitle": "10만 원대 프리미엄 925 실버(핑크 도금) 자개·오팔·커닐리언 팔찌 · 꽃·키티·리본 참 · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-gemstone-shell-bracelet-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "🌸",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003502965",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "팔찌", "원석", "자개", "오팔", "925실버", "프리미엄", "쥬얼리"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(핑크특수도금)·핑크오팔·화이트자개·커닐리언 · 품번 HLSBR415PPWR",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003502965"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 원석 화이트자개 팔찌' 또는 품번 HLSBR415PPWR 검색",
            "925 실버(핑크특수도금) · 핑크오팔·화이트자개·커닐리언 · 총장 16.5cm(+보조체인 2cm)",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "팔찌"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 Silver(핑크특수도금), 핑크오팔, 화이트자개, 커닐리언"],
        ["치수", "꽃 8.3×8.1mm · 키티 10.7×9.5mm · 리본 10.6×6.2mm · 총장 16.5cm(+보조체인 2cm)"],
        ["품번", "HLSBR415PPWR"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-25 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 원석컬렉션의 925 실버(핑크 도금) 팔찌로, 꽃·키티·리본 참과 화이트자개·오팔·커닐리언이 들어간 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티자개팔찌",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-gemstone-shell-bracelet-kitty",
}

SIGNATURE_NECKLACE = {
    "id": "kr-jewelry-signature-silver-necklace-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.25 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 시그니처 실버 목걸이 (S사이즈) HLSN179-W",
    "subtitle": "10만 원대 프리미엄 925 실버(로듐) 헬로키티 얼굴 펜던트 목걸이 · 메인 6.3×5.7mm · 총장 42cm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-signature-silver-necklace-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "🔖",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003502342",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "목걸이", "시그니처", "925실버", "프리미엄", "쥬얼리", "로듐"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(로듐)·C.Z · 품번 HLSN179-W · S사이즈",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003502342"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 시그니처 목걸이' 또는 품번 HLSN179-W 검색",
            "925 실버(로듐) · 메인 6.3×5.7mm · 총장 42cm(39cm 영고리) · S사이즈",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "목걸이 (S사이즈)"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 실버(로듐), C.Z"],
        ["치수", "메인 6.3×5.7mm · 총장 42cm(39cm 영고리)"],
        ["품번", "HLSN179-W"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-25 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처컬렉션의 925 실버(로듐) 헬로키티 얼굴 펜던트 목걸이(S사이즈)로, 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티시그니처목걸이",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-signature-silver-necklace-kitty",
}

NEW_ITEMS = [
    YAMATO,
    SKATER,
    NABI_RING,
    HEART_RING_EAR,
    MOVING_NECKLACE,
    GEM_BRACELET,
    SIGNATURE_NECKLACE,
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
    data["notice"] = "가격·재고·행사 기간은 2026-12-25 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
