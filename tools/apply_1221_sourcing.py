#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 09:22 '타 채널 일일 소싱' — 신규 16건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 채널(올리브영·29CM·무신사·W컨셉·athe 공식몰) 6건은 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발매 안내(산리오·밴다이·반프레스토·타카라토미·세가·오토나뮤즈·YANUK) 10건은
  공식 발표 고정가(엔화)만 옮겼다.

1) oy-foodology-colleology-pro-griptok — 올리브영 2026 어워즈 콜레올로지 PRO 600mg×30정 (+헬로키티 맥세이프 그립톡 12종 랜덤)
2) cm29-kitty-shearing-shoes — 산리오 헬로키티 셔링 방한화 (12.17 신상)
3) cm29-lilfant-kitty-party — [아임박선생×릴팡] 헬로키티 연말 파티 그릇·머그 69옵션 (신상)
4) cm29-sleepingtown-kitty-bomb — 슬리핑타운 굿나잇 양털 수면부츠 풋워머 Kitty Bomb (신상)
5) cm29-huwa-sanrio-pajama — 후와 산리오캐릭터즈 남녀 공용 긴팔 잠옷 세트 6종 (신상)
6) cm29-athe-red-kitty-shoulder-bag — 아떼 바네사브루노 × 헬로키티 레드 키티 자수 숄더백 (프리미엄)
7) jp-yanuk-hello-kitty-2026 — HELLO KITTY × YANUK 컬렉션 (프리미엄, 12.10 발매)
8) jp-yamaka-minoyaki-sushi-yunomi — 미노야키 스시 유노미 헬로키티 3종 (발매 중)
9) jp-morimoto-accessory-key-charm — 모리모토 액세서리 키참 시리즈 4종 (12월 하순)
10) jp-dojimaroll-canvas-kitty — 도지마롤 Canvas 헬로키티 스위츠 (발매 중)
11) jp-gourmandise-connector-charm — 구르망디즈 USB Type-C 마스코트 코넥터 참 5종 (발매 중)
12) jp-takaratomy-micropets-kitty — 다카라토미 마이크로펫 산리오캐릭터즈 헬로키티 (12.26 발매)
13) jp-bandai-kawaii-closet-kitty-vol1 — 반다이 Kawaii Closet HELLO KITTY vol.1 (12.26 발매)
14) jp-bsp-photoframe-figure-kitty — 반다이 스피리츠 포토프레임 피규어 ~헬로키티~ (12.22 등장)
15) jp-otonamuse-2027-02-kinokuniya-tote — otona MUSE 2027년 2월호 부록 키노쿠니야×헬로키티 토트백 (12.25 발매)
16) jp-sega-mezzopiano-kitty-plush — 세가 mezzo piano×헬로키티 봉제인형 (12.25 등장)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

OY_FOODOLOGY = {
    "id": "oy-foodology-colleology-pro-griptok",
    "date": "2026-12-21",
    "date_label": "상시 판매 · 12.21 확인",
    "badge": "올리브영 어워즈",
    "category": "뷰티·리빙",
    "title": "푸드올로지 콜레올로지 PRO 600mg×30정 (헬로키티 맥세이프 그립톡 12종 랜덤 증정)",
    "subtitle": "2026 올리브영 어워즈 기획 · 30정(30일분) · 헬로키티 맥세이프 그립톡 12종 중 1종 랜덤 증정",
    "image": "./assets/items/oy-foodology-colleology-pro-griptok.jpg?v=2026122101",
    "imageCredit": "푸드올로지 / 올리브영",
    "store": "올리브영",
    "price": "판매처 확인",
    "icon": "💊",
    "link": "https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=A000001005069",
    "link_label": "올리브영 상품 페이지",
    "affiliate_links": {},
    "tags": ["올리브영", "푸드올로지", "콜레올로지", "건강식품", "그립톡", "증정", "어워즈"],
    "sale_method": "온·오프라인",
    "sale_note": "올리브영 · 일반배송 무료배송 · 평균 3일 이내 도착 · 그립톡 증정 소진 시 종료",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "올리브영 상품 페이지", "url": "https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=A000001005069"},
    ],
    "stock_guide": {
        "app": "올리브영 앱",
        "steps": [
            "올리브영 앱에서 '콜레올로지 PRO 헬로키티'로 검색",
            "상품 페이지의 '매장 재고'에서 가까운 매장 확인",
            "'오늘드림' 가능 매장이면 당일 수령 가능",
        ],
        "tip": "그립톡은 12종 중 1종 랜덤 증정이라 선택할 수 없습니다. 가격은 실시간 확인 원칙에 따라 싣지 않습니다.",
    },
    "specs": [
        ["상품명", "[2026 어워즈] 콜레올로지 PRO 600mg*30정 (헬로키티 맥세이프 그립톡 12개 중 랜덤 증정)"],
        ["브랜드", "푸드올로지 (FOODOLOGY)"],
        ["분류", "건강식품"],
        ["내용량", "600mg×30정 (30일분)"],
        ["증정", "헬로키티 맥세이프 그립톡 12종 중 1종 랜덤"],
        ["판매처", "올리브영"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-21 어제 차단됐던 올리브영 2026 어워즈 후보 상품을 다시 확인했습니다. 올리브영 상품 페이지 직접 접속은 여전히 Cloudflare 차단(HTTP 403)이지만, 검색 색인 페이지와 올리브영 공식 이미지 CDN(A00000100506901ko.jpg)에서 상품명·구성·증정 내용을 확인했습니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["뷰티·스킨케어", "선물·파티"],
    "dm_keyword": "콜레올로지키티",
    "direct_url": "https://todaykitty.kr/#oy-foodology-colleology-pro-griptok",
}

CM29_SHEARING = {
    "id": "cm29-kitty-shearing-shoes",
    "date": "2026-12-21",
    "date_label": "12.17 신상 · 상시 판매",
    "badge": "29CM 신상",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티 셔링 방한화",
    "subtitle": "산리오 12.17 신상 · 셔링 퀼팅 패딩 슬라이드 · 블랙 230~260mm · 무료배송",
    "image": "./assets/items/cm29-kitty-shearing-shoes.jpg?v=2026122101",
    "imageCredit": "산리오 / 29CM",
    "store": "29CM",
    "price": "판매처 확인",
    "icon": "🥾",
    "link": "https://www.29cm.co.kr/products/4439021",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["29CM", "산리오", "방한화", "슬리퍼", "패딩", "신상"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM · 무료배송 (제주·도서산간 3,000원 추가) · 3일 이내 배송 시작",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/4439021"},
        {"label": "29CM 산리오 브랜드관", "url": "https://www.29cm.co.kr/store/brand/100950"},
    ],
    "stock_guide": {
        "app": "29CM",
        "steps": [
            "29CM에서 '헬로키티 셔링 방한화'로 검색",
            "블랙 230 / 240 / 250 / 260mm 중 사이즈 선택",
            "상품 페이지에서 재고·배송 일정 확인 (3일 이내 배송 시작)",
        ],
        "tip": "2026-12-21 29CM 상품 페이지에서 확인한 상품입니다. 가격·할인은 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["품명", "산리오(SANRIO) 헬로키티 셔링 방한화"],
        ["브랜드", "산리오 (SANRIO)"],
        ["분류", "여성슈즈 > 슬리퍼 > 슬라이드"],
        ["옵션", "블랙 230 / 240 / 250 / 260mm"],
        ["제조자", "해문/건종"],
        ["제조국", "중국"],
        ["배송", "무료배송 · 3일 이내 배송 시작"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-21 29CM 상품 페이지에서 확인했습니다. 2026-12-17 등록된 신상품(신상품 배지)이며 전 옵션 재고 있음(ON_STOCK)입니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "셔링방한화",
    "direct_url": "https://todaykitty.kr/#cm29-kitty-shearing-shoes",
}

CM29_LILFANT = {
    "id": "cm29-lilfant-kitty-party",
    "date": "2026-12-21",
    "date_label": "상시 판매 · 12.21 확인",
    "badge": "29CM 신상",
    "category": "뷰티·리빙",
    "title": "[아임박선생×릴팡] 접시부터 머그까지 헬로키티 연말 파티",
    "subtitle": "29CM 협업 신상 · 헬로키티 접시·입체 머그·파스타볼·1인 그릇 세트 등 69개 옵션 · 3만 원 이상 무료배송",
    "image": "./assets/items/cm29-lilfant-kitty-party.jpg?v=2026122101",
    "imageCredit": "릴팡 / 29CM",
    "store": "29CM",
    "price": "판매처 확인",
    "icon": "🍽️",
    "link": "https://www.29cm.co.kr/products/4272894",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["29CM", "릴팡", "아임박선생", "홈파티", "그릇", "머그", "신상"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM · 30,000원 이상 무료배송 (미만 시 배송비 별도) · 3일 이내 배송 시작",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/4272894"},
    ],
    "stock_guide": {
        "app": "29CM",
        "steps": [
            "29CM에서 '아임박선생 릴팡 헬로키티'로 검색",
            "69개 품목 옵션에서 원하는 그릇·머그·도구 선택",
            "상품 페이지에서 재고·배송 일정 확인 (3일 이내 배송 시작)",
        ],
        "tip": "옵션에는 마이멜로디·시나모롤·포차코·포켓몬·미피 상품도 함께 들어 있습니다. 구매 전 품목명을 확인하세요.",
    },
    "specs": [
        ["상품명", "[29CM 아임박선생X릴팡] 접시부터 머그까지 헬로키티와 연말 파티"],
        ["브랜드", "릴팡 (LILFANT)"],
        ["분류", "주방/생활 > 그릇/커트러리 > 앞접시/찬기"],
        ["옵션", "헬로키티 접시(소)·입체 머그·파스타볼·1인 그릇 세트 4P·빈티지글라스 4P·세라믹 밀폐용기·사각도마·실리콘 서빙스푼·모던쟁반·시리얼볼·트라이탄 물병·텀블러·수저세트·스윙휴지통 등 69개 옵션"],
        ["제조국", "중국 및 대한민국"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-21 29CM 상품 페이지에서 확인했습니다. 신상품 배지가 붙은 릴팡 협업 기획으로, 헬로키티 접시·머그·파스타볼 등이 포함됩니다. 옵션에 다른 산리오 캐릭터·포켓몬·미피 상품도 함께 있어 품목명을 확인해야 합니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "홈리빙·자취방"],
    "dm_keyword": "릴팡키티",
    "direct_url": "https://todaykitty.kr/#cm29-lilfant-kitty-party",
}

CM29_SLEEPINGTOWN = {
    "id": "cm29-sleepingtown-kitty-bomb",
    "date": "2026-12-21",
    "date_label": "상시 판매 · 12.21 확인",
    "badge": "29CM 신상",
    "category": "패션·언더웨어",
    "title": "슬리핑타운 굿나잇 양털 수면부츠 풋워머 (Kitty Bomb)",
    "subtitle": "신상품 · 보송보송 양털 수면부츠 · 250mm 미만 · 선물 포장 옵션",
    "image": "./assets/items/cm29-sleepingtown-kitty-bomb.jpg?v=2026122101",
    "imageCredit": "슬리핑타운 / 29CM",
    "store": "29CM",
    "price": "판매처 확인",
    "icon": "🧦",
    "link": "https://www.29cm.co.kr/products/4429484",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["29CM", "슬리핑타운", "수면부츠", "풋워머", "양털", "신상"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM · 100,000원 이상 무료배송 (미만 시 배송비 별도) · 1일 이내 배송 시작",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/4429484"},
    ],
    "stock_guide": {
        "app": "29CM",
        "steps": [
            "29CM에서 'Kitty Bomb 수면부츠'로 검색",
            "일반 포장 / 선물 포장(선물박스+쇼핑백) 중 선택",
            "상품 페이지에서 재고·배송 일정 확인 (1일 이내 배송 시작)",
        ],
        "tip": "250mm 미만 착용 가능한 수면양말입니다. 가격·배송비는 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["상품명", "슬리핑타운(SLEEPING TOWN) 굿나잇 양털 수면부츠 풋워머 Kitty Bomb"],
        ["브랜드", "슬리핑타운 (SLEEPING TOWN)"],
        ["분류", "가구/인테리어 > 선물하기 > 패브릭"],
        ["종류", "수면양말"],
        ["소재", "Polyester 100%"],
        ["옵션", "일반 포장 / 선물 포장(선물박스 + 쇼핑백)"],
        ["사이즈", "250mm 미만 착용 가능"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-21 29CM 상품 페이지에서 확인했습니다. 2026-12 신규 등록 상품이며 전 옵션 재고 있음(ON_STOCK)입니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품", "리빙·데코"],
    "dm_keyword": "수면부츠키티",
    "direct_url": "https://todaykitty.kr/#cm29-sleepingtown-kitty-bomb",
}

CM29_HUWA = {
    "id": "cm29-huwa-sanrio-pajama",
    "date": "2026-12-21",
    "date_label": "상시 판매 · 12.21 확인",
    "badge": "29CM 신상",
    "category": "패션·언더웨어",
    "title": "후와 산리오캐릭터즈 남녀 공용 긴팔 잠옷 세트 6종",
    "subtitle": "신상품 · 헬로키티·시나모롤·포차코·폼폼푸린·턱시도샘·한교동 6종 · M/L/XL · 헬로키티는 XL 재고",
    "image": "./assets/items/cm29-huwa-sanrio-pajama.jpg?v=2026122101",
    "imageCredit": "후와 / 29CM",
    "store": "29CM",
    "price": "판매처 확인",
    "icon": "🌙",
    "link": "https://www.29cm.co.kr/products/4394492",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["29CM", "후와", "산리오", "잠옷", "홈웨어", "신상"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM · 50,000원 이상 무료배송 (미만 시 배송비 별도) · 3일 이내 배송 시작",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/4394492"},
    ],
    "stock_guide": {
        "app": "29CM",
        "steps": [
            "29CM에서 '후와 산리오 잠옷'으로 검색",
            "헬로키티는 M·L 품절, XL 사이즈만 재고 있음 (2026-12-21 확인)",
            "상품 페이지에서 사이즈·재고 확인 후 구매",
        ],
        "tip": "헬로키티 M·L은 품절 상태입니다. 재입고 여부는 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["상품명", "후와(HUWA) 산리오캐릭터즈) 남녀 공용 긴팔 잠옷 세트 6종"],
        ["브랜드", "후와 (HUWA)"],
        ["분류", "여성의류 > 홈웨어 > 기타 세트"],
        ["캐릭터", "헬로키티 · 시나모롤 · 포차코 · 폼폼푸린 · 턱시도샘 · 한교동"],
        ["사이즈", "M / L / XL"],
        ["재고", "헬로키티 M·L 품절, XL만 재고 (2026-12-21 확인)"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-21 29CM 상품 페이지에서 확인했습니다. 2026-12 신상품으로, 헬로키티는 XL 사이즈만 재고가 있고 M·L은 품절입니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "산리오잠옷",
    "direct_url": "https://todaykitty.kr/#cm29-huwa-sanrio-pajama",
}

CM29_ATHE = {
    "id": "cm29-athe-red-kitty-shoulder-bag",
    "date": "2026-12-21",
    "date_label": "상시 판매 · 12.21 확인",
    "badge": "프리미엄 컬래버",
    "category": "패션·언더웨어",
    "title": "아떼 바네사브루노 × 헬로키티 레드 키티 자수 숄더백 (AABA6E015R2)",
    "subtitle": "10만 원대 프리미엄 패딩 숄더백 · 퀼팅 자수 헬로키티 얼굴 · 32×38cm · 29CM·무신사·W컨셉·athe 공식몰 판매",
    "image": "./assets/items/cm29-athe-red-kitty-shoulder-bag.jpg?v=2026122101",
    "imageCredit": "아떼 바네사브루노 (ATHE VANESSABRUNO)",
    "store": "29CM · 무신사 · W컨셉 · athe 공식몰",
    "price": "판매처 확인",
    "icon": "👜",
    "link": "https://www.29cm.co.kr/products/3679856",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["아떼 바네사브루노", "athe", "헬로키티", "숄더백", "패딩백", "프리미엄", "컬래버"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM·무신사·W컨셉·athe 공식몰 · 판매처별 배송비·할인 상이 · 컬러 레드",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/3679856"},
        {"label": "무신사 상품 페이지", "url": "https://www.musinsa.com/products/5826617"},
        {"label": "W컨셉 상품 페이지", "url": "https://www.wconcept.co.kr/Product/307978620"},
        {"label": "athe 공식몰 상품 페이지", "url": "https://atheacc.com/product/hello-kitty-x-athe-%ED%97%AC%EB%A1%9C%ED%82%A4%ED%8B%B0-%ED%82%A4%ED%8B%B0-%EC%9E%90%EC%88%98-%EC%88%84%EB%8D%94%EB%B0%B1-red/550/"},
    ],
    "stock_guide": {
        "app": "29CM · 무신사 · W컨셉",
        "steps": [
            "29CM·무신사·W컨셉에서 '헬로키티 x athe 레드 키티 자수 숄더백'으로 검색",
            "판매처별 배송비·쿠폰·할인가 비교 후 구매",
            "athe 공식몰에서도 시즌오프 쿠폰 진행 (2026.12.15~12.31)",
        ],
        "tip": "2026-12-21 29CM 상품 페이지에서 재고 있음(InStock)을 확인했습니다. 가격·할인은 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["품명", "[Hello Kitty x athe] 레드 키티 자수 숄더백 AABA6E015R2"],
        ["브랜드", "아떼 바네사브루노 (ATHE VANESSABRUNO)"],
        ["분류", "여성가방 > 숄더백"],
        ["소재", "폴리에스터 100%"],
        ["크기", "32 × 38cm (가로 × 세로)"],
        ["색상", "레드"],
        ["특징", "퀼팅 자수 헬로키티 얼굴 · 패딩 소재 · 내부 카드포켓 · D링"],
        ["제조국", "중국"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-21 29CM 상품 페이지와 무신사·W컨셉 상품 정보에서 확인했습니다. 10만 원대 프리미엄 컬래버 패딩 숄더백으로, 12.17 무신사 신상 노출 및 athe 공식몰 시즌오프(12.15~12.31) 진행 중입니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "아떼키티",
    "direct_url": "https://todaykitty.kr/#cm29-athe-red-kitty-shoulder-bag",
}

JP_YANUK = {
    "id": "jp-yanuk-hello-kitty-2026",
    "date": "2026-12-21",
    "date_label": "12.10 발매 · 발매 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "HELLO KITTY × YANUK 컬렉션 (빅 토트백·리본 케이스·애플 파우치 등)",
    "subtitle": "12.10 발매 · 데님 브랜드 YANUK와 헬로키티 첫 콜라보 · 빅 토트백 16,500엔~ · YANUK 직영점·온라인",
    "image": "./assets/items/jp-yanuk-hello-kitty-2026.jpg?v=2026122101",
    "imageCredit": "YANUK (カイタックインターナショナル)",
    "store": "YANUK 직영점 · YANUK ONLINE STORE · 이세탄 신주쿠 본관 2F (일본)",
    "price": "16,500엔~",
    "icon": "👜",
    "link": "https://www.yanuk.jp/c/feature_list/hello_kitty_yanuk_2026",
    "link_label": "YANUK 공식 콜라보 페이지",
    "affiliate_links": {},
    "tags": ["일본", "YANUK", "야누크", "데님", "토트백", "리본케이스", "프리미엄", "컬래버"],
    "sale_method": "온·오프라인",
    "sale_note": "YANUK 직영점 전 점포 · YANUK ONLINE STORE · 이세탄 신주쿠 본관 2F 어반클로젯 · 2026.12.10(목) 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "Big Tote Bag (NVY)", "released": "12.10", "price": "16,500엔", "channel": "YANUK 직영점·온라인"},
        {"name": "Ribbon Case (NVY)", "released": "12.10", "price": "13,200엔", "channel": "YANUK 직영점·온라인"},
        {"name": "Apple Pouch (RED)", "released": "12.10", "price": "9,900엔", "channel": "YANUK 직영점·온라인"},
        {"name": "Makeup Pouch (NVY)", "released": "12.10", "price": "6,600엔", "channel": "YANUK 직영점·온라인"},
        {"name": "Acrylic Charm (전 3종)", "released": "12.10", "price": "각 1,100엔", "channel": "YANUK 직영점·온라인"},
        {"name": "Sticker Set", "released": "12.10", "price": "1,650엔", "channel": "YANUK 직영점·온라인"},
    ],
    "channels": [
        {"label": "YANUK 공식 콜라보 페이지", "url": "https://www.yanuk.jp/c/feature_list/hello_kitty_yanuk_2026"},
        {"label": "산리오 공식 발매 안내 (2026.12.09)", "url": "https://www.sanrio.co.jp/news/goods/kt-yanuk-20261209/"},
    ],
    "stock_guide": {
        "app": "YANUK ONLINE STORE (일본)",
        "steps": [
            "YANUK 직영점 또는 YANUK ONLINE STORE에서 'HELLO KITTY × YANUK' 검색",
            "빅 토트백·리본 케이스·애플 파우치·메이크업 파우치 등 라인업 선택",
            "이세탄 신주쿠 본관 2F 어반클로젯에서도 구매 가능",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.10(목)"],
        ["브랜드", "YANUK (ヤヌーク) × HELLO KITTY"],
        ["라인업", "Big Tote Bag · Ribbon Case · Apple Pouch · Makeup Pouch · Acrylic Charm · Sticker Set"],
        ["가격", "16,500엔 ~ 1,100엔 (세금 포함)"],
        ["판매처", "YANUK 직영점 전 점포, YANUK ONLINE STORE, 이세탄 신주쿠 본관 2F 어반클로젯"],
        ["특징", "데님 브랜드 YANUK와의 첫 콜라보 · 데님을 든 키티·Y 포즈 키티 그래픽"],
    ],
    "note": "2026-12-21 YANUK 공식 콜라보 페이지와 산리오 공식 발매 안내(12.9)에서 확인했습니다. 데님 브랜드 YANUK와 헬로키티의 첫 콜라보 컬렉션으로, 빅 토트백(16,500엔)·리본 케이스(13,200엔)·애플 파우치(9,900엔) 등 10만 원대 이상 아이템이 포함됩니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "야누크키티",
    "direct_url": "https://todaykitty.kr/#jp-yanuk-hello-kitty-2026",
}

JP_YAMAKA = {
    "id": "jp-yamaka-minoyaki-sushi-yunomi",
    "date": "2026-12-21",
    "date_label": "발매 중 · 12.15 공개",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "야마카상점 미노야키 스시 유노미 헬로키티 (전 3종: 황세토·핑크시노·철사)",
    "subtitle": "발매 중 · 미노야키 도자기 스시 유노미 · 290mL · 각 1,650엔",
    "image": "./assets/items/jp-yamaka-minoyaki-sushi-yunomi.jpg?v=2026122101",
    "imageCredit": "산리오 (SANRIO CO., LTD.) / 山加商店",
    "store": "야마카상점 오피셜 숍 · 일부 산리오숍·백화점 산리오 코너 (일본)",
    "price": "각 1,650엔",
    "icon": "🍵",
    "link": "https://www.sanrio.co.jp/news/goods/kt-yamaka-minoyaki-20261215/",
    "link_label": "산리오 공식 발매 안내 (12.15)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "美濃焼", "스시유노미", "도자기", "일본제", "헬로키티"],
    "sale_method": "온·오프라인",
    "sale_note": "야마카상점 오피셜 숍 · 일부 산리오숍·백화점 산리오 코너 (발매일은 점포마다 상이)",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "미노야키 스시 유노미 (황세토·핑크시노·철사 전 3종)", "released": "발매 중", "price": "각 1,650엔", "channel": "야마카상점·산리오숍"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.15)", "url": "https://www.sanrio.co.jp/news/goods/kt-yamaka-minoyaki-20261215/"},
        {"label": "야마카상점 공식 숍 (HK220 검색)", "url": "https://yamakashoten.official.ec/search?q=HK220"},
    ],
    "stock_guide": {
        "app": "야마카상점 공식 숍 (일본)",
        "steps": [
            "야마카상점 공식 숍에서 'HK220'으로 검색하거나 산리오숍·백화점 산리오 코너 방문",
            "황세토·핑크시노·철사 3가지 색 중 선택",
            "소성 온도·화염에 따라 하나씩 표정과 색이 다르다(요변유)",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.15 공개)"],
        ["사이즈", "지름 75mm × 높이 100mm"],
        ["내용량", "290mL (가득)"],
        ["소재", "자기 (美濃焼)"],
        ["원산지", "일본"],
        ["사용", "전자레인지·식기세척기 사용 가능"],
        ["가격", "각 1,650엔 (세금 포함)"],
        ["판매처", "야마카상점 오피셜 숍, 일부 산리오숍·백화점 산리오 코너"],
    ],
    "note": "2026-12-15 산리오 공식 발매 안내(日)에서 확인했습니다. 일본 전통 도자기 미노야키로 만든 헬로키티 스시 유노미 3종입니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "리빙·데코"],
    "dm_keyword": "스시유노미",
    "direct_url": "https://todaykitty.kr/#jp-yamaka-minoyaki-sushi-yunomi",
}

JP_MORIMOTO_CHARM = {
    "id": "jp-morimoto-accessory-key-charm",
    "date": "2026-12-21",
    "date_label": "12월 하순 발매 · 예약 접수 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "모리모토산교 산리오캐릭터즈 액세서리 키참 시리즈 (전 4종)",
    "subtitle": "12월 하순 발매 · 반스클립·헤어콤·슬라이드미러·디자인 카라비너 · 각 990엔 · 온라인 선행 예약 중",
    "image": "./assets/items/jp-morimoto-accessory-key-charm.jpg?v=2026122101",
    "imageCredit": "산리오 (SANRIO CO., LTD.) / 森本産業",
    "store": "전국 양판점 · 모리모토산교 온라인숍 등 (일본)",
    "price": "각 990엔",
    "icon": "🔑",
    "link": "https://www.sanrio.co.jp/news/goods/mx-morimoto-key-charm-20261215/",
    "link_label": "산리오 공식 발매 안내 (12.15)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "모리모토산교", "키참", "헤어콤", "미러", "카라비너"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 양판점 · 모리모토산교 온라인숍 등 · 12월 하순 일반 발매 (온라인 선행 예약 접수 중)",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-21", "label": "발매"},
    "price_table": [
        {"name": "バンスクリップチャーム (반스클립 참)", "released": "12월 하순", "price": "각 990엔", "channel": "양판점·온라인숍"},
        {"name": "ヘアコームチャーム (헤어콤 참)", "released": "12월 하순", "price": "각 990엔", "channel": "양판점·온라인숍"},
        {"name": "スライドミラーチャーム (슬라이드 미러 참)", "released": "12월 하순", "price": "각 990엔", "channel": "양판점·온라인숍"},
        {"name": "デザインカラビナ (디자인 카라비너)", "released": "12월 하순", "price": "각 990엔", "channel": "양판점·온라인숍"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.15)", "url": "https://www.sanrio.co.jp/news/goods/mx-morimoto-key-charm-20261215/"},
        {"label": "모리모토산교 라쿠텐 상품 페이지", "url": "https://item.rakuten.co.jp/morimotosangyo/sr9210/"},
    ],
    "stock_guide": {
        "app": "모리모토산교 온라인숍 (일본)",
        "steps": [
            "모리모토산교 온라인숍에서 '액세서리 키참' 시리즈 검색 (선행 예약 접수 중)",
            "반스클립·헤어콤·슬라이드미러·디자인 카라비너 4종 중 선택",
            "캐릭터는 크로미·시나모롤·헬로키티·우사하나 4종",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026년 12월 하순 (모리모토산교 온라인숍 선행 예약 접수 중)"],
        ["라인업", "バンスクリップチャーム · ヘアコームチャーム · スライドミラーチャーム · デザインカラビナ (전 4종)"],
        ["캐릭터", "크로미 · 시나모롤 · 헬로키티 · 우사하나"],
        ["가격", "각 990엔 (세금 포함)"],
        ["판매처", "전국 양판점, 모리모토산교 온라인숍 등"],
    ],
    "note": "2026-12-15 산리오 공식 발매 안내(日)에서 확인했습니다. 모리모토산교의 '액세서리 키참' 시리즈로, 12월 하순 일반 발매에 앞서 온라인숍에서 선행 예약을 받고 있습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "모리모토키참",
    "direct_url": "https://todaykitty.kr/#jp-morimoto-accessory-key-charm",
}

JP_DOJIMAROLL = {
    "id": "jp-dojimaroll-canvas-kitty",
    "date": "2026-12-21",
    "date_label": "발매 중 · 12.15 공개",
    "badge": "일본 현지",
    "category": "카페·푸드",
    "title": "도지마롤 Canvas × 산리오캐릭터즈 헬로키티 스위츠 (하피 스위츠 BOX·나카요시 어소트)",
    "subtitle": "발매 중 · 도지마 프티롤·프린트 쿠키 세트 · 스위츠 BOX 각 1,600엔 / 어소트 각 864엔",
    "image": "./assets/items/jp-dojimaroll-canvas-kitty.jpg?v=2026122101",
    "imageCredit": "산리오 (SANRIO CO., LTD.) / モンシェール",
    "store": "도지마롤 Canvas 점포(오사카) · 몬셰르 공식 통판 (일본)",
    "price": "1,600엔 · 864엔",
    "icon": "🍪",
    "link": "https://www.sanrio.co.jp/news/goods/mx-moncher-20261215/",
    "link_label": "산리오 공식 발매 안내 (12.15)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "도지마롤", "몬셰르", "구움과자", "스위츠", "헬로키티"],
    "sale_method": "온·오프라인",
    "sale_note": "도지마롤 Canvas 점포(오사카) · 몬셰르 공식 통판 사이트",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "ハッピースイーツBOX (헬로키티)", "released": "발매 중", "price": "각 1,600엔", "channel": "도지마롤 Canvas·몬셰르 통판"},
        {"name": "NAKAYOSHIアソート (헬로키티&크로미)", "released": "발매 중", "price": "각 864엔", "channel": "도지마롤 Canvas·몬셰르 통판"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.15)", "url": "https://www.sanrio.co.jp/news/goods/mx-moncher-20261215/"},
        {"label": "도지마롤 Canvas 산리오 페이지", "url": "https://www.dojimaroll-canvas.com/sanrio"},
    ],
    "stock_guide": {
        "app": "몬셰르 공식 통판 (일본)",
        "steps": [
            "도지마롤 Canvas 점포(오사카) 또는 몬셰르 공식 통판 사이트에서 구매",
            "하피 스위츠 BOX는 시나모롤·헬로키티·크로미 3종, 나카요시 어소트는 2종",
            "헬로키티 BOX 구성: 도지마 프티롤(딸기) 1개, 프린트 쿠키 2개, 로즈 휘낭시에 2개, 사블레 쇼콜라 1개",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.15 공개)"],
        ["브랜드", "도지마롤 Canvas (モンシェール 신브랜드)"],
        ["라인업", "ハッピースイーツBOX 전 3종(시나모롤·헬로키티·크로미) · NAKAYOSHIアソート 전 2종(시나모롤&포챠코·헬로키티&크로미)"],
        ["가격", "스위츠 BOX 각 1,600엔 · 어소트 각 864엔 (세금 포함)"],
        ["판매처", "도지마롤 Canvas 점포(오사카), 몬셰르 공식 통판 사이트"],
    ],
    "note": "2026-12-15 산리오 공식 발매 안내(日)에서 확인했습니다. 몬셰르의 신브랜드 도지마롤 Canvas에서 나온 산리오캐릭터즈 구움과자 세트입니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "카페·푸드"],
    "dm_keyword": "도지마키티",
    "direct_url": "https://todaykitty.kr/#jp-dojimaroll-canvas-kitty",
}

JP_GOURMANDISE = {
    "id": "jp-gourmandise-connector-charm",
    "date": "2026-12-21",
    "date_label": "발매 중 · 12.14 공개",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "구르망디즈 산리오캐릭터즈 USB Type-C 마스코트 코넥터 참 (전 5종)",
    "subtitle": "발매 중 · USB-C 커넥터에 꽂는 방진 참 · 헬로키티 등 5종 · 각 1,628엔",
    "image": "./assets/items/jp-gourmandise-connector-charm.jpg?v=2026122101",
    "imageCredit": "산리오 (SANRIO CO., LTD.) / グルマンディーズ",
    "store": "구르망디즈 공식 온라인숍 등 (일본)",
    "price": "각 1,628엔",
    "icon": "🔌",
    "link": "https://www.sanrio.co.jp/news/goods/mx-gourmandise-20261214/",
    "link_label": "산리오 공식 발매 안내 (12.14)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "구르망디즈", "USB-C", "코넥터", "참", "헬로키티"],
    "sale_method": "온라인 판매",
    "sale_note": "구르망디즈 공식 온라인숍 등 (일본)",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "USB Type-C マスコットコネクタチャーム (전 5종)", "released": "발매 중", "price": "각 1,628엔", "channel": "구르망디즈 공식 온라인숍"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.14)", "url": "https://www.sanrio.co.jp/news/goods/mx-gourmandise-20261214/"},
        {"label": "구르망디즈 상품 페이지", "url": "https://www.gourmandise.jp/view/item/000000011076"},
    ],
    "stock_guide": {
        "app": "구르망디즈 공식 온라인숍 (일본)",
        "steps": [
            "구르망디즈 공식 온라인숍에서 'マスコットコネクタチャーム'으로 검색",
            "헬로키티·시나모롤·마이멜로디·한교동·크로미 5종 중 선택",
            "USB Type-C 포트에 끼워 먼지·오염 유입을 막는 방진 참",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.14 공개)"],
        ["라인업", "시나모롤 · 헬로키티 · 마이멜로디 · 한교동 · 크로미 (전 5종)"],
        ["가격", "각 1,628엔 (세금 포함)"],
        ["판매처", "구르망디즈 공식 온라인숍 등"],
    ],
    "note": "2026-12-14 산리오 공식 발매 안내(日)에서 확인했습니다. 구르망디즈의 USB Type-C 대응 마스코트 코넥터 참으로, 커넥터에 꽂아 먼지·오염을 막아 줍니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "코넥터참",
    "direct_url": "https://todaykitty.kr/#jp-gourmandise-connector-charm",
}

JP_MICROPETS = {
    "id": "jp-takaratomy-micropets-kitty",
    "date": "2026-12-21",
    "date_label": "12.26 발매 · D-5",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "다카라토미 마이크로펫 산리오캐릭터즈 헬로키티 (전 4종)",
    "subtitle": "12.26 발매 · 손바닥 크기 디지털 KAWAII 펫 로봇 · 50종 이상 표정·소리·동작 · 각 3,300엔",
    "image": "./assets/items/jp-takaratomy-micropets-kitty.jpg?v=2026122101",
    "imageCredit": "산리오 (SANRIO CO., LTD.) / タカラトミー",
    "store": "전국 장난감 전문점·가전 양판점 · 다카라토미 몰 · 일부 산리오숍 (일본)",
    "price": "각 3,300엔",
    "icon": "🤖",
    "link": "https://www.sanrio.co.jp/news/goods/mx-takaratomy-micropets-20261211/",
    "link_label": "산리오 공식 발매 안내 (12.11)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "다카라토미", "마이크로펫", "펫로봇", "12월 26일", "헬로키티"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 장난감 전문점·가전 양판점 · 다카라토미 공식 온라인숍 '타카라토미 몰' · 일부 산리오숍 · 12/26(토)부터 순차 발매",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-26", "label": "발매"},
    "price_table": [
        {"name": "마이크로펫 산리오캐릭터즈 (헬로키티·시나모롤·크로미·폼폼푸린 전 4종)", "released": "12.26", "price": "각 3,300엔", "channel": "장난감점·타카라토미 몰"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.11)", "url": "https://www.sanrio.co.jp/news/goods/mx-takaratomy-micropets-20261211/"},
        {"label": "다카라토미 마이크로펫 공식 페이지", "url": "https://www.takaratomy.co.jp/products/micropets/"},
    ],
    "stock_guide": {
        "app": "타카라토미 몰 (일본)",
        "steps": [
            "12/26(토)부터 전국 장난감 전문점·가전 양판점, 타카라토미 몰, 일부 산리오숍에서 순차 발매",
            "일부 산리오숍·백화점 산리오 코너는 2027년 1월 이후 순차 발매",
            "헬로키티·시나모롤·크로미·폼폼푸린 4종",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.26(토)부터 순차 (일부 산리오숍은 2027년 1월 이후)"],
        ["라인업", "헬로키티 · 시나모롤 · 크로미 · 폼폼푸린 (전 4종)"],
        ["가격", "각 3,300엔 (세금 포함)"],
        ["사이즈", "약 W105 × H44 × D50mm (헬로키티 기준)"],
        ["대상 연령", "4세 이상"],
        ["배터리", "LR44 버튼 전지 3개 내장"],
        ["특징", "50종 이상의 표정·소리·동작 · 2대 이상 통신으로 춤·레이스·노래 가능"],
    ],
    "note": "2026-12-11 산리오 공식 발매 안내(日)와 다카라토미 공식 페이지에서 확인했습니다. 마이크로펫 시리즈 3탄 산리오캐릭터즈로, 헬로키티가 포함된 4종입니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "마이크로펫키티",
    "direct_url": "https://todaykitty.kr/#jp-takaratomy-micropets-kitty",
}

JP_KAWAII_CLOSET = {
    "id": "jp-bandai-kawaii-closet-kitty-vol1",
    "date": "2026-12-21",
    "date_label": "12.26 발매 · D-5",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "반다이 Kawaii Closet HELLO KITTY vol.1 (전 10종 + 시크릿 1종)",
    "subtitle": "12.26 발매 · 갈아입힐 수 있는 90mm 인형 피규어 · 전 10종 블라인드 · 각 1,760엔",
    "image": "./assets/items/jp-bandai-kawaii-closet-kitty-vol1.jpg?v=2026122101",
    "imageCredit": "バンダイ / ©2026 SANRIO CO., LTD.",
    "store": "전국 장난감 매장 등 (일본)",
    "price": "각 1,760엔",
    "icon": "👗",
    "link": "https://www.bandai.co.jp/catalog/item.php?jan_cd=4582770023107000",
    "link_label": "반다이 공식 상품 페이지",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "반다이", "Kawaii Closet", "인형", "블라인드", "12월 26일"],
    "sale_method": "오프라인",
    "sale_note": "전국 장난감 매장 등 · 2026-12-26 발매 (지역·점포에 따라 상이)",
    "channel_type": "offline",
    "dday": {"type": "upcoming", "from": "2026-12-26", "label": "발매"},
    "price_table": [
        {"name": "Kawaii Closet HELLO KITTY vol.1 (전 10종·시크릿 1종)", "released": "12.26", "price": "각 1,760엔", "channel": "장난감 매장"},
    ],
    "channels": [
        {"label": "반다이 공식 상품 페이지", "url": "https://www.bandai.co.jp/catalog/item.php?jan_cd=4582770023107000"},
        {"label": "반다이 토이 공식 상품 페이지", "url": "https://toy.bandai.co.jp/ja/item/01_21446/"},
    ],
    "stock_guide": {
        "app": "전국 장난감 매장 (일본)",
        "steps": [
            "2026-12-26부터 전국 장난감 매장 등에서 발매",
            "전 10종(시크릿 1종 포함) 랜덤, 어떤 인형이 나올지는 열어봐야 확인",
            "90mm 인형 본체 + 옷·소품 1세트 구성",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.26"],
        ["라인업", "전 10종 (시크릿 1종 포함) 랜덤"],
        ["사이즈", "전고 약 90mm"],
        ["대상 연령", "6세 이상"],
        ["구성", "인형 본체 1체 + 옷·소품 1세트"],
        ["가격", "각 1,760엔 (세금 포함)"],
        ["판매처", "전국 장난감 매장 등"],
    ],
    "note": "2026-12-21 반다이 공식 상품 페이지와 반다이 토이 상품 페이지에서 확인했습니다. 갈아입히기 인형 시리즈 Kawaii Closet의 HELLO KITTY vol.1입니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "카와이클로젯",
    "direct_url": "https://todaykitty.kr/#jp-bandai-kawaii-closet-kitty-vol1",
}

JP_BSP_PHOTOFRAME = {
    "id": "jp-bsp-photoframe-figure-kitty",
    "date": "2026-12-21",
    "date_label": "12.22 등장 · D-1",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "반다이 스피리츠 포토프레임 피규어 ~헬로키티~ (전 1종)",
    "subtitle": "12.22 등장 · 레트로 TV형 포토프레임 + 부속 카드 · 약 12cm · 게임센터 경품",
    "image": "./assets/items/jp-bsp-photoframe-figure-kitty.jpg?v=2026122101",
    "imageCredit": "BANDAI SPIRITS / バンプレスト",
    "store": "전국 게임센터 · 온라인 크레인 (일본)",
    "price": "경품",
    "icon": "📺",
    "link": "https://bsp-prize.jp/item/2855162/",
    "link_label": "반프레스토 공식 상품 페이지",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "반다이 스피리츠", "반프레스토", "프라이즈", "피규어", "포토프레임"],
    "sale_method": "게임센터 경품",
    "sale_note": "전국 게임센터 · 온라인 크레인 · 2026-12-22(화)부터 순차 등장",
    "channel_type": "offline",
    "dday": {"type": "upcoming", "from": "2026-12-22", "label": "등장"},
    "price_table": [
        {"name": "サンリオキャラクターズ フォトフレームフィギュア～ハローキティ～ (전 1종)", "released": "12.22", "price": "경품", "channel": "게임센터"},
    ],
    "channels": [
        {"label": "반프레스토 공식 상품 페이지", "url": "https://bsp-prize.jp/item/2855162/"},
        {"label": "반다이 스피리츠 상품 페이지", "url": "https://www.bandaispirits.co.jp/products/search/detail.php?grp_id=10000&prd_id=2855162"},
    ],
    "stock_guide": {
        "app": "전국 게임센터 (일본)",
        "steps": [
            "2026-12-22(화)부터 전국 게임센터·온라인 크레인에 순차 등장 (점포에 따라 시기 상이)",
            "전 1종 · 약 12cm · 부속 카드 포함",
            "레트로 TV 모양 포토프레임에 사진이나 카드를 넣어 장식",
        ],
        "tip": "게임센터 경품으로 직접 구매는 불가합니다. 일본 현지 매장·온라인 크레인에서 확인하세요.",
    },
    "specs": [
        ["등장", "2026.12.22(화)부터 순차"],
        ["라인업", "전 1종"],
        ["사이즈", "약 12cm"],
        ["구성", "포토프레임 피규어 + 부속 카드"],
        ["가격", "경품 (게임센터)"],
        ["제조", "BANDAI SPIRITS (バンプレスト)"],
    ],
    "note": "2026-12-21 반프레스토 공식 상품 페이지에서 확인했습니다. 레트로 TV 모양 포토프레임 피규어로, 좋아하는 사진이나 카드를 넣어 장식할 수 있습니다. 가격은 별도로 없으며 게임센터 경품입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "포토프레임키티",
    "direct_url": "https://todaykitty.kr/#jp-bsp-photoframe-figure-kitty",
}

JP_OTONAMUSE = {
    "id": "jp-otonamuse-2027-02-kinokuniya-tote",
    "date": "2026-12-21",
    "date_label": "12.25 발매 · D-4",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "otona MUSE 2027년 2월호 부록 키노쿠니야 × 헬로키티 쇼핑 토트백",
    "subtitle": "12.25 발매 · 경량 대형 쇼핑 토트백 47×15×36cm · 양의 해 키티 · 1,890엔",
    "image": "./assets/items/jp-otonamuse-2027-02-kinokuniya-tote.jpg?v=2026122101",
    "imageCredit": "宝島社 / ©2026 SANRIO CO., LTD.",
    "store": "전국 서점 · 온라인 서점 (일본)",
    "price": "1,890엔",
    "icon": "🛍️",
    "link": "https://otonamuse.jp/fashion/279839/",
    "link_label": "otona MUSE 공식 부록 안내 (12.2)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "오토나뮤즈", "키노쿠니야", "토트백", "잡지 부록", "12월 25일"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 서점 · 온라인 서점 · 2026-12-25(금) 발매 (수입 잡지 부록)",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-25", "label": "발매"},
    "price_table": [
        {"name": "otona MUSE 2027년 2월호 [부록] 키노쿠니야×헬로키티 경량 대형 쇼핑 토트백", "released": "12.25", "price": "1,890엔", "channel": "서점·온라인 서점"},
        {"name": "otona MUSE 2027년 2월호 증간호 [부록] 런치 토트 + 보냉·보온 포치 세트", "released": "12.25", "price": "1,980엔", "channel": "서점·온라인 서점"},
    ],
    "channels": [
        {"label": "otona MUSE 공식 부록 안내 (2026.12.02)", "url": "https://otonamuse.jp/fashion/279839/"},
        {"label": "Neowing 상품 페이지", "url": "https://www.neowing.co.jp/product/NEOBK-3128643"},
    ],
    "stock_guide": {
        "app": "일본 서점·온라인 서점",
        "steps": [
            "2026-12-25(금) 전국 서점·온라인 서점에서 otona MUSE 2027년 2월호 발매",
            "부록: KINOKUNIYA 紀ノ国屋×ハローキティ 경량 대형 쇼핑 토트백 (H36×W47×D15cm)",
            "동시 발매 증간호에는 런치 토트 & 보냉·보온 포치 세트가 부록",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 온라인 예약이 조기 품절되는 경우가 있으니 서점 매장도 확인하세요.",
    },
    "specs": [
        ["발매", "2026.12.25(금)"],
        ["부록", "KINOKUNIYA 紀ノ国屋×ハローキティ 경량 대형 쇼핑 토트백"],
        ["사이즈", "H36 × W47(최대) × D15cm"],
        ["가격", "1,890엔 (세금 포함) / 증간호 1,980엔"],
        ["출판", "宝島社"],
        ["특징", "'양이 된 헬로키티(ひつじになっちゃった ハローキティ)' 숨은 그림"],
    ],
    "note": "2026-12-21 otona MUSE 공식 부록 안내(12.2)와 판매 정보에서 확인했습니다. 2027년 2월호 부록으로 키노쿠니야×헬로키티 대형 쇼핑 토트백이 들어갑니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품", "문구·다이어리"],
    "dm_keyword": "오토나뮤즈토트",
    "direct_url": "https://todaykitty.kr/#jp-otonamuse-2027-02-kinokuniya-tote",
}

JP_SEGA_MEZZO = {
    "id": "jp-sega-mezzopiano-kitty-plush",
    "date": "2026-12-21",
    "date_label": "12.25 등장 · D-4",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "세가 mezzo piano × 헬로키티 봉제인형 (L 누이구루미 · 누이구루미 전 4종)",
    "subtitle": "12.25 등장 · 핑크 표범무늬(ヒョウ柄) · L 약 25×16×30cm · 소형 전 4종 · 게임센터 경품",
    "image": "./assets/items/jp-sega-mezzopiano-kitty-plush.jpg?v=2026122101",
    "imageCredit": "©NARUMIYA INTERNATIONAL / ©2026 SANRIO / SEGA",
    "store": "전국 게임센터 (일본)",
    "price": "경품",
    "icon": "🐆",
    "link": "https://segaplaza.jp/prize/B122769/",
    "link_label": "세가 플라자 상품 페이지 (L)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "세가", "mezzo piano", "메조피아노", "봉제인형", "프라이즈", "프린세스"],
    "sale_method": "게임센터 경품",
    "sale_note": "전국 게임센터 · 2026-12-25(금)부터 순차 등장",
    "channel_type": "offline",
    "dday": {"type": "upcoming", "from": "2026-12-25", "label": "등장"},
    "price_table": [
        {"name": "mezzo piano×ハローキティ Lぬいぐるみ (ヒョウ柄ピンク, 전 1종)", "released": "12.25", "price": "경품", "channel": "게임센터"},
        {"name": "mezzo piano×ハローキティ ぬいぐるみ (ヒョウ柄ピンク, 전 4종)", "released": "12.25", "price": "경품", "channel": "게임센터"},
    ],
    "channels": [
        {"label": "세가 플라자 L 누이구루미 상품 페이지", "url": "https://segaplaza.jp/prize/B122769/"},
        {"label": "세가 플라자 누이구루미 상품 페이지", "url": "https://segaplaza.jp/prize/B122770/"},
        {"label": "세가 플라자 등장 캘린더", "url": "https://segaplaza.jp/calendar/"},
    ],
    "stock_guide": {
        "app": "전국 게임센터 (일본)",
        "steps": [
            "2026-12-25(금)부터 전국 게임센터에 순차 등장",
            "L 누이구루미(약 25×16×30cm, 전 1종)와 누이구루미(약 12×8×18cm, 전 4종)",
            "세가 프라이즈 최초의 mezzo piano×헬로키티 콜라보",
        ],
        "tip": "게임센터 경품으로 직접 구매는 불가합니다. 일본 현지 매장·온라인 크레인에서 확인하세요.",
    },
    "specs": [
        ["등장", "2026.12.25(금)부터 순차"],
        ["라인업", "Lぬいぐるみ 全1종 (약 25×16×30cm) · ぬいぐるみ 全4종 (약 12×8×18cm)"],
        ["가격", "경품 (게임센터)"],
        ["브랜드", "mezzo piano × HELLO KITTY"],
        ["제조", "세가 (SEGA)"],
    ],
    "note": "2026-12-21 세가 플라자 상품 페이지에서 확인했습니다. 세가 프라이즈로 나오는 mezzo piano×헬로키티 핑크 표범무늬(ヒョウ柄) 봉제인형 시리즈입니다. 가격은 별도로 없으며 게임센터 경품입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "메조피아노인형",
    "direct_url": "https://todaykitty.kr/#jp-sega-mezzopiano-kitty-plush",
}

NEW_ITEMS = [
    # 최종 순서(위에서부터): 국내 6종(올리브영→29CM 5종) → 일본 10종
    OY_FOODOLOGY,
    CM29_ATHE,
    CM29_SHEARING,
    CM29_LILFANT,
    CM29_SLEEPINGTOWN,
    CM29_HUWA,
    JP_YANUK,
    JP_YAMAKA,
    JP_MORIMOTO_CHARM,
    JP_DOJIMAROLL,
    JP_GOURMANDISE,
    JP_MICROPETS,
    JP_KAWAII_CLOSET,
    JP_BSP_PHOTOFRAME,
    JP_OTONAMUSE,
    JP_SEGA_MEZZO,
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

    data["updated"] = "2026-12-21"
    data["notice"] = "가격·재고·행사 기간은 2026-12-21 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
