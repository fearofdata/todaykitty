#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-29 10:05 '타 채널 일일 소싱' — 신규 27건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내(무신사·현대Hmall 쥬얼리)는 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표·보도 7건은 공식 표시가(세금 포함 엔화)만 옮긴다.

일본·해외 신상/콜라보 (7)
1) jp-franckmuller-kitty-watch-2027 — 프랑크 뮐러 × 헬로키티 「トノウ カーベックス ハローキティ」 한정 시계 (25본 한정·267만 3,000엔, 긴자 미츠코시 팝업 2027.1.6~12)
2) jp-breeze-sanrio-sagara-longtee-2027 — BREEZE × 산리오 캐릭터즈 유아동 사가라 와펜 롱티 6종 (2027.1.1)
3) jp-sanrio-shop-fortunes-2027 — 산리오샵 2027 新春初売り シークレットふぉーちゅんず A·B·C (2027.1.1)
4) jp-chibittomo-yukinosei-resale-2027 — 산리오 캐릭터즈 시크릿 ちびっとも 키홀더 雪の精 재판매 (2027.1.1)
5) jp-shimamura-sanrio-2027-hitsuji — 시마무라 × 산리오 캐릭터즈 2027 신작 (干支 未 + 시나모롤 25주년, 2027.1.1)
6) jp-skater-diecut-shamoji-kitty-2026 — 스케이터 다이컷 주걱 헬로키티 (12.25 발매)
7) jp-gourmandise-charging-dock-kitty-2026 — 구르망디즈 산리오 캐릭터즈 Type-C 대응 마스코트 충전 스테이션 독 (12.29 발매)

국내 (1)
8) musinsa-pleuvoir-kitty-linen-spray-2026 — 플르부아 × 헬로키티 린넨 스프레이 170mL (4종 중 택1) (무신사 기획전 12.28~1.3)

프리미엄 쥬얼리 (19) — 현대Hmall 산리오 헬로키티주얼리
9)  kr-jewelry-14k-gold-necklace-hlgn301-kitty — 14K골드 목걸이 HLGN301
10) kr-jewelry-14k-gold-ribbon-necklace-hlgn302-kitty — 14K골드 리본 목걸이 HLGN302
11) kr-jewelry-14k-gold-ribbon-necklace-hlgn048-kitty — 14K골드 리본 목걸이 HLGN048
12) kr-jewelry-14k-gold-necklace-hlgn252p-kitty — 14K골드 목걸이 HLGN252-P
13) kr-jewelry-14k-gold-pearl-chain-necklace-hlgn310p-kitty — 14K골드 진주 체인 키티 포인트 목걸이 HLGN310-P
14) kr-jewelry-14k-gold-pearl-pin-earrings-hlge317p-kitty — 14K골드 시그니쳐 포인트 진주 침 귀걸이 HLGE317-P
15) kr-jewelry-14k-gold-long-earrings-hlge249p-kitty — 14K골드 롱귀걸이 HLGE249-P
16) kr-jewelry-14k-gold-signature-piercing-hlge257p1-kitty — 시그니처 14K골드 피어싱(외짝) HLGE257-P-1
17) kr-jewelry-signature-silver-enamel-ring-earrings-hlse332w-kitty — 시그니처 실버 에나멜 원터치 링 귀걸이 HLSE332W
18) kr-jewelry-signature-silver-enamel-necklace-hlsn332w-kitty — 시그니처 실버 에나멜 목걸이 HLSN332W
19) kr-jewelry-signature-silver-enamel-kids-necklace-hlsn366-kitty — 시그니처 실버 에나멜 미아방지 목걸이 HLSN366 (각인)
20) kr-jewelry-lucky-silver-key-necklace-hlsn357p-kitty — 럭키컬렉션 실버 행운 열쇠 목걸이 2종 택1 HLSN357P
21) kr-jewelry-silver-necklace-hlsn431p-kitty — 실버 목걸이 HLSN431P
22) kr-jewelry-silver-yuhwa-ring-earrings-hlse380-kitty — 실버 유화 원터치 귀걸이 HLSE380
23) kr-jewelry-silver-coin-necklace-hlsn378-kitty — 실버 코인 목걸이 HLSN378
24) kr-jewelry-newheart-signature-silver-earrings-hlse364-kitty — 뉴하트컬렉션 시그니쳐 실버 귀걸이 HLSE364
25) kr-jewelry-heart-silver-necklace-hlsn294p-kitty — 하트컬렉션 실버 목걸이 HLSN294-P
26) kr-jewelry-heart-necklace-hlsn292p-kitty — 하트컬렉션 목걸이 HLSN292-P
27) kr-jewelry-signature-silver-earrings-hlse179p-kitty — 시그니처 실버 귀걸이 HLSE179-P

    python3 tools/apply_1229_sourcing.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-29"
IMG_VER = "2026122901"

SSG_BRAND_URL = "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"


def jp_item(**kw):
    base = {
        "date": DATE,
        "badge": "일본 현지",
        "category": "글로벌",
        "affiliate_links": {},
        "content_type": "global",
        "role": "bait",
        "season_themes": ["연말 선물"],
        "curation_themes": ["패션·소품"],
    }
    base.update(kw)
    base["image"] = f"./assets/items/{base['id']}.jpg?v={IMG_VER}"
    base["direct_url"] = f"https://todaykitty.kr/#{base['id']}"
    return base


# ---------------------------------------------------------------- 1. FRANCK MULLER
FM = jp_item(
    id="jp-franckmuller-kitty-watch-2027",
    badge="일본 현지",
    category="글로벌",
    date_label="2027.1.6 팝업 · 한정 시계",
    title="프랑크 뮐러 × 헬로키티 「トノウ カーベックス ハローキティ」 한정 시계 (25본 한정)",
    subtitle="프리미엄 스위스 시계 프랑크 뮐러 × 헬로키티 · 스테인리스×다이아몬드 각 25본 한정 · 각 267만 3,000엔 · 긴자 미츠코시 팝업 2027.1.6~12",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L673861 / FRANCK MULLER",
    store="프랑크 뮐러 공식 · 긴자 미츠코시 본관 1층 (일본)",
    price="각 267만 3,000엔 (세금 포함)",
    icon="⌚",
    link="https://prtimes.com/main/html/rd/p/000000245.000024828.html",
    link_label="PR TIMES (12.28)",
    tags=["일본", "산리오", "헬로키티", "프랑크뮐러", "FRANCK MULLER", "시계", "고급시계", "다이아몬드", "한정", "팝업", "콜라보"],
    sale_method="현장 판매",
    sale_note="2027-01-06(수)~12(화) 긴자 미츠코시 본관 1층 'ザ・ステージ' 팝업 · 스테인리스 스틸×다이아몬드 각 25본 한정 · 가격은 공식 발표 표시가",
    channel_type="offline",
    dday={"type": "upcoming", "from": "2027-01-06", "label": "팝업"},
    price_table=[
        {"name": "トノウ カーベックス ハローキティ 銀座三越先行発売モデル (일본 전통미 디자인)", "released": "2027.1.6", "price": "267만 3,000엔", "channel": "긴자 미츠코시"},
        {"name": "프랑크 뮐러 ハローキティ コレクション 3디자인 (1970년대·도쿄 스트리트·사쿠라)", "released": "2027.1.6", "price": "각 267만 3,000엔", "channel": "긴자 미츠코시"},
    ],
    channels=[
        {"label": "PR TIMES (2026.12.28)", "url": "https://prtimes.com/main/html/rd/p/000000245.000024828.html"},
        {"label": "프랑크 뮐러 재팬 공식 (12.28)", "url": "https://franckmuller-japan.com/blogs/news/hello-kitty-ginza-mitsukoshi-popup"},
        {"label": "ORICON NEWS (12.28)", "url": "https://www.oricon.co.jp/news/2502947/full/"},
    ],
    stock_guide={
        "app": "긴자 미츠코시 본관 1층 ザ・ステージ (일본)",
        "steps": [
            "2027-01-06(수)~12(화) 긴자 미츠코시 본관 1층 'ザ・ステージ'에서 팝업 개최",
            "스테인리스 스틸×다이아몬드 모델 각 25본 한정 · 가격은 공식 표시가(세금 포함 엔화)",
            "문의: 프랑크 뮐러 재팬 03-3562-1111 (긴자 미츠코시 대표)",
        ],
        "tip": "한정 수량이라 조기 소진될 수 있습니다. 재고·구입 방법은 공식 안내에서 확인하세요.",
    },
    specs=[
        ["발매", "2027-01-06(수) 긴자 미츠코시 팝업 ~ 2027-01-12(화)"],
        ["브랜드", "프랑크 뮐러 (FRANCK MULLER) × 산리오 헬로키티"],
        ["모델", "トノウ カーベックス ハローキティ (Tonnea Curvex Hello Kitty)"],
        ["소재", "스테인리스 스틸 × 다이아몬드"],
        ["한정", "각 25본 한정 (긴자 미츠코시 선행 모델 + 3디자인)"],
        ["가격", "각 267만 3,000엔 (세금 포함)"],
        ["테마", "「時をやさしく味方に」"],
        ["판매처", "긴자 미츠코시 본관 1층 ザ・ステージ (일본)"],
    ],
    note="2026-12-28 프랑크 뮐러 공식 발표·PR TIMES 보도에서 확인했습니다. 스위스 하이엔드 시계 브랜드 프랑크 뮐러가 헬로키티와 낸 'トノウ カーベックス ハローキティ' 컬렉션으로, 스테인리스 스틸×다이아몬드 모델을 각 25본 한정으로 2027년 1월 6일~12일 긴자 미츠코시 팝업에서 선행 판매합니다. 가격은 공식 발표 표시가(세금 포함 엔화)입니다.",
    curation_themes=["패션·소품"],
    dm_keyword="키티프랑크뮐러",
)

# ---------------------------------------------------------------- 2. BREEZE
BREEZE = jp_item(
    id="jp-breeze-sanrio-sagara-longtee-2027",
    date_label="2027.1.1 발매 · D-3",
    title="BREEZE × 산리오 캐릭터즈 유아동 사가라 와펜 롱티 6종 (헬로키티 포함)",
    subtitle="2027.1.1 발매 · 키즈 아동복 BREEZE · 6캐릭터(헬로키티 포함)·6사이즈(90~140cm) · 각 2,530엔",
    imageCredit="© 2026 SANRIO CO., LTD. / F・O・インターナショナル",
    store="전국 BREEZE 취급점 · F.O.Online Store (일본)",
    price="각 2,530엔 (세금 포함)",
    icon="👕",
    link="https://www.sanrio.co.jp/news/goods/mx-breeze-20261228/",
    link_label="산리오 공식 뉴스 (12.28)",
    tags=["일본", "산리오", "헬로키티", "BREEZE", "브리즈", "아동복", "롱티", "사가라", "와펜", "키즈"],
    sale_method="온·오프라인",
    sale_note="2027-01-01(금·공휴일) 발매 · 전국 BREEZE 취급점·F.O.Online Store · 일부 매장 연초 휴점 시 다음 영업일부터 · 사이즈 90~140cm",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    price_table=[],
    channels=[
        {"label": "산리오 공식 뉴스 (2026.12.28)", "url": "https://www.sanrio.co.jp/news/goods/mx-breeze-20261228/"},
        {"label": "kawaiiナビ (12.28)", "url": "https://kawaii.navilly.com/info/breeze-sanrio-sagara-wappen-long-tee-20270101/"},
    ],
    stock_guide={
        "app": "BREEZE 취급점 · F.O.Online Store (일본)",
        "steps": [
            "2027-01-01(금·공휴일)부터 전국 BREEZE 취급점과 F.O.Online Store에서 판매",
            "라인업: 폼폼푸린·크로미·바드바츠마루·헬로키티·시나모롤·리틀트윈스타즈 6종",
            "사이즈 90/100/110/120/130/140cm · 각 2,530엔",
        ],
        "tip": "연초 휴점 매장은 다음 영업일부터 판매합니다. F.O.Online Store에서 매장 재고 검색이 가능합니다.",
    },
    specs=[
        ["발매", "2027-01-01(금·공휴일)"],
        ["브랜드", "BREEZE (ブリーズ · F・Oインターナショナル) × 산리오 캐릭터즈"],
        ["라인업", "전 6종 — 폼폼푸린·크로미·바드바츠마루·헬로키티·시나모롤·리틀트윈스타즈"],
        ["사이즈", "90 / 100 / 110 / 120 / 130 / 140cm"],
        ["가격", "각 2,530엔 (세금 포함)"],
        ["판매처", "전국 BREEZE 취급점 · F.O.Online Store 등"],
    ],
    note="2026-12-28 산리오 공식 뉴스에서 확인했습니다. 아동복 브랜드 BREEZE가 내는 산리오 캐릭터즈 'ゆったりサガラワッペンロンT' 6종으로 헬로키티가 포함됩니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["패션·소품"],
    dm_keyword="키티브리즈",
)

# ---------------------------------------------------------------- 3. FORTUNES
FORTUNES = jp_item(
    id="jp-sanrio-shop-fortunes-2027",
    date_label="2027.1.1 발매 · D-3",
    title="산리오샵 2027 新春初売り シークレットふぉーちゅんず A·B·C (전 18종 · 헬로키티 A)",
    subtitle="2027.1.1 각 매장 초매출~ · 산리오 온라인 10:00 · 2027년 럭키 캐릭터·컬러를 점치는 시크릿 마스코트 홀더 · 각 1,397엔",
    imageCredit="© 2026 SANRIO CO., LTD.",
    store="산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
    price="각 1,397엔 (세금 포함)",
    icon="🔮",
    link="https://www.sanrio.co.jp/news/goods/mx-secret-fortunes-202612/",
    link_label="산리오 공식 뉴스 (12.28)",
    tags=["일본", "산리오", "헬로키티", "초매출", "시크릿", "마스코트홀더", "신년", "포춘", "가챠"],
    sale_method="온·오프라인",
    sale_note="각 매장 초매출~ · 산리오 온라인숍 2027-01-01 10:00~ · 1인 각 6개까지 (매장 초매출~1/3, 온라인 1/1~1/5)",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    price_table=[
        {"name": "シークレットマスコットホルダー A (전 6종 · 헬로키티 포함)", "released": "2027.1.1", "price": "각 1,397엔", "channel": "산리오 숍·온라인"},
        {"name": "シークレットマスコットホルダー B (전 6종)", "released": "2027.1.1", "price": "각 1,397엔", "channel": "산리오 숍·온라인"},
        {"name": "シークレットマスコットホルダー C (전 6종)", "released": "2027.1.1", "price": "각 1,397엔", "channel": "산리오 숍·온라인"},
    ],
    channels=[
        {"label": "산리오 공식 뉴스 (2026.12.28)", "url": "https://www.sanrio.co.jp/news/goods/mx-secret-fortunes-202612/"},
        {"label": "산리오샵 2027 신춘 초매출 (12.28)", "url": "https://www.sanrio.co.jp/news/shop/mx-newyear2027-firstsale-20261228/"},
        {"label": "인사이드 보도 (12.28)", "url": "https://www.inside-games.jp/article/2026/12/28/193453.html"},
    ],
    stock_guide={
        "app": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
        "steps": [
            "산리오 숍 매장은 각 매장 초매출부터, 산리오 온라인숍은 2027-01-01(금·공휴일) 10:00부터 판매",
            "A·B·C 각 6종 · 1인 각 6개까지 (매장 초매출~1/3, 온라인 1/1~1/5)",
            "2027년 럭키 캐릭터·컬러를 점치는 시크릿 마스코트 홀더 · 메시지 카드·럭키 컬러 스톤 포함",
        ],
        "tip": "시크릿 타입으로 중복이 나올 수 있습니다. 일부 매장·아울렛·산리오 카페는 취급하지 않습니다.",
    },
    specs=[
        ["발매", "2027-01-01(금·공휴일) · 각 매장 초매출 / 온라인 10:00"],
        ["브랜드", "산리오 (サンリオオリジナル)"],
        ["라인업", "シークレットマスコットホルダー A·B·C 각 전 6종 (전 18종) · 헬로키티는 A에 포함"],
        ["가격", "각 1,397엔 (세금 포함)"],
        ["구매 제한", "1인 각 6개까지"],
        ["판매처", "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍"],
    ],
    note="2026-12-28 산리오 공식 뉴스에서 확인했습니다. 2027년 신춘 초매출 한정 'シークレットふぉーちゅんず' 마스코트 홀더로, 2027년 럭키 캐릭터·컬러를 점칠 수 있는 시크릿 구성입니다. 헬로키티는 A 라인업에 들어 있습니다.",
    curation_themes=["선물·파티"],
    dm_keyword="키티포춘",
)

# ---------------------------------------------------------------- 4. YUKI NO SEI
YUKI = jp_item(
    id="jp-chibittomo-yukinosei-resale-2027",
    date_label="2027.1.1 재판매 · D-3",
    title="산리오 캐릭터즈 시크릿 지빗토모(ちびっとも) 키홀더 雪の精 재판매 (전 8종)",
    subtitle="2027.1.1 재판매 · 2025년 12월 발매 인기 시리즈 재등장 · 헬로키티 포함 전 8종 시크릿 · 각 946엔",
    imageCredit="© 2026 SANRIO CO., LTD.",
    store="산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
    price="각 946엔 (세금 포함)",
    icon="❄️",
    link="https://www.sanrio.co.jp/news/goods/mx-newyear2027-firstsale-20261228/",
    link_label="산리오 공식 뉴스 (12.28)",
    tags=["일본", "산리오", "헬로키티", "설정령", "雪の精", "ちびっとも", "시크릿", "키홀더", "재판매", "신년"],
    sale_method="온·오프라인",
    sale_note="각 매장 초매출~ · 산리오 온라인숍 2027-01-01 10:00~ · 온라인 1인 8개까지 (1/1~1/5)",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "재판매"},
    price_table=[],
    channels=[
        {"label": "산리오 공식 뉴스 (2026.12.28)", "url": "https://www.sanrio.co.jp/news/goods/mx-newyear2027-firstsale-20261228/"},
        {"label": "kawaiiナビ (12.28)", "url": "https://kawaii.navilly.com/info/sanrio-shop-newyear-2027-firstsale-secret-fortunes/"},
    ],
    stock_guide={
        "app": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
        "steps": [
            "각 매장 초매출부터, 산리오 온라인숍은 2027-01-01(금·공휴일) 10:00부터 판매",
            "전 8종 시크릿 · 헬로키티·마이멜로디·리틀트윈스타즈·시나모롤·쿠로미·마이스위트피아노·고기뮨",
            "온라인 1인 8개까지 (1/1~1/5)",
        ],
        "tip": "2025년 12월 발매분 재판매로 수량이 한정됩니다. 시크릿 타입이라 중복이 나올 수 있습니다.",
    },
    specs=[
        ["발매", "2027-01-01(금·공휴일) · 각 매장 초매출 / 온라인 10:00"],
        ["브랜드", "산리오 (サンリオオリジナル)"],
        ["라인업", "サンリオキャラクターズ シークレットキーホルダー 雪の精 (전 8종 · 헬로키티 포함)"],
        ["가격", "각 946엔 (세금 포함)"],
        ["판매처", "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍"],
    ],
    note="2026-12-28 산리오 공식 뉴스에서 확인했습니다. 2025년 12월 발매된 'シークレットちびっともシリーズ 雪の精' 키홀더가 2027년 신춘 초매출과 함께 재판매됩니다.",
    curation_themes=["선물·파티"],
    dm_keyword="키티설정령",
)

# ---------------------------------------------------------------- 5. SHIMAMURA
SHIMAMURA = jp_item(
    id="jp-shimamura-sanrio-2027-hitsuji",
    date_label="2027.1.1 발매 · D-3",
    title="시마무라 × 산리오 캐릭터즈 2027 신작 (을미년 未 양 모티프 + 시나모롤 25주년)",
    subtitle="2027.1.1 매장 발매 · 온라인 '시마무라파크' 1.4 15:00 · 헬로키티·마이멜로디·포차코·쿠로미 등 을미년 양 모티프 잡화·아동복",
    imageCredit="© 2026 SANRIO CO., LTD. / しまむら",
    store="전국 시마무라 매장 · 시마무라파크 온라인 (일본)",
    price="판매처 확인",
    icon="🐑",
    link="https://www.sanrio.co.jp/news/goods/mx-shimamura-20261228/",
    link_label="산리오 공식 뉴스 (12.28)",
    tags=["일본", "산리오", "헬로키티", "시마무라", "2027", "을미년", "양", "미토끼", "시나모롤25주년"],
    sale_method="온·오프라인",
    sale_note="2027-01-01(금·공휴일) 매장 발매 · 온라인 '시마무라파크' 2027-01-04(월) 15:00부터 · 일부 매장 제외",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    price_table=[],
    channels=[
        {"label": "산리오 공식 뉴스 (2026.12.28)", "url": "https://www.sanrio.co.jp/news/goods/mx-shimamura-20261228/"},
        {"label": "kawaiiナビ (12.28)", "url": "https://kawaii.navilly.com/info/shimamura-sanrio-hitsuji-cinnamoroll-20270101/"},
    ],
    stock_guide={
        "app": "전국 시마무라 매장 · 시마무라파크 온라인 (일본)",
        "steps": [
            "2027-01-01(금·공휴일)부터 전국 시마무라 매장에서 판매 (초매출은 입장 정리권 배포 가능)",
            "공식 온라인숍 '시마무라파크'는 2027-01-04(월) 15:00부터",
            "을미년 未(양) 모티프 잡화와 시나모롤 25주년 아이템 라인업 · 헬로키티 포함",
        ],
        "tip": "상품명·가격은 공식 페이지 이미지로 안내되어 이번에는 가격을 적지 않았습니다. 매장·공식 앱에서 확인하세요.",
    },
    specs=[
        ["발매", "2027-01-01(금·공휴일) 매장 · 2027-01-04(월) 15:00 온라인"],
        ["브랜드", "시마무라 (しまむら) × 산리오 캐릭터즈"],
        ["라인업", "을미년 未(양) 모티프 잡화·아동복·인테리어 잡화, 시나모롤 25주년 아이템"],
        ["가격", "판매처 확인"],
        ["판매처", "전국 시마무라 매장 · 시마무라파크"],
    ],
    note="2026-12-28 산리오 공식 뉴스에서 확인했습니다. 시마무라가 2027년 1월 1일 내는 산리오 캐릭터즈 신작으로, 을미년 양 모티프 아이템과 시나모롤 25주년 라인업이 들어갑니다. 헬로키티도 관련 캐릭터로 안내되어 있습니다.",
    curation_themes=["패션·소품"],
    dm_keyword="키티시마무라",
)

# ---------------------------------------------------------------- 6. SKATER SHAMOJI
SKATER = jp_item(
    id="jp-skater-diecut-shamoji-kitty-2026",
    date_label="12.25 발매 · 주방",
    title="스케이터 다이컷 주걱 헬로키티 (다이컷しゃもじ · KSM1D)",
    subtitle="12.25 발매 · 손잡이에 헬로키티 얼굴과 로고 · 밥이 붙지 않는 양면 특수 가공 · 715엔",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L670644 / スケーター",
    store="스케이터 공식 온라인숍 · 전국 양판점·전문점·잡화점 (일본)",
    price="715엔 (세금 포함)",
    icon="🍚",
    link="https://prtimes.jp/main/html/rd/p/000000498.000084027.html",
    link_label="PR TIMES (12.28)",
    tags=["일본", "산리오", "헬로키티", "스케이터", "주걱", "しゃもじ", "주방", "키친", "다이컷"],
    sale_method="온·오프라인",
    sale_note="2026-12-25(금) 발매 · 스케이터 공식 온라인숍(본점·라쿠텐) 및 전국 양판점·전문점·잡화점 · JAN 4973307762277",
    channel_type="both",
    dday={"type": "ongoing", "from": "2026-12-25"},
    price_table=[],
    channels=[
        {"label": "PR TIMES (2026.12.28)", "url": "https://prtimes.jp/main/html/rd/p/000000498.000084027.html"},
        {"label": "kawaiiナビ (12.28)", "url": "https://kawaii.navilly.com/info/skater-diecut-shamoji-kitty-kuromi-20261225/"},
    ],
    stock_guide={
        "app": "스케이터 공식 온라인숍 · 전국 양판점·전문점·잡화점 (일본)",
        "steps": [
            "2026-12-25(금)부터 스케이터 공식 온라인숍(본점·라쿠텐)과 전국 양판점·전문점·잡화점에서 판매",
            "헬로키티·크로미 2종이 새로 추가되어 시나모롤과 함께 전 3종",
            "품번 KSM1D · 크기 약 70×180mm · 715엔",
        ],
        "tip": "매장별 취급 여부와 재고가 다릅니다. 구입 전 판매처에서 확인하세요.",
    },
    specs=[
        ["발매", "2026-12-25(금)"],
        ["브랜드", "스케이터 (スケーター) × 산리오 캐릭터즈"],
        ["품번", "KSM1D (헬로키티 JAN 4973307762277)"],
        ["크기", "약 70×180mm (마스코트 부분 하단까지)"],
        ["가격", "715엔 (세금 포함)"],
        ["특징", "손잡이에 헬로키티 얼굴과 'HELLO KITTY' 로고 · 양면 특수 가공으로 밥이 잘 붙지 않음"],
        ["판매처", "스케이터 공식 온라인숍 · 전국 양판점·전문점·잡화점"],
    ],
    note="2026-12-28 PR TIMES 보도에서 확인했습니다. 스케이터의 다이컷 주걱 라인업에 헬로키티와 크로미가 추가됐고, 헬로키티는 손잡이에 얼굴과 로고가 들어갑니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["홈리빙·자취방"],
    dm_keyword="키티주걱",
)

# ---------------------------------------------------------------- 7. GOURMANDISE DOCK
GOURMANDISE = jp_item(
    id="jp-gourmandise-charging-dock-kitty-2026",
    date_label="12.29 발매 · D-day",
    title="구르망디즈 산리오 캐릭터즈 Type-C 대응 마스코트 충전 스테이션 독 (헬로키티·크로미·한교동)",
    subtitle="12.29 발매 · 스마트폰 스탠드+충전 도크+HDMI 출력 · 헬로키티(SANG-627KT) 포함 전 3종 · 6,578엔",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L670906 / グルマンディーズ",
    store="구르망디즈 공식 온라인숍 · 라쿠텐·Amazon 등 (일본)",
    price="6,578엔 (세금 포함)",
    icon="🔌",
    link="https://www.gourmandise.jp/view/item/000000011174",
    link_label="구르망디즈 공식 온라인숍",
    tags=["일본", "산리오", "헬로키티", "구르망디즈", "충전독", "Type-C", "스테이션독", "스마트폰", "거치대"],
    sale_method="온·오프라인",
    sale_note="2026-12-29(화) 발매 · Type-C 대응 마스코트 충전 스테이션 독 · 헬로키티(SANG-627KT)·크로미·한교동 3종 · 공식가 6,578엔",
    channel_type="both",
    dday={"type": "today", "from": "2026-12-29", "label": "발매"},
    price_table=[],
    channels=[
        {"label": "구르망디즈 공식 온라인숍", "url": "https://www.gourmandise.jp/view/item/000000011174"},
        {"label": "라쿠텐 공식점 (SANG-627)", "url": "https://item.rakuten.co.jp/gourmandise/sang-627/"},
    ],
    stock_guide={
        "app": "구르망디즈 공식 온라인숍 · 라쿠텐·Amazon 등 (일본)",
        "steps": [
            "2026-12-29(화) 발매 · USB Type-C 대응 스마트폰·Nintendo Switch 충전과 HDMI 영상 출력이 되는 마스코트 독",
            "라인업: 헬로키티(SANG-627KT)·크로미·한교동 3종",
            "구르망디즈 공식 온라인숍 가격 6,578엔(세금 포함)",
        ],
        "tip": "스마트폰 케이스를 낀 채로는 충전·출력이 되지 않습니다. Nintendo Switch Lite·Switch2는 미대응입니다.",
    },
    specs=[
        ["발매", "2026-12-29(화)"],
        ["브랜드", "구르망디즈 (グルマンディーズ) × 산리오 캐릭터즈"],
        ["라인업", "헬로키티 (SANG-627KT) · 크로미 · 한교동 전 3종"],
        ["가격", "6,578엔 (세금 포함)"],
        ["기능", "USB Type-C 대응 충전 스테이션 독 · 스마트폰 스탠드 · HDMI 영상 출력"],
        ["판매처", "구르망디즈 공식 온라인숍 · 라쿠텐·Amazon 등"],
    ],
    note="2026-12-29 구르망디즈 공식 온라인숍에서 확인했습니다. 스마트폰·Nintendo Switch를 충전하고 HDMI로 모니터에 출력할 수 있는 마스코트 충전 스테이션 독으로, 헬로키티 버전이 포함됩니다.",
    curation_themes=["홈리빙·자취방"],
    dm_keyword="키티충전독",
)

# ---------------------------------------------------------------- 8. MUSINSA PLEUVOIR LINEN SPRAY
LINEN_SPRAY = {
    "id": "musinsa-pleuvoir-kitty-linen-spray-2026",
    "date": DATE,
    "date_label": "12.28 기획전 · 12.29 확인",
    "badge": "국내 신상",
    "category": "뷰티·리빙",
    "title": "플르부아 × 헬로키티 린넨 스프레이 170mL (4종 중 택1)",
    "subtitle": "무신사 단독 특가·사은품 기획전 12.28~1.3 · 헬로키티 에디션 린넨 스프레이 · 쇼핑백 사은품",
    "image": f"./assets/items/musinsa-pleuvoir-kitty-linen-spray-2026.jpg?v={IMG_VER}",
    "imageCredit": "PLEUVOIR × HELLO KITTY / 무신사",
    "store": "무신사 (MUSINSA)",
    "price": "판매처 확인",
    "icon": "🧴",
    "link": "https://www.musinsa.com/products/7614737",
    "link_label": "무신사 상품 페이지",
    "affiliate_links": {},
    "tags": ["플르부아", "PLEUVOIR", "헬로키티", "린넨스프레이", "룸스프레이", "방향제", "무신사", "기획전", "콜라보"],
    "sale_method": "온라인 판매",
    "sale_note": "무신사 '플르부아x헬로키티 기획세트 론칭' 기획전 2026-12-28~2027-01-03 · 품번 SAN_0009 · 4종 중 택1 · 쇼핑백 사은품",
    "channel_type": "online",
    "dday": {"type": "until", "from": "2026-12-28", "to": "2027-01-03"},
    "price_table": [],
    "channels": [
        {"label": "무신사 상품 페이지", "url": "https://www.musinsa.com/products/7614737"},
        {"label": "무신사 기획전 (플르부아x헬로키티)", "url": "https://www.musinsa.com/content/1584759263628007111"},
    ],
    "stock_guide": {
        "app": "무신사",
        "steps": [
            "무신사에서 '헬로키티 린넨 스프레이' 또는 품번 SAN_0009 검색",
            "2026-12-28~2027-01-03 '플르부아x헬로키티 기획세트 론칭' 기획전 · 쇼핑백 사은품",
            "4종 향 중 택1 · 상품 페이지에서 향·재고·가격 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["용량", "170mL"],
        ["브랜드", "플르부아 (PLEUVOIR) × 헬로키티"],
        ["품번", "SAN_0009"],
        ["옵션", "4종 중 택1"],
        ["판매처", "무신사"],
        ["가격", "판매처 확인"],
        ["특징", "헬로키티 에디션 린넨 스프레이 · 기획전 기간 쇼핑백 사은품"],
    ],
    "note": "2026-12-29 무신사 상품 페이지에서 확인했습니다. 플르부아와 헬로키티의 기획전(12.28~1.3)에서 선보이는 헬로키티 에디션 린넨 스프레이 170mL입니다. 가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["뷰티·스킨케어"],
    "dm_keyword": "키티린넨스프레이",
    "direct_url": "https://todaykitty.kr/#musinsa-pleuvoir-kitty-linen-spray-2026",
}


# ---------------------------------------------------------------- JEWELRY (19)
def jewelry(id_, title, subtitle, link, code, kind, material, size, dm, note, tags,
             extra_specs=None, icon="💍"):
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
        ["판매처", "현대Hmall·신세계몰"],
        ["가격", "판매처 확인"],
    ]
    if extra_specs:
        specs = extra_specs + specs
    return {
        "id": id_,
        "date": DATE,
        "date_label": "상시 판매 · 12.29 확인",
        "badge": "프리미엄 쥬얼리",
        "category": "패션·언더웨어",
        "title": title,
        "subtitle": subtitle,
        "image": f"./assets/items/{id_}.jpg?v={IMG_VER}",
        "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 현대Hmall·신세계몰",
        "store": "현대Hmall·신세계몰 (온라인)",
        "price": "판매처 확인",
        "icon": icon,
        "link": link,
        "link_label": "현대Hmall 상품 페이지",
        "affiliate_links": {},
        "tags": tags,
        "sale_method": "온라인 판매",
        "sale_note": f"현대Hmall·신세계몰 온라인 판매 · 품번 {code}",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [],
        "channels": [
            {"label": "현대Hmall 상품 페이지", "url": link},
            {"label": "신세계몰 헬로키티 브랜드관", "url": SSG_BRAND_URL},
        ],
        "stock_guide": {
            "app": "현대Hmall · 신세계몰",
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


JEWELRY = [
    (
        "kr-jewelry-14k-gold-necklace-hlgn301-kitty",
        "산리오 헬로키티주얼리 14K골드 목걸이 HLGN301",
        "프리미엄 14K 골드 헬로키티 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637062",
        "HLGN301", "목걸이", "14K 골드", "HLGN301", "키티301목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 목걸이 HLGN301입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 헬로키티 목걸이"]],
    ),
    (
        "kr-jewelry-14k-gold-ribbon-necklace-hlgn302-kitty",
        "산리오 헬로키티주얼리 14K골드 리본 목걸이 HLGN302",
        "프리미엄 14K 골드 리본 헬로키티 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637568",
        "HLGN302", "목걸이", "14K 골드", "HLGN302", "키티302목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 리본 목걸이 HLGN302입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "리본", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 리본 목걸이"]],
    ),
    (
        "kr-jewelry-14k-gold-ribbon-necklace-hlgn048-kitty",
        "산리오 헬로키티주얼리 14K골드 리본 목걸이 HLGN048",
        "프리미엄 14K 골드 리본 헬로키티 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637053",
        "HLGN048", "목걸이", "14K 골드", "HLGN048", "키티048목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 리본 목걸이 HLGN048입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "리본", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 리본 목걸이"]],
    ),
    (
        "kr-jewelry-14k-gold-necklace-hlgn252p-kitty",
        "산리오 헬로키티주얼리 14K골드 목걸이 HLGN252-P",
        "프리미엄 14K 골드 헬로키티 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637775",
        "HLGN252-P", "목걸이", "14K 골드", "HLGN252-P", "키티252목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 목걸이 HLGN252-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 헬로키티 목걸이"]],
    ),
    (
        "kr-jewelry-14k-gold-pearl-chain-necklace-hlgn310p-kitty",
        "산리오 헬로키티주얼리 14K골드 진주 체인 키티 포인트 목걸이 HLGN310-P",
        "프리미엄 14K 골드 진주 체인 키티 포인트 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637764",
        "HLGN310-P", "목걸이", "14K 골드 · 진주", "HLGN310-P", "키티310목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 진주 체인 키티 포인트 목걸이 HLGN310-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "진주", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 진주 체인 키티 포인트 목걸이"]],
    ),
    (
        "kr-jewelry-14k-gold-pearl-pin-earrings-hlge317p-kitty",
        "산리오 헬로키티주얼리 14K골드 시그니쳐 포인트 진주 침 귀걸이 HLGE317-P",
        "프리미엄 14K 골드 진주 포인트 침 귀걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637634",
        "HLGE317-P", "귀걸이 (침)", "14K 골드 · 진주", "HLGE317-P", "키티317귀걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 시그니쳐 포인트 진주 침 귀걸이 HLGE317-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "진주", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 시그니쳐 포인트 진주 침 귀걸이"]],
    ),
    (
        "kr-jewelry-14k-gold-long-earrings-hlge249p-kitty",
        "산리오 헬로키티주얼리 14K골드 롱귀걸이 HLGE249-P",
        "프리미엄 14K 골드 롱 귀걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637696",
        "HLGE249-P", "귀걸이 (롱)", "14K 골드", "HLGE249-P", "키티249귀걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 롱귀걸이 HLGE249-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "롱귀걸이", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 롱귀걸이"]],
    ),
    (
        "kr-jewelry-14k-gold-signature-piercing-hlge257p1-kitty",
        "산리오 헬로키티주얼리 시그니처 14K골드 피어싱(외짝) HLGE257-P-1",
        "프리미엄 14K 골드 피어싱 외짝 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637681",
        "HLGE257-P-1", "피어싱 (외짝)", "14K 골드", "HLGE257-P-1", "키티257피어싱",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 14K 골드 피어싱(외짝) HLGE257-P-1입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "피어싱", "14K골드", "외짝", "프리미엄", "쥬얼리"],
        [["특징", "시그니처 14K 골드 피어싱 (외짝)"]],
    ),
    (
        "kr-jewelry-signature-silver-enamel-ring-earrings-hlse332w-kitty",
        "산리오 헬로키티주얼리 시그니처 실버 에나멜 원터치 링 귀걸이 HLSE332W",
        "프리미엄 실버 에나멜 원터치 링 귀걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965252",
        "HLSE332W", "링귀걸이 (원터치)", "실버 · 에나멜", "HLSE332W", "키티332귀걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 실버 에나멜 원터치 링 귀걸이 HLSE332W입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "링귀걸이", "실버", "에나멜", "원터치", "프리미엄", "쥬얼리"],
        [["특징", "시그니처 실버 에나멜 원터치 링 귀걸이"]],
    ),
    (
        "kr-jewelry-signature-silver-enamel-necklace-hlsn332w-kitty",
        "산리오 헬로키티주얼리 시그니처 실버 에나멜 목걸이 HLSN332W",
        "프리미엄 실버 에나멜 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965560",
        "HLSN332W1", "목걸이", "실버 · 에나멜", "HLSN332W", "키티332목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 실버 에나멜 목걸이 HLSN332W입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "에나멜", "프리미엄", "쥬얼리"],
        [["특징", "시그니처 실버 에나멜 목걸이"]],
    ),
    (
        "kr-jewelry-signature-silver-enamel-kids-necklace-hlsn366-kitty",
        "산리오 헬로키티주얼리 시그니처 실버 에나멜 미아방지 목걸이 HLSN366 (각인)",
        "각인 상품 · 시그니처 실버 에나멜 미아방지 목걸이 (2종 옵션) · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965165",
        "HLSN366", "미아방지 목걸이 (각인)", "실버 · 에나멜", "2종 옵션 중 선택", "키티366목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 각인 상품인 산리오 헬로키티주얼리 시그니처 실버 에나멜 미아방지 목걸이 HLSN366입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "에나멜", "미아방지", "각인", "프리미엄", "쥬얼리"],
        [["특징", "각인 상품 · 시그니처 실버 에나멜 미아방지 목걸이 · 2종 옵션"]],
    ),
    (
        "kr-jewelry-lucky-silver-key-necklace-hlsn357p-kitty",
        "산리오 헬로키티주얼리 럭키컬렉션 실버 행운 열쇠 목걸이 2종 택1 HLSN357P",
        "프리미엄 실버 행운 열쇠 목걸이 2종 중 택1 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965175",
        "HLSN357P", "목걸이 (2종 택1)", "실버", "2종 옵션 중 선택", "키티열쇠목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 럭키컬렉션 실버 행운 열쇠 목걸이 2종 택1 HLSN357P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "행운열쇠", "럭키", "프리미엄", "쥬얼리"],
        [["특징", "럭키컬렉션 실버 행운 열쇠 목걸이 · 2종 옵션 중 택1"]],
    ),
    (
        "kr-jewelry-silver-necklace-hlsn431p-kitty",
        "산리오 헬로키티주얼리 실버 목걸이 HLSN431P",
        "프리미엄 실버 헬로키티 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965743",
        "HLSN431P", "목걸이", "실버", "HLSN431P", "키티431목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 실버 목걸이 HLSN431P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "프리미엄", "쥬얼리"],
        [["특징", "실버 헬로키티 목걸이"]],
    ),
    (
        "kr-jewelry-silver-yuhwa-ring-earrings-hlse380-kitty",
        "산리오 헬로키티주얼리 실버 유화 원터치 귀걸이 HLSE380",
        "프리미엄 실버 유화 원터치 귀걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965673",
        "HLSE380", "귀걸이 (원터치)", "실버", "HLSE380", "키티380귀걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 실버 유화 원터치 귀걸이 HLSE380입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "실버", "유화", "원터치", "프리미엄", "쥬얼리"],
        [["특징", "실버 유화 원터치 귀걸이"]],
    ),
    (
        "kr-jewelry-silver-coin-necklace-hlsn378-kitty",
        "산리오 헬로키티주얼리 실버 코인 목걸이 HLSN378",
        "프리미엄 실버 코인 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965099",
        "HLSN378", "목걸이", "실버", "HLSN378", "키티코인목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 실버 코인 목걸이 HLSN378입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "코인", "프리미엄", "쥬얼리"],
        [["특징", "실버 코인 목걸이"]],
    ),
    (
        "kr-jewelry-newheart-signature-silver-earrings-hlse364-kitty",
        "산리오 헬로키티주얼리 뉴하트컬렉션 시그니쳐 실버 귀걸이 HLSE364",
        "프리미엄 뉴하트컬렉션 시그니처 실버 귀걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965152",
        "HLSE364", "귀걸이", "실버", "HLSE364", "키티364귀걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 뉴하트컬렉션 시그니쳐 실버 귀걸이 HLSE364입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "실버", "뉴하트", "프리미엄", "쥬얼리"],
        [["특징", "뉴하트컬렉션 시그니쳐 실버 귀걸이"]],
    ),
    (
        "kr-jewelry-heart-silver-necklace-hlsn294p-kitty",
        "산리오 헬로키티주얼리 하트컬렉션 실버 목걸이 HLSN294-P",
        "프리미엄 하트컬렉션 실버 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965666",
        "HLSN294-P", "목걸이", "실버", "HLSN294-P", "키티294목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 하트컬렉션 실버 목걸이 HLSN294-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "하트", "프리미엄", "쥬얼리"],
        [["특징", "하트컬렉션 실버 목걸이"]],
    ),
    (
        "kr-jewelry-heart-necklace-hlsn292p-kitty",
        "산리오 헬로키티주얼리 하트컬렉션 목걸이 HLSN292-P",
        "프리미엄 하트컬렉션 목걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965697",
        "HLSN292-P", "목걸이", "실버", "HLSN292-P", "키티292목걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 하트컬렉션 목걸이 HLSN292-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "하트", "프리미엄", "쥬얼리"],
        [["특징", "하트컬렉션 목걸이"]],
    ),
    (
        "kr-jewelry-signature-silver-earrings-hlse179p-kitty",
        "산리오 헬로키티주얼리 시그니처 실버 귀걸이 HLSE179-P",
        "프리미엄 시그니처 실버 귀걸이 · 현대Hmall·신세계몰",
        "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965784",
        "HLSE179-P", "귀걸이", "실버", "HLSE179-P", "키티179귀걸이",
        "2026-12-29 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 실버 귀걸이 HLSE179-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "실버", "프리미엄", "쥬얼리"],
        [["특징", "시그니처 실버 귀걸이"]],
    ),
]

JEWELRY_ITEMS = [
    jewelry(id_, title, subtitle, link, code, kind, material, size, dm, note, tags, extra_specs=extra_specs)
    for (id_, title, subtitle, link, code, kind, material, size, dm, note, tags, extra_specs) in JEWELRY
]

NEW_ITEMS = [FM, BREEZE, FORTUNES, YUKI, SHIMAMURA, SKATER, GOURMANDISE, LINEN_SPRAY] + JEWELRY_ITEMS


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}
    kws = {it.get("dm_keyword") for it in items if it.get("dm_keyword")}
    seen_kw = set()

    for new in NEW_ITEMS:
        if new["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % new["id"])
        kw = new.get("dm_keyword")
        if kw in kws or kw in seen_kw:
            raise SystemExit("[x] 이미 있는 dm_keyword: %s" % kw)
        img = ROOT / new["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        ids.add(new["id"])
        seen_kw.add(kw)
        kws.add(kw)

    for new in reversed(NEW_ITEMS):
        items.insert(0, new)

    data["updated"] = DATE
    data["notice"] = "가격·재고·행사 기간은 2026-12-29 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
