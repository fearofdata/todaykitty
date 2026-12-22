#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 10:05 '타 채널 일일 소싱' — 신규 9건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 채널(29CM·무신사·토앤토 공식몰) 2건은 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발매 안내(산리오·크레스트브리지·선플레임·모리모토산교·반프레스토·세가·and ST) 7건은
  공식 발표 고정가(엔화)만 옮겼다.

1) cm29-tawntoe-kitty-candy-silver — 토앤토 × 산리오 헬로키티 캔디 SILVER (프리미엄, 10만 원대)
2) cm29-tawntoe-kitty-candy-pink — 토앤토 × 산리오 헬로키티 캔디 PINK (프리미엄)
3) jp-crestbridge-hello-kitty-vol3 — BLACK LABEL CRESTBRIDGE × HELLO KITTY vol.3 (프리미엄, 12.4 발매)
4) jp-sunflame-makika-watch-kitty — 선플레임 蒔華 × 산리오腕時計 (프리미엄, 12.21 판매 시작)
5) jp-morimoto-claw-clip-marble-2026 — 모리모토산교 バンスクリップBIG マーブルシリーズ (12월 하순)
6) jp-bsp-puchikoro-friends-kitty — 반다이 스피리츠 ぷちころフレンズ ~ぎゅーして~ (12.22 등장)
7) jp-sega-yurukawa-kitty-country-festival — 세가 ゆるかわ Lぬいぐるみ 하로키티 (12.18 등장)
8) jp-shimamura-matsuken-socks-kitty — KEN MATSUDAIRA × HELLO KITTY 코라보 소크스 (2027.1.1)
9) jp-adastria-sanrio-9th-kitty — 아다스트리아 산리오캐릭터즈 컬렉션 제9탄 (12.11 발매)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-22"
IMG_VER = "2026122201"

TAWNT_SILVER = {
    "id": "cm29-tawntoe-kitty-candy-silver",
    "date": DATE,
    "date_label": "상시 판매 · 12.22 확인",
    "badge": "프리미엄 컬래버",
    "category": "패션·언더웨어",
    "title": "토앤토 × 산리오 헬로키티 캔디 SILVER (리커버리 샌들)",
    "subtitle": "10만 원대 프리미엄 컬래버 · 버블 스트랩 + 헬로키티 참 · 220~250mm · 29CM·무신사·토앤토 공식몰",
    "image": f"./assets/items/cm29-tawntoe-kitty-candy-silver.jpg?v={IMG_VER}",
    "imageCredit": "토앤토 (TAW&TOE) / 29CM",
    "store": "29CM · 무신사 · 토앤토 공식몰",
    "price": "판매처 확인",
    "icon": "🩴",
    "link": "https://www.29cm.co.kr/products/3981837",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["29CM", "무신사", "토앤토", "TAW&TOE", "헬로키티", "샌들", "슬리퍼", "프리미엄", "컬래버"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM · 무신사 · 토앤토 공식몰 · 무료배송 (제주·도서산간 3,000원 추가) · 컬러 SILVER",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/3981837"},
        {"label": "무신사 상품 페이지", "url": "https://www.musinsa.com/products/6319882"},
        {"label": "토앤토 산리오 컬렉션", "url": "https://www.tawntoe.com/product/list.html?cate_no=123"},
    ],
    "stock_guide": {
        "app": "29CM · 무신사",
        "steps": [
            "29CM 또는 무신사에서 '토앤토 헬로키티 캔디 SILVER'로 검색",
            "220 / 230 / 240 / 250mm 중 사이즈 선택",
            "상품 페이지에서 재고·배송 일정 확인 (3일 이내 배송 시작)",
        ],
        "tip": "2026-12-22 29CM 상품 페이지에서 확인한 상품입니다. 가격·할인은 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["품명", "토앤토(TAW&TOE) 헬로키티 캔디 SILVER"],
        ["브랜드", "토앤토 (TAW&TOE) × 산리오 (SANRIO)"],
        ["분류", "여성신발 > 샌들/슬리퍼"],
        ["소재", "제품 주소재 ZEROVITY BIO"],
        ["색상", "Silver"],
        ["사이즈", "220 ~ 250mm"],
        ["제조자", "㈜TENDERATE"],
        ["제조국", "중국"],
        ["배송", "무료배송 (제주·도서산간 3,000원 추가) · 3일 이내 배송 시작"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-22 29CM 상품 페이지에서 확인했습니다. 토앤토(TAW&TOE) × 산리오 헬로키티 캔디 리커버리 샌들(SILVER)로, 버블 모양 스트랩에 헬로키티 참이 달린 10만 원대 프리미엄 컬래버입니다. 무신사에도 같은 상품이 있습니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "토앤토키티실버",
    "direct_url": "https://todaykitty.kr/#cm29-tawntoe-kitty-candy-silver",
}

TAWNT_PINK = {
    "id": "cm29-tawntoe-kitty-candy-pink",
    "date": DATE,
    "date_label": "상시 판매 · 12.22 확인",
    "badge": "프리미엄 컬래버",
    "category": "패션·언더웨어",
    "title": "토앤토 × 산리오 헬로키티 캔디 PINK (리커버리 샌들)",
    "subtitle": "10만 원대 프리미엄 컬래버 · 버블 스트랩 + 헬로키티 참 · 220~250mm · 29CM·무신사·KREAM",
    "image": f"./assets/items/cm29-tawntoe-kitty-candy-pink.jpg?v={IMG_VER}",
    "imageCredit": "토앤토 (TAW&TOE) / 29CM",
    "store": "29CM · 무신사 · KREAM",
    "price": "판매처 확인",
    "icon": "🩴",
    "link": "https://www.29cm.co.kr/products/3981838",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["29CM", "무신사", "KREAM", "토앤토", "TAW&TOE", "헬로키티", "샌들", "슬리퍼", "프리미엄", "컬래버"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM · 무신사 · KREAM · 무료배송 (29CM 제주·도서산간 3,000원 추가) · 컬러 PINK",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/3981838"},
        {"label": "무신사 상품 페이지", "url": "https://www.musinsa.com/products/6319885"},
        {"label": "KREAM 상품 페이지", "url": "https://kream.co.kr/products/939444"},
        {"label": "토앤토 산리오 컬렉션", "url": "https://www.tawntoe.com/product/list.html?cate_no=123"},
    ],
    "stock_guide": {
        "app": "29CM · 무신사 · KREAM",
        "steps": [
            "29CM 또는 무신사에서 '토앤토 헬로키티 캔디 PINK'로 검색",
            "220 / 230 / 240 / 250mm 중 사이즈 선택",
            "KREAM에서는 리셀·최근 거래가를 참고 (정품 검수 거래)",
        ],
        "tip": "2026-12-22 29CM 상품 페이지에서 확인한 상품입니다. 가격·할인은 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["품명", "토앤토(TAW&TOE) 헬로키티 캔디 PINK"],
        ["브랜드", "토앤토 (TAW&TOE) × 산리오 (SANRIO)"],
        ["분류", "여성신발 > 샌들/슬리퍼"],
        ["소재", "제품 주소재 ZEROVITY BIO"],
        ["색상", "PINK (아이보리·핑크 톤)"],
        ["사이즈", "220 ~ 250mm"],
        ["제조자", "㈜TENDERATE"],
        ["제조국", "중국"],
        ["배송", "무료배송 · 3일 이내 배송 시작"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-22 29CM 상품 페이지에서 확인했습니다. 토앤토(TAW&TOE) × 산리오 헬로키티 캔디 리커버리 샌들(PINK)로, 버블 모양 스트랩에 헬로키티 참이 달린 10만 원대 프리미엄 컬래버입니다. 무신사·KREAM에도 같은 상품이 있습니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "토앤토키티핑크",
    "direct_url": "https://todaykitty.kr/#cm29-tawntoe-kitty-candy-pink",
}

CRESTBRIDGE = {
    "id": "jp-crestbridge-hello-kitty-vol3",
    "date": DATE,
    "date_label": "12.4 발매 · 판매 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "BLACK LABEL CRESTBRIDGE × HELLO KITTY vol.3 (스타디움 재킷·머플러 키티 니트·머플러)",
    "subtitle": "12.4 발매 · 24,200~88,000엔 프리미엄 콜라보 · 체크 키티 와펜 스타디움 재킷 · 체크 머플러니트 · 실루엣 머플러",
    "image": f"./assets/items/jp-crestbridge-hello-kitty-vol3.jpg?v={IMG_VER}",
    "imageCredit": "BLACK LABEL CRESTBRIDGE (산요상회) / 산리오",
    "store": "BLACK LABEL CRESTBRIDGE 일부 매장 · 크레스트브리지 공식 온라인 스토어 (일본)",
    "price": "24,200엔~",
    "icon": "🧥",
    "link": "https://www.crestbridge.jp/blogs/news/bkc-news-261110",
    "link_label": "크레스트브리지 공식 vol.3 안내",
    "affiliate_links": {},
    "tags": ["일본", "크레스트브리지", "BLACK LABEL CRESTBRIDGE", "컬래버", "프리미엄", "스타디움재킷", "머플러", "니트"],
    "sale_method": "온·오프라인",
    "sale_note": "일부 BLACK LABEL CRESTBRIDGE 매장 · 공식 온라인 스토어 12.4 12:00~ · 2026.12.4(금) 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "CB 키티 와펜 스타디움 재킷 (블랙 S~3L)", "released": "12.4", "price": "79,200엔", "channel": "브랜드 매장·공식 온라인"},
        {"name": "CB 체크 머플러 키티 니트 (블랙·베이지 S~LL)", "released": "12.4", "price": "39,600엔", "channel": "브랜드 매장·공식 온라인"},
        {"name": "CB 체크 실루엣 키티 머플러", "released": "12.4", "price": "24,200엔", "channel": "브랜드 매장·공식 온라인"},
        {"name": "[이세탄 신주쿠 한정] CB 키티 태피터 다운 재킷", "released": "12.4", "price": "88,000엔", "channel": "이세탄 신주쿠점"},
    ],
    "channels": [
        {"label": "크레스트브리지 공식 vol.3 안내", "url": "https://www.crestbridge.jp/blogs/news/bkc-news-261110"},
        {"label": "산리오 공식 발매 안내 (2026.11.27)", "url": "https://www.sanrio.co.jp/news/goods/kt-black-label-crestbridge-20261127/"},
    ],
    "stock_guide": {
        "app": "크레스트브리지 공식 온라인 스토어 (일본)",
        "steps": [
            "크레스트브리지 공식 온라인 스토어 또는 BLACK LABEL CRESTBRIDGE 일부 매장에서 'HELLO KITTY' 검색",
            "스타디움 재킷·머플러 니트·머플러 중 선택",
            "이세탄 신주쿠 한정 태피터 다운 재킷은 별도 판매",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.4(금) · 온라인 12:00~"],
        ["브랜드", "BLACK LABEL CRESTBRIDGE (ブラックレーベル・クレストブリッジ) × HELLO KITTY"],
        ["라인업", "CB 키티 와펜 스타디움 재킷 · CB 체크 머플러 키티 니트 · CB 체크 실루엣 키티 머플러"],
        ["가격", "24,200 ~ 88,000엔 (세금 포함)"],
        ["판매처", "일부 BLACK LABEL CRESTBRIDGE 매장, 크레스트브리지 공식 온라인 스토어, 이세탄 신주쿠점(한정)"],
        ["특징", "크레스트브리지 체크와 키티 와펜·실루엣을 결합한 vol.3 겨울 콜라보"],
    ],
    "note": "2026-12-22 크레스트브리지 공식 안내와 산리오 공식 발매 안내(11.27)에서 확인했습니다. BLACK LABEL CRESTBRIDGE × HELLO KITTY vol.3로, 스타디움 재킷 79,200엔·머플러 니트 39,600엔·머플러 24,200엔·이세탄 신주쿠 한정 다운 88,000엔(세금 포함)의 프리미엄 콜라보입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "크레스트브리지키티",
    "direct_url": "https://todaykitty.kr/#jp-crestbridge-hello-kitty-vol3",
}

SUNFLAME = {
    "id": "jp-sunflame-makika-watch-kitty",
    "date": DATE,
    "date_label": "12.21 판매 시작 · 발매 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산・フレイム 蒔華 × 산리오캐릭터즈腕時計 (헬로키티)",
    "subtitle": "12.21 판매 시작 · 蒔絵 시리즈 프리미엄 워치 · 각 46,200엔 · 38mm/32mm 케이스 · 박스 포함",
    "image": f"./assets/items/jp-sunflame-makika-watch-kitty.jpg?v={IMG_VER}",
    "imageCredit": "サン・フレイム (SUN FLAME) / 산리오",
    "store": "SUNFLAME WATCH GALLERY · 가전양판점 · 라쿠텐 · Amazon (일본)",
    "price": "46,200엔",
    "icon": "⌚",
    "link": "https://sunflame-watch-gallery.shop/products/jrdb0003_jrdb0004",
    "link_label": "SUNFLAME WATCH GALLERY 상품 페이지",
    "affiliate_links": {},
    "tags": ["일본", "선플레임", "SUNFLAME", "손목시계", "주얼리", "프리미엄", "컬래버", "마키에"],
    "sale_method": "온·오프라인",
    "sale_note": "SUNFLAME WATCH GALLERY · 가전양판점 · 라쿠텐 · Amazon · 2026.12.21(월) 판매 시작",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "蒔華×산리오캐릭터즈腕時計 (하로키티 · 38mm 케이스)", "released": "12.21", "price": "46,200엔", "channel": "SUNFLAME WATCH GALLERY"},
        {"name": "蒔華×산리오캐릭터즈腕時計 (하로키티 · 32mm 케이스)", "released": "12.21", "price": "46,200엔", "channel": "SUNFLAME WATCH GALLERY"},
    ],
    "channels": [
        {"label": "SUNFLAME WATCH GALLERY 상품 페이지", "url": "https://sunflame-watch-gallery.shop/products/jrdb0003_jrdb0004"},
        {"label": "산리오 공식 안내 (2026.12.21)", "url": "https://www.sanrio.co.jp/news/goods/mx-sunflame-watch-20261221/"},
    ],
    "stock_guide": {
        "app": "SUNFLAME WATCH GALLERY (일본)",
        "steps": [
            "SUNFLAME WATCH GALLERY에서 '蒔華 サンリオ'로 검색",
            "캐릭터(하로키티·시나모롤·쿠로미)와 케이스 크기(38mm·32mm) 선택",
            "가전양판점·라쿠텐·Amazon에서도 판매 (매장별 취급 디자인 상이)",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["판매 시작", "2026.12.21(월)"],
        ["브랜드", "サン・フレイム (SUN FLAME) 蒔華 (MAKIKA) × 산리오캐릭터즈"],
        ["라인업", "하로키티·시나모롤·쿠로미 × 38mm·32mm 케이스"],
        ["케이스", "38mm: 직경 38×두께 7.5mm (밴드 S 150mm / M 165mm) · 32mm: 직경 32×두께 7mm (S 140mm / M 160mm)"],
        ["가격", "각 46,200엔 (세금 포함)"],
        ["특징", "스크린 인쇄 마키에 기법 · 장인이 1개씩 마무리 · 전용 박스 포함"],
        ["판매처", "가전양판점, SUNFLAME WATCH GALLERY, 라쿠텐, Amazon"],
    ],
    "note": "2026-12-22 SUNFLAME WATCH GALLERY 상품 페이지와 산리오 공식 안내(12.21)에서 확인했습니다. 마키에 시리즈 '마키카'와 산리오캐릭터즈의 콜라보 손목시계(하로키티·시나모롤·쿠로미, 38mm·32mm)로 각 46,200엔(세금 포함)의 프리미엄 아이템입니다. 전용 박스가 포함됩니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "마키카워치키티",
    "direct_url": "https://todaykitty.kr/#jp-sunflame-makika-watch-kitty",
}

MORIMOTO_CLIP = {
    "id": "jp-morimoto-claw-clip-marble-2026",
    "date": DATE,
    "date_label": "12월 하순 발매 · 예약 접수 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "모리모토산교 산리오캐릭터즈 バンスクリップBIG マーブルシリーズ (전 8종)",
    "subtitle": "12월 하순 발매 · 마블 패턴 BIG 헤어집게 · 각 1,430엔 · 헬로키티 포함 전 8종 · 온라인 예약 접수 중",
    "image": f"./assets/items/jp-morimoto-claw-clip-marble-2026.jpg?v={IMG_VER}",
    "imageCredit": "森本産業 / 산리오",
    "store": "전국 양판점 · 모리모토산교 온라인숍 (일본)",
    "price": "각 1,430엔",
    "icon": "🎀",
    "link": "https://item.rakuten.co.jp/morimotosangyo/sr9060/",
    "link_label": "라쿠텐 모리모토산교 상품 페이지",
    "affiliate_links": {},
    "tags": ["일본", "모리모토산교", "헤어집게", "머리핀", "산리오", "12월하순"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 양판점 · 모리모토산교 온라인숍(예약 접수 중) · 2026년 12월 하순부터 순차 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "サンリオキャラクターズ バンスクリップBIG マーブルシリーズ (전 8종)", "released": "12월 하순", "price": "각 1,430엔", "channel": "양판점·온라인숍"},
    ],
    "channels": [
        {"label": "라쿠텐 모리모토산교 상품 페이지", "url": "https://item.rakuten.co.jp/morimotosangyo/sr9060/"},
        {"label": "산리오 공식 안내 (2026.12.21)", "url": "https://www.sanrio.co.jp/news/goods/mx-morimoto-claw-clip-20261221/"},
    ],
    "stock_guide": {
        "app": "모리모토산교 온라인숍 (일본)",
        "steps": [
            "모리모토산교 온라인숍 또는 라쿠텐에서 'バンスクリップBIG マーブル' 검색",
            "하로키티·크로미·시나모롤 등 전 8종 중 선택",
            "일반 판매는 12월 하순부터, 온라인숍은 예약 접수 중",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026년 12월 하순부터 순차 (온라인숍 예약 접수 중)"],
        ["브랜드", "森本産業 × 산리오캐릭터즈"],
        ["라인업", "전 8종 (크로미·시나모롤·우사하나·마이스위트피아노·마이멜로디·하로키티·타이니참·슈가바니즈)"],
        ["가격", "각 1,430엔 (세금 포함)"],
        ["특징", "마블 패턴 위에 캐릭터가 누워 있는 BIG 헤어집게 · 가방 참처럼 사용 가능"],
        ["판매처", "전국 양판점, 모리모토산교 온라인숍"],
    ],
    "note": "2026-12-22 산리오 공식 안내(12.21)와 모리모토산교 라쿠텐 상품 페이지에서 확인했습니다. 마블 패턴 BIG 헤어집게 전 8종(하로키티 포함), 각 1,430엔(세금 포함)입니다. 일반 판매는 12월 하순부터이며 온라인숍은 예약 접수 중입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "마블집게키티",
    "direct_url": "https://todaykitty.kr/#jp-morimoto-claw-clip-marble-2026",
}

BSP_PUCHIKORO = {
    "id": "jp-bsp-puchikoro-friends-kitty",
    "date": DATE,
    "date_label": "12.22 등장 · 경품",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오캐릭터즈 ぷちころフレンズ ~ぎゅーして~ (반다이 스피리츠 프라이즈)",
    "subtitle": "12.22 등장 · 미니 피규어 전 4종(헬로키티·시나모롤·폼폼푸린·마이멜로디) · 약 3~4cm · 라바밴드 포함 · 경품",
    "image": f"./assets/items/jp-bsp-puchikoro-friends-kitty.jpg?v={IMG_VER}",
    "imageCredit": "BANDAI SPIRITS (バンプレスト) / 산리오",
    "store": "전국 게임센터 · 온라인 크레인 (일본)",
    "price": "경품",
    "icon": "🧸",
    "link": "https://bsp-prize.jp/item/2837595/",
    "link_label": "반프레스토 공식 상품 페이지",
    "affiliate_links": {},
    "tags": ["일본", "반다이스피리츠", "반프레스토", "프라이즈", "피규어", "산리오", "경품"],
    "sale_method": "게임센터 경품",
    "sale_note": "전국 게임센터 · 온라인 크레인 · 2026-12-22(화)부터 순차 등장",
    "channel_type": "offline",
    "dday": {"type": "ongoing", "from": "2026-12-22"},
    "price_table": [
        {"name": "サンリオキャラクターズ ぷちころフレンズ～ぎゅーして～ (전 4종)", "released": "12.22", "price": "경품", "channel": "게임센터"},
    ],
    "channels": [
        {"label": "반프레스토 공식 상품 페이지", "url": "https://bsp-prize.jp/item/2837595/"},
        {"label": "반다이 스피리츠 상품 페이지", "url": "https://www.bandaispirits.co.jp/products/search/detail.php?grp_id=10000&prd_id=2837595"},
    ],
    "stock_guide": {
        "app": "전국 게임센터 (일본)",
        "steps": [
            "2026-12-22(화)부터 전국 게임센터·온라인 크레인에 순차 등장",
            "하로키티·시나모롤·폼폼푸린·마이멜로디 전 4종 랜덤",
            "약 3~4cm 미니 피규어 · 라바밴드 포함",
        ],
        "tip": "게임센터 경품으로 직접 구매는 불가합니다. 일본 현지 매장·온라인 크레인에서 확인하세요.",
    },
    "specs": [
        ["등장", "2026.12.22(화)부터 순차"],
        ["라인업", "전 4종 (하로키티·시나모롤·폼폼푸린·마이멜로디)"],
        ["사이즈", "약 3cm ~ 약 4cm"],
        ["구성", "미니 피규어 + 라바밴드"],
        ["가격", "경품 (게임센터)"],
        ["제조", "BANDAI SPIRITS (バンプレスト)"],
    ],
    "note": "2026-12-22 반프레스토 공식 상품 페이지에서 확인했습니다. 우는 듯한 눈망울의 '안아줘' 미니 피규어 시리즈로, 하로키티·시나모롤·폼폼푸린·마이멜로디 전 4종, 약 3~4cm, 라바밴드 포함의 게임센터 경품입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "푸치코로키티",
    "direct_url": "https://todaykitty.kr/#jp-bsp-puchikoro-friends-kitty",
}

SEGA_YURUKAWA = {
    "id": "jp-sega-yurukawa-kitty-country-festival",
    "date": DATE,
    "date_label": "12.18 등장 · 경품",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "세가 ゆるかわ Lぬいぐるみ - 헬로키티 - 컨트리 페스티벌",
    "subtitle": "12.18 등장 · 약 35cm L 사이즈 · 민족의상풍 원피스 · 전 1종 · 경품",
    "image": f"./assets/items/jp-sega-yurukawa-kitty-country-festival.jpg?v={IMG_VER}",
    "imageCredit": "SEGA / 산리오",
    "store": "전국 게임센터 · 온라인 크레인 (일본)",
    "price": "경품",
    "icon": "🧸",
    "link": "https://segaplaza.jp/prize/B122766/",
    "link_label": "세가플라자 상품 페이지",
    "affiliate_links": {},
    "tags": ["일본", "세가", "ゆるかわ", "L사이즈", "봉제인형", "산리오", "경품"],
    "sale_method": "게임센터 경품",
    "sale_note": "전국 게임센터 · 온라인 크레인 · 2026-12-18(금)부터 순차 등장",
    "channel_type": "offline",
    "dday": {"type": "ongoing", "from": "2026-12-18"},
    "price_table": [
        {"name": "ゆるかわ サンリオキャラクターズ Lぬいぐるみ -ハローキティ- カントリーフェスティバル (전 1종)", "released": "12.18", "price": "경품", "channel": "게임센터"},
    ],
    "channels": [
        {"label": "세가플라자 상품 페이지", "url": "https://segaplaza.jp/prize/B122766/"},
    ],
    "stock_guide": {
        "app": "전국 게임센터 (일본)",
        "steps": [
            "2026-12-18(금)부터 전국 게임센터·온라인 크레인에 순차 등장",
            "약 35cm L 사이즈 하로키티 봉제인형 (전 1종)",
            "민족의상풍 핑크 원피스·물색 에프론 차림",
        ],
        "tip": "게임센터 경품으로 직접 구매는 불가합니다. 일본 현지 매장·온라인 크레인에서 확인하세요.",
    },
    "specs": [
        ["등장", "2026.12.18(금)부터 순차"],
        ["라인업", "전 1종"],
        ["사이즈", "전장 약 25×15×35cm"],
        ["가격", "경품 (게임센터)"],
        ["제조", "SEGA"],
        ["특징", "ゆるかわ 시리즈 컨트리 페스티벌 의상 · 핑크 꽃무늬 원피스와 물색 에프론"],
    ],
    "note": "2026-12-22 세가플라자 공식 상품 페이지에서 확인했습니다. 컨트리 페스티벌 의상을 입은 하로키티 L 사이즈 봉제인형(약 35cm)으로, 게임센터 경품입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "컨트리키티",
    "direct_url": "https://todaykitty.kr/#jp-sega-yurukawa-kitty-country-festival",
}

MATSUKEN = {
    "id": "jp-shimamura-matsuken-socks-kitty",
    "date": DATE,
    "date_label": "2027.1.1 발매 예정",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "KEN MATSUDAIRA × HELLO KITTY 코라보 소크스 (시마무라)",
    "subtitle": "2027.1.1 발매 · 마츠켄(마쓰다이라 켄) × 헬로키티 · 컬러풀 디자인 · 친자 사이즈 전개",
    "image": f"./assets/items/jp-shimamura-matsuken-socks-kitty.jpg?v={IMG_VER}",
    "imageCredit": "しまむら / 산리오",
    "store": "전국 시마무라 매장 · 시마무라 파크 (일본)",
    "price": "판매처 확인",
    "icon": "🧦",
    "link": "https://www.sanrio.co.jp/news/goods/kt-shimamura-matsuken-20261221/",
    "link_label": "산리오 공식 발매 안내",
    "affiliate_links": {},
    "tags": ["일본", "시마무라", "마츠켄", "마쓰다이라켄", "양말", "컬래버"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 시마무라 매장 2027.1.1(금·공휴일)~ · 시마무라 파크 온라인 2027.1.4(월) 15:00~ · 일부 점포(교토·후쿠오카 텐진) 미입고",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    "price_table": [
        {"name": "KEN MATSUDAIRA×HELLO KITTY 코라보 소크스", "released": "2027.1.1", "price": "판매처 확인", "channel": "시마무라"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.21)", "url": "https://www.sanrio.co.jp/news/goods/kt-shimamura-matsuken-20261221/"},
        {"label": "시마무라 공식 사이트", "url": "https://www.shimamura.gr.jp/"},
    ],
    "stock_guide": {
        "app": "시마무라 파크 (일본)",
        "steps": [
            "2027-01-01(금·공휴일)부터 전국 시마무라 매장에서 판매",
            "온라인은 2027-01-04(월) 15:00부터 시마무라 파크에서 판매",
            "시마무라 파크 상품 정보는 2027-01-03(일) 12:00 이후 확인 가능",
        ],
        "tip": "가격은 공식 안내에 공개되지 않았습니다. 교토점·후쿠오카 텐진점은 일부 상품 미입고입니다.",
    },
    "specs": [
        ["발매", "2027.1.1(금·공휴일) 매장 · 온라인 2027.1.4(월) 15:00~"],
        ["브랜드", "KEN MATSUDAIRA (松平健) × HELLO KITTY"],
        ["라인업", "컬러풀 디자인의 코라보 소크스 · 친자 사이즈 전개"],
        ["가격", "판매처 확인 (공식 미공개)"],
        ["판매처", "전국 시마무라 매장, 시마무라 파크(온라인)"],
    ],
    "note": "2026-12-22 산리오 공식 발매 안내(12.21)에서 확인했습니다. '마츠켄' 마쓰다이라 켄과 헬로키티의 컬래보 소크스로, 2027.1.1 시마무라 매장에서 먼저 발매하고 1.4 15:00부터 온라인(시마무라 파크)에서 판매합니다. 가격은 아직 공개되지 않았습니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "마츠켄키티",
    "direct_url": "https://todaykitty.kr/#jp-shimamura-matsuken-socks-kitty",
}

ADSTRIA = {
    "id": "jp-adastria-sanrio-9th-kitty",
    "date": DATE,
    "date_label": "12.11 발매 · 판매 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "아다스트리아 산리오캐릭터즈 컬렉션 제9탄 (LOWRYS FARM·GLOBAL WORK·Elura 등)",
    "subtitle": "12.11 발매 · 헬로키티 5개 브랜드 전개 · 2,490~7,990엔 · 퀼팅 키링·퍼백·룸웨어·스웨트",
    "image": f"./assets/items/jp-adastria-sanrio-9th-kitty.jpg?v={IMG_VER}",
    "imageCredit": "and ST (アダストリア) / 산리오",
    "store": "각 브랜드 매장 · and ST 웹스토어 · ZOZOTOWN · 라쿠텐패션 (일본)",
    "price": "2,490엔~",
    "icon": "🛍️",
    "link": "https://www.dot-st.com/cp/st26winter-sanrio/",
    "link_label": "and ST 특설 페이지",
    "affiliate_links": {},
    "tags": ["일본", "아다스트리아", "andST", "LOWRYSFARM", "GLOBALWORK", "Elura", "PAGEBOY", "컬래버"],
    "sale_method": "온·오프라인",
    "sale_note": "각 브랜드 매장 · and ST 스토어 · and ST 웹스토어(10:00~) · ZOZOTOWN · 라쿠텐패션 · 2026.12.11(금) 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "LOWRYS FARM 하로키티 누이 키홀더", "released": "12.11", "price": "2,490엔", "channel": "LOWRYS FARM"},
        {"name": "LOWRYS FARM 하로키티 퀼팅 미니 키링", "released": "12.11", "price": "2,790엔", "channel": "LOWRYS FARM"},
        {"name": "Elura 하로키티 퍼 백", "released": "12.11", "price": "5,500엔", "channel": "Elura"},
        {"name": "GLOBAL WORK 하로키티 룸웨어 카디건", "released": "12.11", "price": "5,990엔", "channel": "GLOBAL WORK"},
        {"name": "and ST MAKE 하로키티 카디건", "released": "12.11", "price": "6,990엔", "channel": "and ST MAKE"},
        {"name": "PAGEBOY 플라워 캐릭터 스웨트", "released": "12.11", "price": "7,990엔", "channel": "PAGEBOY"},
    ],
    "channels": [
        {"label": "and ST 특설 페이지", "url": "https://www.dot-st.com/cp/st26winter-sanrio/"},
        {"label": "산리오 공식 안내 (2026.12.3)", "url": "https://www.sanrio.co.jp/news/goods/mx-adastria-20261203/"},
        {"label": "LOWRYS FARM 특설 페이지", "url": "https://www.dot-st.com/lowrysfarm/concept/?dispNo=013005020"},
    ],
    "stock_guide": {
        "app": "and ST (アンドエスティ) 웹스토어 (일본)",
        "steps": [
            "and ST 특설 페이지 또는 각 브랜드 매장에서 'サンリオキャラクターズ' 검색",
            "하로키티는 GLOBAL WORK·LOWRYS FARM·Elura·and ST MAKE·PAGEBOY에서 전개",
            "and ST 웹스토어·ZOZOTOWN·라쿠텐패션에서도 구매 가능",
        ],
        "tip": "가격은 공식 발표치(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.11(금) 10:00~"],
        ["브랜드", "아다스트리아 9개 브랜드 + and ST · and ST MAKE × 산리오캐릭터즈 (제9탄)"],
        ["헬로키티 전개", "GLOBAL WORK · LOWRYS FARM · Elura · and ST MAKE · PAGEBOY"],
        ["가격", "2,490 ~ 7,990엔 (세금 포함)"],
        ["특징", "퀼팅 키링·퍼백·룸웨어 카디건·스웨트 등 겨울 홀리데이 컬렉션"],
        ["판매처", "각 브랜드 매장, and ST 스토어, and ST 웹스토어, ZOZOTOWN, 라쿠텐패션"],
    ],
    "note": "2026-12-22 and ST 특설 페이지와 산리오 공식 안내(12.3)에서 확인했습니다. 아다스트리아 9개 브랜드와 and ST의 산리오캐릭터즈 컬렉션 제9탄으로, 하로키티는 GLOBAL WORK·LOWRYS FARM·Elura·and ST MAKE·PAGEBOY에서 전개합니다. 가격은 공식 발표치(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "아다스트리아키티",
    "direct_url": "https://todaykitty.kr/#jp-adastria-sanrio-9th-kitty",
}

NEW_ITEMS = [
    TAWNT_SILVER,
    TAWNT_PINK,
    CRESTBRIDGE,
    SUNFLAME,
    MORIMOTO_CLIP,
    BSP_PUCHIKORO,
    SEGA_YURUKAWA,
    MATSUKEN,
    ADSTRIA,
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
    data["notice"] = "가격·재고·행사 기간은 2026-12-22 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
