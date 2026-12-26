#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-26 10:05 '타 채널 일일 소싱' — 신규 12건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 쥬얼리 8종은 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표·보도 4종은 공식 표시가(엔화)만 옮긴다.

일본 (4)
1) jp-avail-sanrio-20261226 — 아베일 × 산리오 캐릭터즈 신작 굿즈 (12.26 발매)
2) jp-takaratomy-sushi-tomica-sanrio-2026 — 타카라토미 寿司トミカ さんりおきゃらくたぁず (12.26 발매)
3) jp-product-kitty-hairwax-2027 — product × 헬로키티 헤어왁스·오일 3종 (2027.1.15 한정)
4) jp-nitori-nplus-kitty-2-2027 — 니토리 N+ × 헬로키티 2탄 (니토리넷 12.30 13:00 · 매장 2027.1.1)

한국 프리미엄 쥬얼리 (8) — 산리오 헬로키티주얼리 (쥬얼밸리)
5) kr-jewelry-14k-gold-heart-necklace-kitty — 14K골드 하트 목걸이 HLGN050
6) kr-jewelry-14k-gold-double-round-earrings-kitty — 14K골드 더블라운드 귀걸이 HLGE263-P
7) kr-jewelry-lucky-heart-silver-necklace-kitty — 럭키컬렉션 실버 행운 하트 목걸이 HLSN358W
8) kr-jewelry-newheart-silver-heart-ring-earrings-kitty — 뉴하트컬렉션 실버 하트 원터치 귀걸이 HLSE361
9) kr-jewelry-carnelian-silver-ring-earrings-kitty — 원석컬렉션 실버 커넬리언 원터치 귀걸이 HLSE428P2
10) kr-jewelry-wishfulmoon-silver-necklace-kitty — 위시풀문컬렉션 만월 소원 목걸이 HLSN323-P
11) kr-jewelry-nabi-silver-necklace-pink-kitty — 나비컬렉션 실버 목걸이 (핑크) HLSN330P
12) kr-jewelry-silver-ring-earrings-hlse171-kitty — 실버 원터치 귀걸이 HLSE171
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-26"
IMG_VER = "2026122601"

SSG_BRAND_URL = "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"

AVAIL = {
    "id": "jp-avail-sanrio-20261226",
    "date": DATE,
    "date_label": "12.26 발매 · 아베일 매장·시마무라파크",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "아베일 × 산리오 캐릭터즈 신작 굿즈 (블랙&핑크·애니멀·선탠·키구루미 아트)",
    "subtitle": "12.26 발매 · 헬로키티 블랙&핑크 아트·애니멀 프린트·선탠 아트·헬로키티&쿠로미 키구루미 아트 · 429~3,850엔 · 온라인은 12:00부터",
    "image": f"./assets/items/jp-avail-sanrio-20261226.jpg?v={IMG_VER}",
    "imageCredit": "© 2026 SANRIO CO., LTD.",
    "store": "아베일 매장 · 시마무라파크 (일본)",
    "price": "429~3,850엔",
    "icon": "🖤",
    "link": "https://www.sanrio.co.jp/news/goods/mx-avail-20261218/",
    "link_label": "산리오 공식 발매 안내 (12.18)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "아베일", "アベイル", "しまむら", "크로미", "12월 26일", "콜라보", "잡화"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-26(토) 아베일 매장 발매 · 시마무라파크 온라인은 같은 날 12:00~ · KYOTO 매장 제외 · 일부 제외 1인 1점",
    "channel_type": "both",
    "dday": {"type": "ongoing", "from": "2026-12-26"},
    "price_table": [
        {"name": "블랙&핑크 아트 마스코트 참·커버 베개·원형 쿠션·수납 박스", "released": "12.26", "price": "1,650~2,750엔", "channel": "아베일 매장·시마무라파크"},
        {"name": "애니멀 프린트 2WAY 토트·숄더백·퀼트 토트", "released": "12.26", "price": "각 3,850엔", "channel": "아베일 매장·시마무라파크"},
        {"name": "키구루미 아트 수납 박스·매트·트래블 케이스", "released": "12.26", "price": "1,650~1,980엔", "channel": "아베일 매장·시마무라파크"},
        {"name": "후와 클리어 PVC 마스코트 (산리오 캐릭터즈)", "released": "12.26", "price": "858엔", "channel": "아베일 매장·시마무라파크"},
        {"name": "선탠 아트 마스코트 참·코인케이스·헤어밴드", "released": "12.26", "price": "1,419~2,750엔", "channel": "아베일 매장·시마무라파크"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/mx-avail-20261218/"},
    ],
    "stock_guide": {
        "app": "아베일 (일본)",
        "steps": [
            "2026-12-26(토) 전국 아베일 매장에서 발매, 같은 날 12:00부터 시마무라파크 온라인스토어에서도 판매",
            "헬로키티 블랙&핑크 아트·애니멀 프린트·선탠 아트, 헬로키티&쿠로미 키구루미 아트 4개 라인 중심",
            "일부 상품 제외 1상품명당 1인 1점 한정 · KYOTO 매장 대상 제외",
        ],
        "tip": "가격 범위는 보도(온가챠·콜라보팬) 기준 세금 포함 엔화입니다. 상세 품목은 산리오 공식 안내 이미지를 확인하세요.",
    },
    "specs": [
        ["발매", "2026-12-26(토) · 아베일 매장, 시마무라파크 12:00~"],
        ["라인업", "헬로키티 블랙&핑크 아트 / 애니멀 프린트 / 선탠 아트 / 헬로키티&쿠로미 키구루미 아트 / 아베일 한정 아트"],
        ["가격", "429~3,850엔 (세금 포함 · 보도 기준)"],
        ["판매처", "아베일 매장 · 시마무라파크 (온라인스토어)"],
        ["구매 제한", "일부 상품 제외 1인 1점 · KYOTO 매장 제외"],
    ],
    "note": "2026-12-18 산리오 공식 발매 안내에서 확인했습니다. 아베일이 12.26(토) 발매하는 산리오 캐릭터즈 신작으로, 헬로키티 블랙&핑크 아트를 중심으로 애니멀 프린트·선탠 아트·키구루미 아트·아베일 한정 아트가 나옵니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티아베일",
    "direct_url": "https://todaykitty.kr/#jp-avail-sanrio-20261226",
}

SUSHI = {
    "id": "jp-takaratomy-sushi-tomica-sanrio-2026",
    "date": DATE,
    "date_label": "12.26 발매 · 전국 완구점·EC",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "타카라토미 寿司トミカ さんりおきゃらくたぁず (전 6종 · 헬로키티=마구로)",
    "subtitle": "12.26 발매 · 초밥 모양 미니카로 변신한 산리오 캐릭터 6종 · 헬로키티(마구로)·마이멜로디(연어)·시나모롤(새우) · 각 1,100엔",
    "image": f"./assets/items/jp-takaratomy-sushi-tomica-sanrio-2026.jpg?v={IMG_VER}",
    "imageCredit": "© 2026 SANRIO CO., LTD. APPROVAL NO.L670577 / © TOMY",
    "store": "전국 완구점·가전 양판점 · EC사이트 · 타카라토미 몰 (일본)",
    "price": "각 1,100엔",
    "icon": "🍣",
    "link": "https://www.takaratomy.co.jp/products/tomica/sp/sushi_sanrio/",
    "link_label": "다카라토미 공식 상품 페이지",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "トミカ", "토미카", "寿司トミカ", "다카라토미", "미니카", "12월 26일"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-26 발매 · 전국 완구점·가전 양판점·EC사이트·타카라토미 몰 · 전 6종 중 랜덤 1종",
    "channel_type": "both",
    "dday": {"type": "ongoing", "from": "2026-12-26"},
    "price_table": [
        {"name": "寿司トミカ さんりおきゃらくたぁず (1개입 · 전 6종 랜덤)", "released": "12.26", "price": "각 1,100엔", "channel": "완구점·EC"},
        {"name": "6개입 BOX (6,600엔 · 중복 가능)", "released": "12.26", "price": "6,600엔", "channel": "완구점·EC"},
    ],
    "channels": [
        {"label": "다카라토미 공식 상품 페이지", "url": "https://www.takaratomy.co.jp/products/tomica/sp/sushi_sanrio/"},
        {"label": "소개 기사 (TOY PEOPLE 12.21)", "url": "https://www.toy-people.com/jp/?p=117971"},
    ],
    "stock_guide": {
        "app": "타카라토미 몰 (일본)",
        "steps": [
            "12/26부터 전국 완구점·가전 양판점·EC사이트·타카라토미 몰에서 판매",
            "헬로키티(마구로)·마이멜로디(연어)·시나모롤(새우)·구데타마(달걀)·바드바츠마루(연어알)·케록케로케로피(오징어) 전 6종",
            "랜덤 1종입 · 6개입 BOX도 있으나 전 종이 다 들지 않을 수 있음",
        ],
        "tip": "가격은 다카라토미 공식 표시가(세금 포함 엔화)입니다. 초밥 접시는 토미카 전용이라 식용으로 쓸 수 없습니다.",
    },
    "specs": [
        ["발매", "2026-12-26 (다카라토미 공식 2026년 12월 발매)"],
        ["라인업", "헬로키티(마구로) · 마이멜로디(연어) · 시나모롤(새우) · 구데타마(달걀) · 바드바츠마루(연어알) · 케로케로케로피(오징어) 전 6종"],
        ["가격", "각 1,100엔 (세금 포함) · 6개입 BOX 6,600엔"],
        ["구성", "본체 1 · 초밥 접시 1 (캐릭터별 다른 그림)"],
        ["특징", "초밥 모양 토미카 · 간장에 절인 듯한 갈색 타이어"],
        ["판매처", "전국 완구점·가전 양판점·EC사이트·타카라토미 몰"],
    ],
    "note": "2026-12-26 타카라토미 공식 상품 페이지에서 확인했습니다. 토미카의 초밥 시리즈 '寿司トミカ'에 산리오 캐릭터즈가 등장하며, 헬로키티는 마구로 초밥으로 나옵니다. 12월 26일 발매, 전 6종 랜덤입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티스시토미카",
    "direct_url": "https://todaykitty.kr/#jp-takaratomy-sushi-tomica-sanrio-2026",
}

PRODUCT = {
    "id": "jp-product-kitty-hairwax-2027",
    "date": DATE,
    "date_label": "2027.1.15 한정 발매 · D-20",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "product × 헬로키티 헤어왁스·오일 3종 (헤어왁스·라스팅 왁스·라스팅 오일)",
    "subtitle": "2027.1.15 한정 발매 · 오가닉 헤어케어 브랜드 'product' 첫 헬로키티 콜라보 · 2,178~2,750엔",
    "image": f"./assets/items/jp-product-kitty-hairwax-2027.jpg?v={IMG_VER}",
    "imageCredit": "© 2026 SANRIO CO., LTD. / product (KOKOBUY)",
    "store": "product 공식 온라인스토어 · Cosme Kitchen · Biople 등 (일본)",
    "price": "2,178~2,750엔",
    "icon": "🧴",
    "link": "https://prtimes.jp/main/html/rd/p/000000312.000033942.html",
    "link_label": "product 공식 발표 (PR TIMES 12.25)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "product", "ザ・プロダクト", "헤어왁스", "헤어오일", "콜라보", "한정"],
    "sale_method": "온·오프라인",
    "sale_note": "2027-01-15(금) 수량 한정 발매 · product 공식 온라인스토어, Cosme Kitchen, Biople, Biop, 전국 버라이어티숍, 마츠키요·코코카라파인 그룹",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-15", "label": "발매"},
    "price_table": [
        {"name": "ザ・プロダクト ヘアワックス ハローキティ (탠저린 오렌지 향)", "released": "2027.1.15", "price": "2,178엔", "channel": "product 공식몰·드럭스토어"},
        {"name": "ザ・プロダクト ラスティングワックス ハローキティ (오렌지 아이스티 향)", "released": "2027.1.15", "price": "2,420엔", "channel": "product 공식몰·드럭스토어"},
        {"name": "ザ・プロダクト ラスティングオイル ハローキティ (오렌지 아이스티 향)", "released": "2027.1.15", "price": "2,750엔", "channel": "product 공식몰·드럭스토어"},
    ],
    "channels": [
        {"label": "product 공식 발표 (PR TIMES 2026.12.25)", "url": "https://prtimes.jp/main/html/rd/p/000000312.000033942.html"},
        {"label": "소개 (kawaiiナビ 12.25)", "url": "https://kawaii.navilly.com/info/the-product-hello-kitty-hair-wax-20270115/"},
        {"label": "ザ・プロダクト ヘアワックス ハローキティ", "url": "https://theproduct.jp/products/wax_kitty"},
    ],
    "stock_guide": {
        "app": "product 공식 온라인스토어 (일본)",
        "steps": [
            "2027-01-15(금) 수량 한정 발매 — 없어지면 조기 종료",
            "product 공식 온라인스토어, Cosme Kitchen, Biople, Biop 매장·WEB STORE, 전국 버라이어티숍, 마츠키요·코코카라파인 그룹 매장에서 판매",
            "헤어왁스·라스팅 왁스·라스팅 오일 3종, 각각 다른 헬로키티 패키지",
        ],
        "tip": "가격은 공식 발표 표시가(세금 포함 엔화)입니다. 매장별 입고 상황이 다를 수 있어 공식 온라인스토어 안내를 확인하세요.",
    },
    "specs": [
        ["발매", "2027-01-15(금) 수량 한정"],
        ["브랜드", "product (ザ・プロダクト · KOKOBUY / 오ンワード그룹)"],
        ["라인업", "헤어왁스 2,178엔 · 라스팅 왁스 2,420엔 · 라스팅 오일 2,750엔 (세금 포함)"],
        ["향", "헤어왁스 탠저린 오렌지 / 라스팅 왁스·오일 오렌지 아이스티"],
        ["판매처", "product 공식 온라인스토어 · Cosme Kitchen · Biople · Biop · 마츠키요·코코카라파인 그룹 등"],
    ],
    "note": "2026-12-25 product 공식 발표(PR TIMES)에서 확인했습니다. 오가닉 헤어케어 브랜드 product가 헬로키티와 처음 하는 콜라보로, 헤어왁스·라스팅 왁스·라스팅 오일 3종에 각각 다른 헬로키티 패키지를 적용해 2027년 1월 15일 수량 한정으로 냅니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["뷰티·스킨케어"],
    "dm_keyword": "키티헤어왁스",
    "direct_url": "https://todaykitty.kr/#jp-product-kitty-hairwax-2027",
}

NPLUS = {
    "id": "jp-nitori-nplus-kitty-2-2027",
    "date": DATE,
    "date_label": "니토리넷 12.30 13:00 · 매장 2027.1.1",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "니토리 N+ × 헬로키티 2탄 (니트 풀오버·기모 풀오버·니트 카디건 + 겨울 소품)",
    "subtitle": "니토리넷 12.30 13:00 · N+ 매장 2027.1.1 · 헬로키티와 아기양 '피피' 디자인 · 1,990~4,990엔",
    "image": f"./assets/items/jp-nitori-nplus-kitty-2-2027.jpg?v={IMG_VER}",
    "imageCredit": "© 2026 SANRIO CO., LTD. / N+ (ニトリ)",
    "store": "니토리넷 · 전국 N+ 매장 (일본)",
    "price": "1,990~4,990엔",
    "icon": "🧶",
    "link": "https://prtimes.jp/main/html/rd/p/000001846.000073913.html",
    "link_label": "니토리 N+ 공식 발표 (PR TIMES 12.24)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "니토리", "N+", "ニトリ", "니트", "가디건", "콜라보"],
    "sale_method": "온·오프라인",
    "sale_note": "니토리넷 2026-12-30(수) 13:00~ · N+ 매장 2027-01-01(금)~ · 헬로키티와 아기양 '피피(フィーフィー)' 디자인 · S/M/L",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-30", "label": "온라인 판매"},
    "price_table": [
        {"name": "헬로키티 니트 풀오버 (아이보리·라이트그레이 · S/M/L)", "released": "12.30", "price": "3,990엔", "channel": "니토리넷·N+ 매장"},
        {"name": "헬로키티 기모 풀오버 (라이트그레이·네이비 · S/M/L)", "released": "12.30", "price": "3,990엔", "channel": "니토리넷·N+ 매장"},
        {"name": "헬로키티 니트 카디건 (아이보리·라이트그레이 · S/M/L)", "released": "12.30", "price": "4,990엔", "channel": "니토리넷·N+ 매장"},
        {"name": "헬로키티 머플러 (네이비·아이보리)", "released": "12.30", "price": "2,990엔", "channel": "니토리넷·N+ 매장"},
        {"name": "헬로키티 바라클라바 (네이비·라이트그레이)", "released": "12.30", "price": "2,490엔", "channel": "니토리넷·N+ 매장"},
        {"name": "헬로키티 암워머 / 레그워머", "released": "12.30", "price": "각 1,990엔", "channel": "니토리넷·N+ 매장"},
    ],
    "channels": [
        {"label": "니토리 N+ 공식 발표 (PR TIMES 2026.12.24)", "url": "https://prtimes.jp/main/html/rd/p/000001846.000073913.html"},
        {"label": "N+ 헬로키티 특집 페이지", "url": "https://www.nitori-net.jp/ec/brands/nplus/feature/hellokitty/"},
        {"label": "소개 (kawaiiナビ 12.24)", "url": "https://kawaii.navilly.com/info/nitori-nplus-hello-kitty-collab-2-20270101/"},
    ],
    "stock_guide": {
        "app": "니토리넷 (일본)",
        "steps": [
            "니토리넷은 2026-12-30(수) 13:00부터, 전국 N+ 매장은 2027-01-01(금)부터 판매",
            "웨어 3종(니트 풀오버·기모 풀오버·니트 카디건)과 겨울 소품 4종(머플러·바라클라바·암워머·레그워머)",
            "헬로키티와 아기양 '피피'가 나란히 있는 디자인 · S/M/L",
        ],
        "tip": "가격은 공식 발표 표시가(세금 포함 엔화)입니다. 점포별 재고가 다를 수 있습니다.",
    },
    "specs": [
        ["발매", "니토리넷 2026-12-30(수) 13:00 · N+ 매장 2027-01-01(금)"],
        ["브랜드", "N+ (エヌプラス · 니토리그룹)"],
        ["ウェア", "니트 풀오버 3,990엔 · 기모 풀오버 3,990엔 · 니트 카디건 4,990엔 (S/M/L)"],
        ["소품", "머플러 2,990엔 · 바라클라바 2,490엔 · 암워머·레그워머 각 1,990엔"],
        ["판매처", "니토리넷 · 전국 N+ 매장"],
    ],
    "note": "2026-12-24 니토리 N+ 공식 발표(PR TIMES)에서 확인했습니다. 2026년 9월 1탄에 이은 헬로키티 콜라보 2탄으로, 헬로키티와 아기양 '피피'가 함께 있는 겨울 디자인입니다. 니토리넷 12.30 13:00, 매장 2027.1.1 판매 시작입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티니트",
    "direct_url": "https://todaykitty.kr/#jp-nitori-nplus-kitty-2-2027",
}


def jewelry(id_, title, subtitle, link, code, kind, material, size, dm, note, tags,
             credit="산리오 헬로키티주얼리 (쥬얼밸리) / 신세계몰·현대Hmall", store="현대Hmall·신세계몰 (온라인)",
             channels=None, label="현대Hmall 상품 페이지", extra_specs=None, icon="💍", img=None):
    specs = [
        ["종류", kind],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", material],
    ]
    if size:
        specs.append(["치수", size])
    specs += [
        ["품번", code],
        ["제조국", "중국"],
        ["판매처", store.replace(" (온라인)", "")],
        ["가격", "판매처 확인"],
    ]
    if extra_specs:
        specs = extra_specs + specs
    if channels is None:
        channels = [{"label": label, "url": link}, {"label": "신세계몰 헬로키티 브랜드관", "url": SSG_BRAND_URL}]
    return {
        "id": id_,
        "date": DATE,
        "date_label": "상시 판매 · 12.26 확인",
        "badge": "프리미엄 쥬얼리",
        "category": "패션·언더웨어",
        "title": title,
        "subtitle": subtitle,
        "image": img or f"./assets/items/{id_}.jpg?v={IMG_VER}",
        "imageCredit": credit,
        "store": store,
        "price": "판매처 확인",
        "icon": icon,
        "link": link,
        "link_label": label,
        "affiliate_links": {},
        "tags": tags,
        "sale_method": "온라인 판매",
        "sale_note": f"{store.replace(' (온라인)', '')} 온라인 판매 · 품번 {code}",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [],
        "channels": channels,
        "stock_guide": {
            "app": "현대Hmall · 신세계몰" if "hmall" in link else "신세계쇼핑 · 신세계몰",
            "steps": [
                f"판매처에서 '헬로키티주얼리' 또는 품번 {code}를 검색",
                subtitle,
                "상품 페이지에서 재고·가격·배송 일정 확인",
            ],
            "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
        },
        "specs": specs,
        "note": note,
        "content_type": "sale",
        "role": "revenue",
        "season_themes": ["연말 선물"],
        "curation_themes": ["패션·소품"],
        "dm_keyword": dm,
        "direct_url": f"https://todaykitty.kr/#{id_}",
    }


KR_14K_NECK = jewelry(
    "kr-jewelry-14k-gold-heart-necklace-kitty",
    "산리오 헬로키티주얼리 14K골드 하트 목걸이 HLGN050",
    "프리미엄 14K 골드 하트 펜던트 목걸이 · 헬로키티 각인 하트 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637574",
    "HLGN050", "목걸이", "14K 골드", "하트 펜던트",
    "키티14k목걸이",
    "2026-12-26 현대Hmall 모바일 상품 페이지와 신세계몰 헬로키티 브랜드관에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 하트 목걸이로, 고가 프리미엄 라인입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "하트", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 하트 펜던트 · 헬로키티 각인"]],
)

KR_14K_EAR = jewelry(
    "kr-jewelry-14k-gold-double-round-earrings-kitty",
    "산리오 헬로키티주얼리 14K골드 더블라운드 귀걸이 HLGE263-P",
    "프리미엄 14K 골드 더블 라운드 귀걸이 · 핑크톤 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637056",
    "HLGE263-P", "귀걸이", "14K 골드", "더블 라운드",
    "키티14k귀걸이",
    "2026-12-26 현대Hmall 모바일 상품 페이지와 신세계몰 헬로키티 브랜드관에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 더블라운드 귀걸이(P)입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "라운드", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 더블 라운드 · 핑크톤"]],
)

KR_LUCKY = jewelry(
    "kr-jewelry-lucky-heart-silver-necklace-kitty",
    "산리오 헬로키티주얼리 럭키컬렉션 실버 행운 하트 목걸이 HLSN358W",
    "프리미엄 925 실버 행운 하트 목걸이 · 헬로키티 펜던트 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965127",
    "HLSN358W", "목걸이", "925 실버", "행운 하트 펜던트",
    "키티행운하트",
    "2026-12-26 현대Hmall 모바일 상품 페이지와 신세계몰 헬로키티 브랜드관에서 확인했습니다. 산리오 헬로키티주얼리 럭키컬렉션의 실버 행운 하트 목걸이입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "925실버", "행운", "하트", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "행운 하트 펜던트 · 925 실버"]],
)

KR_NEWHEART = jewelry(
    "kr-jewelry-newheart-silver-heart-ring-earrings-kitty",
    "산리오 헬로키티주얼리 뉴하트컬렉션 실버 하트 원터치 귀걸이 HLSE361",
    "프리미엄 925 실버 하트 원터치 귀걸이 · 뉴하트컬렉션 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965224",
    "HLSE361", "귀걸이", "925 실버", "하트 원터치",
    "키티뉴하트귀걸이",
    "2026-12-26 현대Hmall 모바일 상품 페이지와 신세계몰 헬로키티 브랜드관에서 확인했습니다. 산리오 헬로키티주얼리 뉴하트컬렉션의 실버 하트 원터치 귀걸이입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "925실버", "하트", "원터치", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "하트 모티프 원터치 타입 · 925 실버"]],
)

KR_CARNELIAN = jewelry(
    "kr-jewelry-carnelian-silver-ring-earrings-kitty",
    "산리오 헬로키티주얼리 원석컬렉션 실버 커넬리언 원터치 귀걸이 HLSE428P2",
    "프리미엄 925 실버 커넬리언 원석 원터치 귀걸이 · 원석컬렉션 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249966068",
    "HLSE428P2", "귀걸이", "925 실버 · 커넬리언 원석", "원터치",
    "키티커넬리언",
    "2026-12-26 현대Hmall 모바일 상품 페이지와 신세계몰 헬로키티 브랜드관에서 확인했습니다. 산리오 헬로키티주얼리 원석컬렉션의 실버 커넬리언 원터치 귀걸이입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "925실버", "커넬리언", "원석", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "커넬리언(홍옥) 원석 포인트 · 원터치"]],
)

KR_WISH = jewelry(
    "kr-jewelry-wishfulmoon-silver-necklace-kitty",
    "산리오 헬로키티주얼리 위시풀문컬렉션 만월 소원 목걸이 HLSN323-P",
    "프리미엄 실버 만월(초승달) 소원 목걸이 · 헬로키티 & 스타 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965096",
    "HLSN323-P", "목걸이", "실버 (상품 페이지 확인)", "만월(초승달) 펜던트",
    "키티소원목걸이",
    "2026-12-26 현대Hmall 모바일 상품 페이지와 신세계몰 헬로키티 브랜드관에서 확인했습니다. 산리오 헬로키티주얼리 위시풀문컬렉션의 만월 소원 목걸이(P)입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "실버", "소원", "만월", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "만월(초승달) 펜던트 · 헬로키티 & 스타 모티프"]],
)

KR_NABI_PINK = jewelry(
    "kr-jewelry-nabi-silver-necklace-pink-kitty",
    "산리오 헬로키티주얼리 나비컬렉션 실버 목걸이 (핑크) HLSN330P",
    "프리미엄 925 실버(핑크 도금) 나비 목걸이 · 메인 9.8×8mm · 신세계쇼핑",
    "https://m.shinsegaetvshopping.com/display/detail/1003502218",
    "HLSN330P", "목걸이", "925 Silver(핑크특수도금), C.Z(화이트) / SILVER 92.5%", "키티 9.8×8mm · 총장 42cm(39cm 고리)",
    "키티나비목걸이",
    "2026-12-26 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 나비컬렉션의 925 실버(핑크 도금) 헬로키티 얼굴 목걸이 HLSN330P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "925실버", "나비", "핑크", "프리미엄", "쥬얼리"],
    store="신세계쇼핑·신세계몰 (온라인)", label="신세계쇼핑 상품 페이지",
    channels=[{"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003502218"},
              {"label": "신세계몰 헬로키티 브랜드관", "url": SSG_BRAND_URL}],
    credit="산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
)

KR_HLSE171 = jewelry(
    "kr-jewelry-silver-ring-earrings-hlse171-kitty",
    "산리오 헬로키티주얼리 실버 원터치 귀걸이 HLSE171",
    "프리미엄 925 실버(핑크 도금) 헬로키티 얼굴 원터치 귀걸이 · 메인 10×21.5mm · 신세계쇼핑",
    "https://m.shinsegaetvshopping.com/display/detail/1003500702",
    "HLSE171", "귀걸이", "925 Silver(핑크특수도금), C.Z", "메인 10×21.5mm",
    "키티원터치귀걸이",
    "2026-12-26 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 실버 원터치 귀걸이 HLSE171입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "925실버", "원터치", "프리미엄", "쥬얼리"],
    store="신세계쇼핑·신세계몰 (온라인)", label="신세계쇼핑 상품 페이지",
    channels=[{"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003500702"},
              {"label": "신세계몰 헬로키티 브랜드관", "url": SSG_BRAND_URL}],
    credit="산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
)

NEW_ITEMS = [
    AVAIL,
    SUSHI,
    PRODUCT,
    NPLUS,
    KR_14K_NECK,
    KR_14K_EAR,
    KR_LUCKY,
    KR_NEWHEART,
    KR_CARNELIAN,
    KR_WISH,
    KR_NABI_PINK,
    KR_HLSE171,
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
    data["notice"] = "가격·재고·행사 기간은 2026-12-26 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
