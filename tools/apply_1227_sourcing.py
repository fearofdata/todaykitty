#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-27 10:05 '타 채널 일일 소싱' — 신규 21건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내(14K 골드 쥬얼리 10종·아드바크×헬로키티 뜨개 컬렉션)는 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표·보도 10건은 공식 표시가(세금 포함 엔화)만 옮긴다.

일본·해외 신상/콜라보 (10)
1) jp-russet-hello-kitty-bags-2027 — russet × 헬로키티 5종 (2027.1.18)
2) jp-awaji-appleland-kitty-bags-2027 — AWAJI HELLO KITTY APPLE LAND 한정 백 6종·핀즈 3종 (2027.1.30)
3) jp-linefriends-sanrio-15th-2027 — LINE FRIENDS 15주년 × 산리오 캐릭터즈 (2027.1.22)
4) jp-ropepicnic-kitty-hitsuji-2027 — ROPÉ PICNIC × 헬로키티 을미년 컬렉션 (2027.1.1)
5) jp-gu-sanrio-happy-heart-2027 — GU × 산리오 HAPPY HEART COLLECTION (2027.1.18)
6) jp-nagai-kitty-ribbon-2026 — HIROSHI NAGAI × HELLO KITTY 신작 (2026.12.26 GR8 선행)
7) jp-san-hideakimihara-kitty-wallet-2026 — SAN HIDEAKI MIHARA × HELLO KITTY 지갑 컬렉션
8) jp-ear-papillonner-kitty-resin-tote-2026 — ear PAPILLONNER × 헬로키티 수지 부품 토트백
9) jp-sweet-202702-mardi-kitty-furoku — sweet 2027년 2월호 부록 마르디 메크르디 × 헬로키티
10) jp-petitmain-sanrio-hitsuji-2027 — petit main × 산리오 캐릭터즈 을미년 컬렉션 (2027.1.1)

국내 (11)
11) kr-aardvark-kitty-knitting-2026 — 아드바크(AARDVARK) × 헬로키티 뜨개 컬렉션 (12.29 29CM)
12~21) 산리오 헬로키티주얼리 14K 골드 10종 (현대Hmall) — 58.8만~135만 원대 프리미엄
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-27"
IMG_VER = "2026122701"

SSG_BRAND_URL = "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"

RUSSET = {
    "id": "jp-russet-hello-kitty-bags-2027",
    "date": DATE,
    "date_label": "2027.1.18 발매 · D-22",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "russet × 헬로키티 컬렉션 (리버시블 토트·숄더·빅토트·멀티 포치·레더 백참 5종)",
    "subtitle": "2027.1.18 발매 · 일본 가방 브랜드 russet과 첫 콜라보 · 리버시블 토트 34,100엔·빅토트 36,300엔·9,900엔~",
    "image": f"./assets/items/jp-russet-hello-kitty-bags-2027.jpg?v={IMG_VER}",
    "imageCredit": "© 2026 SANRIO CO., LTD. APPROVAL NO. 673941 / PAL CLOSET",
    "store": "russet 각 EC 사이트 · 전국 russet 매장 (일본)",
    "price": "9,900~36,300엔",
    "icon": "👜",
    "link": "https://www.palcloset.jp/display/article/detail/?acd=261203rus_002&b=russet",
    "link_label": "russet 공식 콜라보 페이지 (PAL CLOSET 12.3)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "russet", "라시트", "가방", "리버시블", "프리미엄", "콜라보", "2027년 1월"],
    "sale_method": "온·오프라인",
    "sale_note": "2027-01-18(월) 10:00 발매 · 2026-12-03부터 각 EC에서 예약 판매(한정 수량, 소진 시 종료) · russet 각 EC 사이트·전국 russet 매장",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-18", "label": "발매"},
    "price_table": [
        {"name": "리버시블 토트백 (Sax / CocoaBeige / Black(BK) / Black(RD) / Ecru WEB한정)", "released": "1.18", "price": "34,100엔", "channel": "russet EC·매장"},
        {"name": "리버시블 빅토트백 (Black(BK) / Ecru WEB한정)", "released": "1.18", "price": "36,300엔", "channel": "russet EC·매장"},
        {"name": "리버시블 숄더백 (CocoaBeige / Black(BK) / Red WEB한정)", "released": "1.18", "price": "31,900엔", "channel": "russet EC·매장"},
        {"name": "플랩 포켓 멀티 포치 (Gray/Sax·Smoky Pink·Trv-Black·Black·Ecru WEB한정)", "released": "1.18", "price": "14,300엔", "channel": "russet EC·매장"},
        {"name": "레더 백 참 (Black / White / Red WEB한정)", "released": "1.18", "price": "9,900엔", "channel": "russet EC·매장"},
    ],
    "channels": [
        {"label": "russet 공식 콜라보 페이지 (PAL CLOSET)", "url": "https://www.palcloset.jp/display/article/detail/?acd=261203rus_002&b=russet"},
        {"label": "팔그룹 공식 발표 (PR TIMES 12.4)", "url": "https://prtimes.jp/main/html/rd/p/000001235.000011430.html"},
        {"label": "리버시블 토트백 상품 페이지", "url": "https://www.palcloset.jp/display/item/RUZ1071121A0010/"},
        {"label": "리버시블 빅토트백 상품 페이지", "url": "https://www.palcloset.jp/display/item/RUZ1071121A0011/"},
        {"label": "리버시블 숄더백 상품 페이지", "url": "https://www.palcloset.jp/display/item/RUZ1071122A0010/"},
        {"label": "플랩 포켓 멀티 포치 상품 페이지", "url": "https://www.palcloset.jp/display/item/RUZ1071189A0004/"},
        {"label": "레더 백 참 상품 페이지", "url": "https://www.palcloset.jp/display/item/RUZ1071189A0005/"},
    ],
    "stock_guide": {
        "app": "russet 공식 EC · PAL CLOSET (일본)",
        "steps": [
            "2026-12-03 10:00부터 각 EC 사이트에서 예약 판매 중 (한정 수량, 소진 시 예약 종료)",
            "2027-01-18(월) 10:00부터 정식 판매 · 전국 russet 매장·EC 사이트",
            "헬로키티 자수·리버시블 2WAY 가방 3종, 멀티 포치, 레더 백 참 5종",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. Ecru·Red 등 일부 컬러는 WEB 한정이며, 매장 재고는 별도입니다.",
    },
    "specs": [
        ["발매", "2027-01-18(월) 10:00 · 예약 판매 2026-12-03(목) 10:00~"],
        ["브랜드", "russet (ラシット · 주식회사 팔) × HELLO KITTY"],
        ["라인업", "리버시블 토트백 · 리버시블 빅토트백 · 리버시블 숄더백 · 플랩 포켓 멀티 포치 · 레더 백 참"],
        ["가격", "9,900~36,300엔 (세금 포함)"],
        ["판매처", "russet 각 EC 사이트 · 전국 russet 매장 (약 33점포)"],
        ["특징", "헬로키티 자수 · 리버시블(양면 사용) 2WAY · WEB 한정 컬러"],
    ],
    "note": "2026-12-27 PAL CLOSET 공식 콜라보 페이지와 팔그룹 공식 발표(PR TIMES, 12.4)에서 확인했습니다. 일본 가방 브랜드 russet이 헬로키티와 처음 하는 콜라보로, 리버시블 토트백 34,100엔·빅토트백 36,300엔·숄더백 31,900엔 등 10만 원대 이상 프리미엄 가방 3종을 포함합니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티러셋",
    "direct_url": "https://todaykitty.kr/#jp-russet-hello-kitty-bags-2027",
}

AWAJI = {
    "id": "jp-awaji-appleland-kitty-bags-2027",
    "date": DATE,
    "date_label": "2027.1.30 판매 · D-34",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "AWAJI HELLO KITTY APPLE LAND 한정 오리지널 백 6종·핀즈 3종",
    "subtitle": "2027.1.30 판매 · 아와지섬 시설 한정 · 합피 토트 5,830엔~런치 토트 3,190엔 · HELLO KITTY SMILE·SHOW BOX 숍",
    "image": f"./assets/items/jp-awaji-appleland-kitty-bags-2027.jpg?v={IMG_VER}",
    "imageCredit": "© 2026 SANRIO CO., LTD. APPROVAL NO. P180226-1 / パソナふるさとインキュベーション",
    "store": "HELLO KITTY SMILE 1층 숍 · HELLO KITTY SHOW BOX 숍 (아와지섬 · 일본)",
    "price": "1,320~5,830엔",
    "icon": "🏝️",
    "link": "https://www.atpress.ne.jp/news/1041378",
    "link_label": "파소나 공식 발표 (at press 12.23)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "아와지", "AWAJI", "한정", "가방", "토트백", "숄더백", "핀즈"],
    "sale_method": "현장 판매",
    "sale_note": "2027-01-30(토) 판매 개시 · HELLO KITTY SMILE 1층 숍·HELLO KITTY SHOW BOX 숍 (아와지섬) · 상황에 따라 발매일 전후 가능",
    "channel_type": "offline",
    "dday": {"type": "upcoming", "from": "2027-01-30", "label": "판매"},
    "price_table": [
        {"name": "합피 토트 (合皮トート)", "released": "1.30", "price": "5,830엔", "channel": "SMILE·SHOW BOX 숍"},
        {"name": "퍼 숄더 (ファーショルダー)", "released": "1.30", "price": "5,280엔", "channel": "SMILE·SHOW BOX 숍"},
        {"name": "합피 숄더 (合皮ショルダー)", "released": "1.30", "price": "4,400엔", "channel": "SMILE·SHOW BOX 숍"},
        {"name": "캔버스 숄더 (キャンパスショルダー)", "released": "1.30", "price": "3,960엔", "channel": "SMILE·SHOW BOX 숍"},
        {"name": "폴리 토트 (ポリトート)", "released": "1.30", "price": "3,960엔", "channel": "SMILE·SHOW BOX 숍"},
        {"name": "런치 토트 (ランチトート)", "released": "1.30", "price": "3,190엔", "channel": "SMILE·SHOW BOX 숍"},
        {"name": "한정 오리지널 핀즈 전 3종 (SMILE 한정 2종·SHOW BOX 한정 1종)", "released": "1.30", "price": "각 1,320엔", "channel": "SMILE·SHOW BOX 숍"},
    ],
    "channels": [
        {"label": "파소나 공식 발표 (at press 2026.12.23)", "url": "https://www.atpress.ne.jp/news/1041378"},
        {"label": "AWAJI HELLO KITTY APPLE LAND 공식 (HELLO KITTY SMILE)", "url": "https://awaji-resort.com/hellokittysmile/"},
        {"label": "핀즈 상세 (Dtimes 12.23)", "url": "https://dtimes.jp/post-1519081/"},
    ],
    "stock_guide": {
        "app": "HELLO KITTY SMILE · HELLO KITTY SHOW BOX (아와지섬)",
        "steps": [
            "2027-01-30(토)부터 HELLO KITTY SMILE 1층 숍과 HELLO KITTY SHOW BOX 숍에서 판매",
            "오리지널 백 6종(합피 토트·퍼 숄더·합피 숄더·캔버스 숄더·폴리 토트·런치 토트)과 한정 핀즈 3종",
            "아와지섬 방문 없이는 구매할 수 없는 시설 한정 상품",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 상황에 따라 발매일이 전후될 수 있으니 공식 안내를 확인하세요.",
    },
    "specs": [
        ["판매개시", "2027-01-30(토)~ (상황에 따라 전후 가능)"],
        ["장소", "HELLO KITTY SMILE 1층 숍 (兵庫県淡路市野島蟇浦985-1) · HELLO KITTY SHOW BOX 숍 (兵庫県淡路市野島平林177-5)"],
        ["라인업", "오리지널 백 6종 + 한정 오리지널 핀즈 3종"],
        ["가격", "백 3,190~5,830엔 · 핀즈 각 1,320엔 (세금 포함)"],
        ["특징", "AWAJI HELLO KITTY APPLE LAND 3개 시설 한정 · 사과를 든 헬로키티·체크 패턴 등의 디자인"],
    ],
    "note": "2026-12-27 파소나 공식 발표(at press, 12.23)와 AWAJI HELLO KITTY APPLE LAND 공식 페이지에서 확인했습니다. 아와지섬의 헬로키티 테마 시설 3곳(AWAJI HELLO KITTY APPLE LAND)에서만 파는 오리지널 백 6종과 한정 핀즈 3종이 2027년 1월 30일부터 판매됩니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품", "여행·테마파크"],
    "dm_keyword": "키티아와지백",
    "direct_url": "https://todaykitty.kr/#jp-awaji-appleland-kitty-bags-2027",
}

LINEFRIENDS = {
    "id": "jp-linefriends-sanrio-15th-2027",
    "date": DATE,
    "date_label": "2027.1.22 발매 · D-26",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "LINE FRIENDS 15주년 × 산리오 캐릭터즈 콜라보 (헬로키티 × 브라운)",
    "subtitle": "2027.1.22 발매 · 브라운 15주년 생일파티 콘셉트 · 마스코트 각 2,530엔·토트백 2,750엔·시부야 팝업 1.22~2.8",
    "image": f"./assets/items/jp-linefriends-sanrio-15th-2027.jpg?v={IMG_VER}",
    "imageCredit": "©LY Corp. / © 2026 SANRIO CO., LTD. APPROVAL NO. L673127",
    "store": "LINE FRIENDS SQUARE SHIBUYA · LINE FRIENDS SQUARE 온라인 · AEON·HMV·키데일랜드 오사카 우메다점·돈키호테 등 (일본)",
    "price": "440~2,750엔",
    "icon": "💛",
    "link": "https://prtimes.jp/main/html/rd/p/000000142.000040759.html",
    "link_label": "LINE Friends Japan 공식 발표 (PR TIMES 12.25)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "LINE FRIENDS", "라인프렌즈", "브라운", "15주년", "콜라보", "팝업"],
    "sale_method": "온·오프라인",
    "sale_note": "2027-01-22(금)부터 순차 발매 · LINE FRIENDS SQUARE SHIBUYA 1F 팝업(1.22~2.8), LINE FRIENDS SQUARE 온라인 스토어, AEON, HMV, 키데일랜드 오사카 우메다점, 돈키호테 등",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-22", "label": "발매"},
    "price_table": [
        {"name": "마스코트 (브라운 / 헬로키티)", "released": "1.22", "price": "각 2,530엔", "channel": "LINE FRIENDS SQUARE·그 외"},
        {"name": "랜덤 마스코트 (전 8종)", "released": "1.22", "price": "각 1,870엔", "channel": "LINE FRIENDS SQUARE·그 외"},
        {"name": "토트백 (체크·브라운·블루)", "released": "1.22", "price": "각 2,750엔", "channel": "LINE FRIENDS SQUARE·그 외"},
        {"name": "리버시블 포치 (브라운·헬로키티 얼굴)", "released": "1.22", "price": "2,750엔", "channel": "LINE FRIENDS SQUARE·그 외"},
        {"name": "어패럴 스티커 (2그룹·각 전 8종)", "released": "1.22", "price": "각 440엔", "channel": "LINE FRIENDS SQUARE·그 외"},
        {"name": "랜덤 스티커 (각 550엔)", "released": "1.22", "price": "각 550엔", "channel": "LINE FRIENDS SQUARE·그 외"},
        {"name": "클리어 파일 (전 3종)", "released": "1.22", "price": "각 440엔", "channel": "LINE FRIENDS SQUARE·그 외"},
    ],
    "channels": [
        {"label": "LINE Friends Japan 공식 발표 (PR TIMES 2026.12.25)", "url": "https://prtimes.jp/main/html/rd/p/000000142.000040759.html"},
        {"label": "상세 소개 (Dtimes 12.25)", "url": "https://dtimes.jp/post-1523178/"},
    ],
    "stock_guide": {
        "app": "LINE FRIENDS SQUARE SHIBUYA · 온라인 스토어 (일본)",
        "steps": [
            "2027-01-22(금)부터 순차 발매 · LINE FRIENDS SQUARE SHIBUYA 1F 팝업은 2027-02-08(월)까지",
            "같은 날부터 LINE FRIENDS SQUARE 온라인 스토어, AEON, HMV, 키데일랜드 오사카 우메다점, 돈키호테 등에서도 판매 예정",
            "대상 상품 3,300엔 이상 구매 시 구매처별 랜덤카드·뱃지 미러 특전",
        ],
        "tip": "가격은 공식 발표 표시가(세금 포함 엔화)입니다. 팝업 외 매장 판매 정보는 추후 LINE FRIENDS 공식 HP에 공개 예정입니다.",
    },
    "specs": [
        ["발매", "2027-01-22(금)~ 순차 발매"],
        ["팝업", "LINE FRIENDS SQUARE SHIBUYA 1F · 2027-01-22~2027-02-08"],
        ["콜라보", "LINE FRIENDS 15주년 × 산리오 캐릭터즈 (헬로키티·브라운 생일파티 콘셉트)"],
        ["가격", "440~2,750엔 (세금 포함)"],
        ["판매처", "LINE FRIENDS SQUARE SHIBUYA · 온라인 스토어 · AEON·HMV·키데일랜드 오사카 우메다점·돈키호테 등"],
        ["특징", "서로를 안고 있는 헬로키티·브라운 마스코트 · 랜덤 마스코트 전 8종 · 아패럴 스티커로 꾸미는 토트백"],
    ],
    "note": "2026-12-27 LINE Friends Japan 공식 발표(PR TIMES, 12.25)와 Dtimes 소개에서 확인했습니다. LINE FRIENDS 15주년을 기념해 산리오 캐릭터즈와의 콜라보 아이템을 2027년 1월 22일부터 시부야 팝업과 온·오프라인에서 판매합니다. 마스코트·토트백·리버시블 포치 등 라인업이며 가격은 공식 발표 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티브라운",
    "direct_url": "https://todaykitty.kr/#jp-linefriends-sanrio-15th-2027",
}

ROPE = {
    "id": "jp-ropepicnic-kitty-hitsuji-2027",
    "date": DATE,
    "date_label": "2027.1.1 발매 · D-5",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "ROPÉ PICNIC × 헬로키티 2027 을미년(ひつじ) 컬렉션 10종",
    "subtitle": "2027.1.1 발매 · 양의 해 헬로키티 & PICNIC DOG · 니트 6,490엔·보아 후드 5,489엔·에코백 2,200엔",
    "image": f"./assets/items/jp-ropepicnic-kitty-hitsuji-2027.jpg?v={IMG_VER}",
    "imageCredit": "©2026 SANRIO CO., LTD. APPROVAL NO. L671498 / ©JUN CO.,LTD.",
    "store": "J'aDoRe JUN ONLINE · 전국 ROPÉ PICNIC·KIDS·PASSAGE 매장 (일본)",
    "price": "2,200~6,490엔",
    "icon": "🐑",
    "link": "https://www.junonline.jp/special/hellokitty_ropepicnic/",
    "link_label": "ROPÉ PICNIC 공식 콜라보 페이지",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "ROPÉ PICNIC", "로페피크닉", "을미년", "ひつじ", "2027년 1월", "콜라보"],
    "sale_method": "온·오프라인",
    "sale_note": "2027-01-01(금·공휴일)~ WEB&매장 순차 판매 · J'aDoRe JUN ONLINE 선행예약 2026-12-04 12:00~ · 매장 판매 개시는 각 점포 연초 영업 시작일",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    "price_table": [
        {"name": "자카드 니트 풀오버 (GDM17000)", "released": "1.1", "price": "6,490엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "샤기 니트 카디건 (GDK17010)", "released": "1.1", "price": "6,490엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "KIDS 귀 달린 보아 후드 (GRK37000)", "released": "1.1", "price": "5,489엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "KIDS 이너 팬츠 부착 프리츠 스커트 (GRC37000)", "released": "1.1", "price": "4,499엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "DOG 모코모코 WEAR (GID37000)", "released": "1.1", "price": "4,389엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "DOG 함께 모코모코 블랭킷 (GID37010)", "released": "1.1", "price": "4,499엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "보아 페이스 2WAY 포치 & 백 (GIX37000)", "released": "1.1", "price": "5,489엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "샤기 니트 머플러 (GIN17000)", "released": "1.1", "price": "4,400엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "프린트 에코백 (GII37000)", "released": "1.1", "price": "2,200엔", "channel": "J'aDoRe JUN ONLINE·점포"},
        {"name": "미니 보아 페이스 포치 참 (GII37010)", "released": "1.1", "price": "2,750엔", "channel": "J'aDoRe JUN ONLINE·점포"},
    ],
    "channels": [
        {"label": "ROPÉ PICNIC 공식 콜라보 페이지", "url": "https://www.junonline.jp/special/hellokitty_ropepicnic/"},
        {"label": "J'aDoRe JUN ONLINE 발매 안내 (12.4)", "url": "https://www.junonline.jp/news/521909"},
    ],
    "stock_guide": {
        "app": "J'aDoRe JUN ONLINE (일본)",
        "steps": [
            "2026-12-04 12:00부터 J'aDoRe JUN ONLINE에서 선행 예약 접수",
            "2027-01-01(금·공휴일)부터 WEB&매장에서 순차 판매 (온라인은 1/2부터 순차 발송)",
            "매장 판매 시작일은 각 점포의 연초 영업 시작일",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 니트·카디건 일부 컬러는 WEB 한정입니다.",
    },
    "specs": [
        ["발매", "2027-01-01(금·공휴일)~ 순차 · 선행예약 2026-12-04 12:00~"],
        ["브랜드", "ROPÉ PICNIC (ロペピクニック · 주식회사 준) × HELLO KITTY"],
        ["라인업", "성인 니트·카디건, KIDS 보아 후드·스커트, DOG 웨어·블랭킷, 포치·머플러·에코백·포치 참 전 10종"],
        ["가격", "2,200~6,490엔 (세금 포함)"],
        ["판매처", "J'aDoRe JUN ONLINE · 전국 ROPÉ PICNIC·KIDS·PASSAGE 매장"],
        ["특징", "2027년 을미년(ひつじ) 양의 해 디자인 헬로키티 + PICNIC DOG"],
    ],
    "note": "2026-12-27 ROPÉ PICNIC 공식 콜라보 페이지와 J'aDoRe JUN ONLINE 발매 안내(12.4)에서 확인했습니다. 2027년 양의 해를 모티프로 한 헬로키티와 PICNIC DOG의 콜라보로, 1월 1일부터 전 10종이 판매됩니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물", "신년"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티로페피크닉",
    "direct_url": "https://todaykitty.kr/#jp-ropepicnic-kitty-hitsuji-2027",
}

GU = {
    "id": "jp-gu-sanrio-happy-heart-2027",
    "date": DATE,
    "date_label": "2027.1.18 발매 · D-22",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "GU × 산리오 캐릭터즈 HAPPY HEART COLLECTION (헬로키티·시나모롤)",
    "subtitle": "2027.1.18 발매 · 사틴 파자마 2,990엔·키즈 그래픽 T 990엔·라운지 세트 1,990엔 · 전 8종",
    "image": f"./assets/items/jp-gu-sanrio-happy-heart-2027.jpg?v={IMG_VER}",
    "imageCredit": "©2027 SANRIO CO., LTD. APPROVAL NO. L672841 / GU",
    "store": "GU 전국 매장 · GU 온라인 스토어 (일본)",
    "price": "990~2,990엔",
    "icon": "🩷",
    "link": "https://www.gu-global.com/jp/ja/products/E362782-000/00",
    "link_label": "GU 공식 상품 페이지 (사틴 파자마)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "시나모롤", "GU", "지유", "HAPPY HEART", "파자마", "콜라보"],
    "sale_method": "온·오프라인",
    "sale_note": "2027-01-18(월) 발매 (2027-01-25에서 앞당김) · GU 전국 매장·GU 온라인 스토어 · 일부 사이즈 온라인 전용",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-18", "label": "발매"},
    "price_table": [
        {"name": "[WOMEN] 사틴 파자마 (긴팔·릴랙스 핏) Sanrio characters — 01 OFF WHITE / 69 NAVY", "released": "1.18", "price": "각 2,990엔", "channel": "GU 매장·온라인"},
        {"name": "[KIDS] GIRLS 그래픽 T Sanrio characters (3종)", "released": "1.18", "price": "각 990엔", "channel": "GU 매장·온라인"},
        {"name": "[KIDS] GIRLS 라운지 세트 (긴팔 & 롱팬츠, 3종)", "released": "1.18", "price": "각 1,990엔", "channel": "GU 매장·온라인"},
    ],
    "channels": [
        {"label": "GU 공식 상품 페이지 (사틴 파자마 E362782-000)", "url": "https://www.gu-global.com/jp/ja/products/E362782-000/00"},
        {"label": "발매일 1.18 앞당김 보도 (인사이드 12.14)", "url": "https://www.inside-games.jp/article/2026/12/14/192679.html"},
    ],
    "stock_guide": {
        "app": "GU 매장 · GU 온라인 스토어 (일본)",
        "steps": [
            "2027-01-18(월)부터 GU 전국 매장과 GU 온라인 스토어에서 판매",
            "WOMEN 사틴 파자마(XS~3XL, XS·XXL·3XL은 온라인 전용), KIDS 그래픽 T·라운지 세트(110~160cm, 110cm는 온라인 전용)",
        ],
        "tip": "가격은 GU 공식 표시가(세금 포함 엔화)입니다. 일부 사이즈는 온라인 스토어 전용입니다.",
    },
    "specs": [
        ["발매", "2027-01-18(월) (당초 1월 25일에서 앞당김)"],
        ["브랜드", "GU (ジーユー) × 산리오 캐릭터즈"],
        ["라인업", "WOMEN 사틴 파자마 2종 · KIDS 그래픽 T 3종 · KIDS 라운지 세트 3종 (전 8종)"],
        ["가격", "990~2,990엔 (세금 포함)"],
        ["소재", "사틴 파자마: 폴리에스터 100% (재활용 폴리에스터)"],
        ["특징", "HAPPY HEART COLLECTION — 헬로키티와 시나모롤의 행복한 순간을 하트·스위츠 모티프로 표현"],
    ],
    "note": "2026-12-27 GU 공식 상품 페이지에서 확인했습니다. GU가 산리오 캐릭터즈와 함께 내는 'HAPPY HEART COLLECTION'으로, 헬로키티·시나모롤을 그린 사틴 파자마와 키즈 그래픽 T·라운지 세트 전 8종이 2027년 1월 18일 발매됩니다(인사이드 보도, 12.14). 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티하트파자마",
    "direct_url": "https://todaykitty.kr/#jp-gu-sanrio-happy-heart-2027",
}

NAGAI = {
    "id": "jp-nagai-kitty-ribbon-2026",
    "date": DATE,
    "date_label": "12.26 GR8 선행 발매 · COMMON BASE 1.4",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "HIROSHI NAGAI × HELLO KITTY 신작 (리본 쿠션·L/S TEE·스티커 세트)",
    "subtitle": "12.26 GR8 선행 발매 · 일러스트레이터 나가이 히로시 × 헬로키티 · 리본 쿠션 각 9,900엔·L/S TEE 각 11,000엔·스티커 세트 1,980엔",
    "image": f"./assets/items/jp-nagai-kitty-ribbon-2026.jpg?v={IMG_VER}",
    "imageCredit": "HIROSHI NAGAI × HELLO KITTY / GR8",
    "store": "GR8 (라포레 하라주쿠 1F) · GR8 ONLINE STORE · COMMON BASE 온라인 스토어 (일본)",
    "price": "1,980~11,000엔",
    "icon": "🌴",
    "link": "https://www.gr8.jp/blog/%E6%B0%B8%E4%BA%95%E5%8D%9A-%E3%83%8F%E3%83%AD%E3%83%BC%E3%82%AD%E3%83%86%E3%82%A3-1?lng=ja",
    "link_label": "GR8 공식 발매 안내 (12.26)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "HIROSHI NAGAI", "나가이히로시", "永井博", "GR8", "콜라보", "쿠션", "롱슬리브"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-26(토) GR8 매장 11:00 · GR8 ONLINE 20:00 선행 발매 · COMMON BASE 온라인 스토어 2027-01-04(월) 예정",
    "channel_type": "both",
    "dday": {"type": "ongoing", "from": "2026-12-26"},
    "price_table": [
        {"name": "RIBBON CUSHION (전 5종 · 약 W52×H33×D16cm)", "released": "12.26", "price": "각 9,900엔", "channel": "GR8·GR8 ONLINE"},
        {"name": "L/S TEE (전 5종 · XS / S-M / L-XL)", "released": "12.26", "price": "각 11,000엔", "channel": "GR8·GR8 ONLINE"},
        {"name": "STICKER SET (전 2종 · 얼굴형·리본형)", "released": "12.26", "price": "각 1,980엔", "channel": "GR8·GR8 ONLINE"},
    ],
    "channels": [
        {"label": "GR8 공식 발매 안내 (2026.12.24)", "url": "https://www.gr8.jp/blog/%E6%B0%B8%E4%BA%95%E5%8D%9A-%E3%83%8F%E3%83%AD%E3%83%BC%E3%82%AD%E3%83%86%E3%82%A3?lng=ja"},
        {"label": "RIBBON CUSHION 상품 페이지", "url": "https://gr8.jp/products/hir26f-kthn-rc-untitled2"},
        {"label": "신작 소개 (NiEW 12.21)", "url": "https://niewmedia.com/news/2612nagaihirokitty/"},
    ],
    "stock_guide": {
        "app": "GR8 ONLINE STORE (일본)",
        "steps": [
            "2026-12-26(토)부터 GR8 매장(라포레 하라주쿠 1F)과 GR8 ONLINE STORE에서 선행 발매",
            "COMMON BASE 온라인 스토어는 2027-01-04(월) 발매 예정",
            "매장에서 완매되면 온라인 판매가 없을 수 있음",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 2026년 8월 첫 콜라보에 이은 신작입니다.",
    },
    "specs": [
        ["발매", "2026-12-26(토) GR8 선행 · COMMON BASE 2027-01-04 예정"],
        ["작가", "나가이 히로시 (永井博, HIROSHI NAGAI) × HELLO KITTY"],
        ["라인업", "RIBBON CUSHION 전 5종 · L/S TEE 전 5종 · STICKER SET 전 2종"],
        ["가격", "1,980~11,000엔 (세금 포함)"],
        ["소재", "쿠션: 폴리에스터 100% · L/S TEE: 면 100% · 스티커: 종이"],
        ["특징", "헬로키티의 리본과 실루엣을 테마로 한 나가이 히로시 아트워크"],
    ],
    "note": "2026-12-27 GR8 공식 발매 안내에서 확인했습니다. 2026년 8월 화제가 된 일러스트레이터 나가이 히로시와 헬로키티의 콜라보 두 번째 신작으로, 리본 쿠션·롱 슬리브 T·스티커 세트를 12월 26일 GR8에서 선행 발매했습니다. COMMON BASE 온라인 스토어는 2027년 1월 4일 예정입니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티나가이",
    "direct_url": "https://todaykitty.kr/#jp-nagai-kitty-ribbon-2026",
}

AARDVARK = {
    "id": "kr-aardvark-kitty-knitting-2026",
    "date": DATE,
    "date_label": "12.29 11:00 29CM 단독 · D-2",
    "badge": "국내 신상",
    "category": "굿즈",
    "title": "아드바크(AARDVARK) × 헬로키티 뜨개 컬렉션 (코바늘 세트·DIY 키트 6종)",
    "subtitle": "12.29 11시 29CM 단독 · 뜨개 브랜드 아드바크와 헬로키티 · 코바늘 세트·프로젝트 숄더백·리버서블 목도리·숄더백 DIY 키트",
    "image": f"./assets/items/kr-aardvark-kitty-knitting-2026.jpg?v={IMG_VER}",
    "imageCredit": "AARDVARK × HELLO KITTY (LUCK-D)",
    "store": "29CM (29에디션 단독) · 온라인",
    "price": "판매처 확인",
    "icon": "🧶",
    "link": "https://www.luck-d.com/agit/news/4005",
    "link_label": "LUCK-D 협업 발매 보도 (12.23)",
    "affiliate_links": {},
    "tags": ["아드바크", "AARDVARK", "헬로키티", "29CM", "29에디션", "뜨개", "코바늘", "DIY키트", "콜라보", "국내"],
    "sale_method": "온라인 판매",
    "sale_note": "2026-12-29(화) 11:00 29CM 29에디션 단독 발매 · 기획전 2026-12-29~2027-01-10 · 기획전 기간 전 상품 5% 할인 · 1차 입고 수량 한정",
    "channel_type": "online",
    "dday": {"type": "upcoming", "from": "2026-12-29", "label": "판매"},
    "price_table": [],
    "channels": [
        {"label": "LUCK-D 협업 발매 보도 (2026.12.23)", "url": "https://www.luck-d.com/agit/news/4005"},
        {"label": "29CM 아드바크 브랜드관", "url": "https://www.29cm.co.kr/store/brand/120809"},
        {"label": "아드바크 공식 스레드 (@aardvark_handmade_)", "url": "https://www.threads.com/@aardvark_handmade_"},
    ],
    "stock_guide": {
        "app": "29CM (29에디션)",
        "steps": [
            "2026-12-29(화) 오전 11시 29CM의 29에디션에서 단독 발매",
            "기획전 2026-12-29~2027-01-10 · 기간 내 전 상품 5% 할인",
            "1차 입고 수량 한정 · 오프라인 일반 매장에서는 판매하지 않음",
        ],
        "tip": "가격·재고는 실시간 확인 원칙에 따라 적지 않았습니다. 29CM 상품 페이지에서 확인하세요.",
    },
    "specs": [
        ["발매", "2026-12-29(화) 11:00"],
        ["기획전", "2026-12-29~2027-01-10 · 전 상품 5% 할인"],
        ["판매처", "29CM 29에디션 단독 (온라인)"],
        ["라인업", "코바늘 6종 세트 · 프로젝트 숄더백 · 리버서블 목도리 DIY 키트 · 헬로키티 숄더백 DIY 키트 · 비니 DIY 키트 · 헤어밴드 DIY 키트"],
        ["특징", "핸드메이드 뜨개 브랜드 아드바크(AARDVARK) × 헬로키티 · 난이도별 DIY 키트"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-27 아드바크 공식 안내와 LUCK-D 보도(12.23)에서 확인했습니다. 핸드메이드 뜨개 브랜드 아드바크가 헬로키티와 낸 한정 뜨개 컬렉션으로, 12월 29일 오전 11시 29CM의 '29에디션'에서 단독으로 열립니다. 1차 입고 수량이 한정입니다. 가격·재고는 실시간 확인 원칙에 따라 적지 않았습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티뜨개",
    "direct_url": "https://todaykitty.kr/#kr-aardvark-kitty-knitting-2026",
}

SAN_WALLET = {
    "id": "jp-san-hideakimihara-kitty-wallet-2026",
    "date": DATE,
    "date_label": "발매 중 · 12.27 확인",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "SAN HIDEAKI MIHARA × HELLO KITTY 메일형 가죽지갑 컬렉션",
    "subtitle": "발매 중 · 엔벨로프 모티프 'MAIL' 시리즈 × 헬로키티 트리콜로 총무늬 · 19,800~35,200엔 · 소가죽·양가죽",
    "image": f"./assets/items/jp-san-hideakimihara-kitty-wallet-2026.jpg?v={IMG_VER}",
    "imageCredit": "SAN HIDEAKI MIHARA / atelier FORMARE",
    "store": "atelier FORMARE 공식 스토어 · SAN HIDEAKI MIHARA 취급점 (일본)",
    "price": "19,800~35,200엔",
    "icon": "👛",
    "link": "https://atelier-formare.com/products/detail.php?c=1462&product_id=1375",
    "link_label": "atelier FORMARE 공식 상품 페이지 (2단 지갑)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "SAN HIDEAKI MIHARA", "지갑", "가죽", "프리미엄", "콜라보"],
    "sale_method": "온라인 판매",
    "sale_note": "atelier FORMARE 공식 스토어 등에서 판매 중 · 품번 SFO-001-KT·SMO-001-KT 등 7종",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "메일형 2단 지갑 SFO-001-KT (12.5×9.5×3cm)", "released": "판매 중", "price": "33,000엔", "channel": "atelier FORMARE"},
        {"name": "메일형 3단 지갑 SMO-001-KT (9.5×7×2.5cm)", "released": "판매 중", "price": "28,600엔", "channel": "atelier FORMARE"},
        {"name": "메일형 장지갑 SIF-001-KT", "released": "판매 중", "price": "35,200엔", "channel": "atelier FORMARE"},
        {"name": "라운드형 장지갑 RFL-001-KT", "released": "판매 중", "price": "35,200엔", "channel": "atelier FORMARE"},
        {"name": "라운드형 2단 지갑 RFS-001-KT", "released": "판매 중", "price": "30,800엔", "channel": "atelier FORMARE"},
        {"name": "가마구치 TRICOLOR GM-001-KT", "released": "판매 중", "price": "22,000엔", "channel": "atelier FORMARE"},
        {"name": "가마구치 Ver.Face Type GM-002-KT", "released": "판매 중", "price": "19,800엔", "channel": "atelier FORMARE"},
    ],
    "channels": [
        {"label": "atelier FORMARE 공식 상품 페이지 (2단 지갑)", "url": "https://atelier-formare.com/products/detail.php?c=1462&product_id=1375"},
        {"label": "SAN HIDEAKI MIHARA 지갑 목록", "url": "https://atelier-formare.com/products/list.php?category_id=145&maker_id=200"},
    ],
    "stock_guide": {
        "app": "atelier FORMARE 공식 스토어 (일본)",
        "steps": [
            "atelier FORMARE 공식 스토어에서 'SAN HIDEAKI MIHARA HELLO KITTY' 검색",
            "메일형(2단·3단·장지갑)·라운드형·가마구치 등 7종 중 선택",
            "주문 후 7일 이내 출하 안내 · 가격·재고는 상품 페이지에서 확인",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 소가죽·양가죽 소재이며 베트남 생산입니다.",
    },
    "specs": [
        ["브랜드", "SAN HIDEAKI MIHARA (サンヒデアキミハラ) × HELLO KITTY"],
        ["라인업", "메일형 2단·3단·장지갑, 라운드형 장지갑·2단 지갑, 가마구치 2종 (전 7종)"],
        ["가격", "19,800~35,200엔 (세금 포함)"],
        ["소재", "소가죽 · 양가죽 (엠보싱·에나멜 가공)"],
        ["생산국", "베트남"],
        ["특징", "엔벨로프(봉투) 모티프 'MAIL' 시리즈 · 헬로키티 트리콜로 총무늬 프린트"],
    ],
    "note": "2026-12-27 atelier FORMARE 공식 스토어에서 확인했습니다. SAN HIDEAKI MIHARA의 인기 '메일형(봉투형)' 지갑 시리즈를 헬로키티 트리콜로 총무늬 프린트로 만든 콜라보 컬렉션입니다. 표면 소가죽에 엠보싱·에나멜 가공을 더했으며 19,800~35,200엔(세금 포함)입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티메일지갑",
    "direct_url": "https://todaykitty.kr/#jp-san-hideakimihara-kitty-wallet-2026",
}

EAR_TOTE = {
    "id": "jp-ear-papillonner-kitty-resin-tote-2026",
    "date": DATE,
    "date_label": "WEB 한정 재판매 중 · 12.27 확인",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "ear PAPILLONNER × 헬로키티 수지 부품 토트백 (撥水)",
    "subtitle": "WEB 한정 재판매 중 · 70년대 레트로 키티 패턴 안감·리본 수지 파츠 · 미니 11,000엔~L 18,700엔",
    "image": f"./assets/items/jp-ear-papillonner-kitty-resin-tote-2026.jpg?v={IMG_VER}",
    "imageCredit": "©2026 SANRIO CO., LTD. APPROVAL NO. L670188 / PAL CLOSET",
    "store": "PAL CLOSET (WEB 한정) · ear PAPILLONNER 매장 (일본)",
    "price": "11,000~18,700엔",
    "icon": "🖤",
    "link": "https://www.palcloset.jp/display/item/EAZ5061512A0002",
    "link_label": "PAL CLOSET 공식 상품 페이지 (M 사이즈)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "ear PAPILLONNER", "이어파피요네", "토트백", "가방", "콜라보", "재판매"],
    "sale_method": "온라인 판매",
    "sale_note": "2026-11-27 7:00부터 WEB 한정 재판매 · PAL CLOSET · 미니·S·M·L 4사이즈 (撥水)",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "미니 사이즈 수지 부품 토트백 (撥水)", "released": "재판매 중", "price": "11,000엔", "channel": "PAL CLOSET WEB 한정"},
        {"name": "S 사이즈 수지 부품 토트백 (撥水)", "released": "재판매 중", "price": "16,500엔", "channel": "PAL CLOSET WEB 한정"},
        {"name": "M 사이즈 수지 부품 토트백 (撥水)", "released": "재판매 중", "price": "17,600엔", "channel": "PAL CLOSET WEB 한정"},
        {"name": "L 사이즈 수지 부품 토트백 (撥水)", "released": "재판매 중", "price": "18,700엔", "channel": "PAL CLOSET WEB 한정"},
    ],
    "channels": [
        {"label": "PAL CLOSET 공식 상품 페이지 (M 사이즈)", "url": "https://www.palcloset.jp/display/item/EAZ5061512A0002"},
        {"label": "HELLO KITTY × ear 상품 목록", "url": "https://www.palcloset.jp/display/display/?mode=zSearch&section_cd=26earHELLOKITTY"},
        {"label": "ear PAPILLONNER 공식 블로그 (11.24 재판매 안내)", "url": "https://www.palcloset.jp/addons/pal/blog/detail/?article_id=1068765"},
    ],
    "stock_guide": {
        "app": "PAL CLOSET (일본)",
        "steps": [
            "PAL CLOSET에서 'HELLO KITTY ear コラボ樹脂パーツトートバッグ' 검색",
            "미니·S·M·L 사이즈 중 선택 (WEB 한정 재판매)",
            "상품 페이지에서 재고·가격 확인",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 재판매분은 WEB 한정입니다.",
    },
    "specs": [
        ["재판매", "2026-11-27(금) 7:00~ · WEB 한정"],
        ["브랜드", "ear PAPILLONNER (이어 파피요네 · 팔) × HELLO KITTY"],
        ["사이즈", "미니 · S · M · L (M: 持ち手44cm·높이27cm·상단 폭42cm·바닥 폭38cm·밑면 폭14cm·숄더 70~122cm·730g)"],
        ["소재", "폴리에스터 (表地·裏地)"],
        ["특징", "수지 파츠가 헬로키티 리본 모양 · 70년대 레트로 키티 패턴 안감 · 撥水 · A4 수납 · 숄더 스트랩 탈착"],
        ["가격", "11,000~18,700엔 (세금 포함)"],
    ],
    "note": "2026-12-27 PAL CLOSET 상품 페이지(재고 있음)와 ear PAPILLONNER 공식 블로그(11.24)에서 확인했습니다. 2026년 11월 27일 7시부터 WEB 한정으로 재판매 중인 헬로키티×ear 콜라보 토트백입니다. 수지 파츠가 헬로키티 리본 모양이고 안감이 70년대 레트로 키티 패턴입니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티이어토트",
    "direct_url": "https://todaykitty.kr/#jp-ear-papillonner-kitty-resin-tote-2026",
}

SWEET = {
    "id": "jp-sweet-202702-mardi-kitty-furoku",
    "date": DATE,
    "date_label": "2027.1.12 발매 · D-16",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "sweet 2027년 2월호 부록 마르디 메크르디 × 헬로키티 (토트백·보아 포치)",
    "subtitle": "2027.1.12 발매 · 舟形(배 모양) 토트백 & 보아 포치 2점 세트 · 1,890엔 · 증간은 미니 지갑&스티커",
    "image": f"./assets/items/jp-sweet-202702-mardi-kitty-furoku.jpg?v={IMG_VER}",
    "imageCredit": "© 2027 SANRIO CO., LTD. APPROVAL NO. L673950 / 宝島社",
    "store": "전국 서점 · 온라인 서점 (일본)",
    "price": "1,890엔",
    "icon": "👜",
    "link": "https://sweetweb.jp/archives/190596/",
    "link_label": "sweet 공식 부록 안내 (12.16)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "sweet", "스위트", "마르디메크르디", "Mardi Mercredi", "잡지 부록", "토트백"],
    "sale_method": "온·오프라인",
    "sale_note": "2027-01-12(화) 발매 · 宝島社 sweet 2027년 2월호 특별부록 (1,890엔) · 증간호는 미니 지갑&스티커 3점 세트",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-12", "label": "발매"},
    "price_table": [
        {"name": "sweet 2027년 2월호 [부록] 舟形 토트백 & 보아 포치 2점 세트", "released": "1.12", "price": "1,890엔", "channel": "서점·온라인 서점"},
        {"name": "sweet 2027년 2월호 증간 [부록] 미니 지갑 & 스티커 2매 3점 세트", "released": "1.12", "price": "1,890엔", "channel": "서점·온라인 서점"},
    ],
    "channels": [
        {"label": "sweet 공식 부록 안내 (2026.12.16)", "url": "https://sweetweb.jp/archives/190596/"},
        {"label": "宝島チャンネル 상품 페이지", "url": "https://store.tkj.jp/view/item/000000022892"},
    ],
    "stock_guide": {
        "app": "일본 서점 · 온라인 서점",
        "steps": [
            "2027-01-12(화) 전국 서점·온라인 서점에서 sweet 2027년 2월호 발매",
            "부록: 마르디 메크르디 × 헬로키티 舟形 토트백(약 20×26×12cm) & 보아 포치(약 10×13×6cm) 2점 세트",
            "동시 발매 증간호에는 미니 지갑 & 스티커 2매 3점 세트가 부록",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 온라인 예약은 조기 품절될 수 있습니다.",
    },
    "specs": [
        ["발매", "2027-01-12(화)"],
        ["부록", "Mardi Mercredi × HELLO KITTY 舟形 토트백 & 보아 포치 2점 세트"],
        ["사이즈", "토트백 약 20×26(최대)×12cm · 보아 포치 약 10(최대)×13(최대)×6cm"],
        ["가격", "1,890엔 (세금 포함) / 증간호 1,890엔"],
        ["출판", "宝島社"],
        ["특징", "한국 브랜드 마르디 메크르디와 sweet 부록 첫 콜라보 · 모노톤 토트·핑크 보아 포치"],
    ],
    "note": "2026-12-27 sweet 공식 부록 안내(12.16)와 宝島チャンネル 상품 페이지에서 확인했습니다. 2027년 2월호 특별부록으로 마르디 메크르디×헬로키티 舟形 토트백과 보아 포치 2점 세트가 들어갑니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품", "문구·다이어리"],
    "dm_keyword": "키티마르디",
    "direct_url": "https://todaykitty.kr/#jp-sweet-202702-mardi-kitty-furoku",
}

PETITMAIN = {
    "id": "jp-petitmain-sanrio-hitsuji-2027",
    "date": DATE,
    "date_label": "2027.1.1 순차 발매 · D-5",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "petit main × 산리오 캐릭터즈 2027 을미년 컬렉션 9종",
    "subtitle": "2027.1.1 순차 발매 · 양의 해로 변신한 헬로키티·쿠로미·마이멜로디·마이스위트피아노 · 550~3,520엔",
    "image": f"./assets/items/jp-petitmain-sanrio-hitsuji-2027.jpg?v={IMG_VER}",
    "imageCredit": "© 2026 SANRIO CO., LTD. / petit main",
    "store": "전국 petit main 매장 · 나루미야 온라인 (일본)",
    "price": "550~3,520엔",
    "icon": "🐑",
    "link": "https://www.sanrio.co.jp/news/goods/mx-petit-main-20261224/",
    "link_label": "산리오 공식 발매 안내 (12.24)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "헬로키티", "petit main", "프티마인", "키즈", "을미년", "ひつじ", "콜라보"],
    "sale_method": "온·오프라인",
    "sale_note": "2027-01-01(금·공휴일)부터 순차 발매 · 전국 petit main 매장 · 나루미야 온라인(일부 아이템 선행 예약)",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    "price_table": [
        {"name": "刺しゅうカットパンツ (자수 커트 팬츠 · 90~130cm)", "released": "1.1", "price": "각 2,970엔", "channel": "petit main·나루미야"},
        {"name": "ヒツジグラフィック長袖Tシャツ (양 그래픽 장袖 T · 90~130cm)", "released": "1.1", "price": "각 2,970엔", "channel": "petit main·나루미야"},
        {"name": "ヒツジモチーフドッキングトレーナー (도킹 트레이너 · 90~130cm)", "released": "1.1", "price": "각 3,520엔", "channel": "petit main·나루미야"},
        {"name": "フェイスチャーム", "released": "1.1", "price": "1,870엔", "channel": "petit main·나루미야"},
        {"name": "フェイスポシェット", "released": "1.1", "price": "3,520엔", "channel": "petit main·나루미야"},
        {"name": "ループタオル", "released": "1.1", "price": "1,100엔", "channel": "petit main·나루미야"},
        {"name": "プリントハンカチ", "released": "1.1", "price": "550엔", "channel": "petit main·나루미야"},
        {"name": "刺しゅうクルーソックス (자수 크루 삭스 · SS~L)", "released": "1.1", "price": "각 770엔", "channel": "petit main·나루미야"},
        {"name": "マルチフリル巾着 (멀티 프릴 킨챠쿠)", "released": "1.1", "price": "2,090엔", "channel": "petit main·나루미야"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.24)", "url": "https://www.sanrio.co.jp/news/goods/mx-petit-main-20261224/"},
    ],
    "stock_guide": {
        "app": "petit main 매장 · 나루미야 온라인 (일본)",
        "steps": [
            "2027-01-01(금·공휴일)부터 전국 petit main 매장에서 순차 발매",
            "일부 아이템은 나루미야 온라인에서 선행 예약 접수 중",
            "매장별 입고·재고 상황이 다를 수 있음",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 아동복 사이즈는 90~130cm입니다.",
    },
    "specs": [
        ["발매", "2027-01-01(금·공휴일)~ 순차"],
        ["브랜드", "petit main (プティマイン) × 산리오 캐릭터즈"],
        ["라인업", "키즈 의류 3종 · 페이스 참 · 페이스 포셋 · 루프 타월 · 프린트 손수건 · 크루 삭스 · 멀티 프릴 킨챠쿠 (전 9종)"],
        ["가격", "550~3,520엔 (세금 포함)"],
        ["판매처", "전국 petit main 매장 · 나루미야 온라인"],
        ["특징", "2027년 을미년 양으로 변신한 헬로키티·쿠로미·마이멜로디·마이스위트피아노"],
    ],
    "note": "2026-12-27 산리오 공식 발매 안내(12.24)에서 확인했습니다. 키즈 아동복 브랜드 petit main이 산리오 캐릭터즈와 함께 내는 을미년 콜라보로, 2027년 1월 1일부터 전국 petit main 매장에서 순차 발매됩니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물", "신년"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티프티맹",
    "direct_url": "https://todaykitty.kr/#jp-petitmain-sanrio-hitsuji-2027",
}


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
        "date_label": "상시 판매 · 12.27 확인",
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


KR_LAB_NECK = jewelry(
    "kr-jewelry-14k-lab-diamond-necklace-kitty",
    "산리오 헬로키티주얼리 시그니처 14K골드 랩그로운 다이아몬드 목걸이 HLGN368LAB",
    "프리미엄 14K 골드 랩그로운 다이아몬드 헬로키티 펜던트 목걸이 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637565",
    "HLGN368LAB", "목걸이", "14K 골드 · 랩그로운 다이아몬드", "헬로키티 펜던트",
    "키티랩다이아목걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 14K 골드 랩그로운 다이아몬드 목걸이로, 라인업 최상위 가격대의 프리미엄 제품입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "랩그로운다이아몬드", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 · 랩그로운 다이아몬드 헬로키티 펜던트"]],
)

KR_298_NECK = jewelry(
    "kr-jewelry-14k-gold-necklace-hlgn298p-kitty",
    "산리오 헬로키티주얼리 14K골드 목걸이 HLGN298-P",
    "프리미엄 14K 골드 헬로키티 모티프 목걸이 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637626",
    "HLGN298-P", "목걸이", "14K 골드", "펜던트",
    "키티298목걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 목걸이 HLGN298-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 · 헬로키티 모티프 펜던트"]],
)

KR_051_NECK = jewelry(
    "kr-jewelry-14k-gold-signature-necklace-hlgn051-kitty",
    "산리오 헬로키티주얼리 시그니쳐 14K골드 목걸이 HLGN051",
    "프리미엄 14K 골드 시그니쳐 헬로키티 페이스 펜던트 목걸이 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637825",
    "HLGN051", "목걸이", "14K 골드", "헬로키티 페이스 펜던트",
    "키티051목걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니쳐 14K 골드 목걸이 HLGN051입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "시그니쳐", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 · 헬로키티 페이스 펜던트"]],
)

KR_291_NECK = jewelry(
    "kr-jewelry-14k-gold-heart-necklace-hlgn291p-kitty",
    "산리오 헬로키티주얼리 14K골드 하트 목걸이 HLGN291P",
    "프리미엄 14K 골드 하트 목걸이 · 헬로키티·하트 펜던트 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637808",
    "HLGN291P", "목걸이", "14K 골드", "하트 펜던트",
    "키티14k하트목걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 하트 목걸이 HLGN291P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "하트", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 · 하트 펜던트"]],
)

KR_LAB_EAR = jewelry(
    "kr-jewelry-14k-lab-diamond-earrings-kitty",
    "산리오 헬로키티주얼리 시그니처 14K골드 랩그로운 다이아몬드 귀걸이 HLGE368LAB",
    "프리미엄 14K 골드 랩그로운 다이아몬드 헬로키티 스터드 귀걸이 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637837",
    "HLGE368LAB", "귀걸이", "14K 골드 · 랩그로운 다이아몬드", "헬로키티 스터드",
    "키티랩다이아귀걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 14K 골드 랩그로운 다이아몬드 귀걸이 HLGE368LAB입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "랩그로운다이아몬드", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 · 랩그로운 다이아몬드 헬로키티 스터드"]],
)

KR_051P_EAR = jewelry(
    "kr-jewelry-14k-gold-signature-earrings-hlge051p-kitty",
    "산리오 헬로키티주얼리 시그니쳐 14K골드 귀걸이 HLGE051-P",
    "프리미엄 14K 골드 시그니쳐 헬로키티 스터드 귀걸이 (P) · 핑크 원석 포인트 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637644",
    "HLGE051-P", "귀걸이", "14K 골드", "헬로키티 스터드",
    "키티051귀걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니쳐 14K 골드 귀걸이 HLGE051-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "시그니쳐", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 · 헬로키티 스터드 · 핑크 원석 포인트 (P)"]],
)

KR_051PW_EAR = jewelry(
    "kr-jewelry-14k-gold-signature-earrings-hlge051pw-kitty",
    "산리오 헬로키티주얼리 시그니쳐 14K골드 귀걸이 HLGE051-PW",
    "프리미엄 14K 골드 시그니쳐 헬로키티 스터드 귀걸이 (PW) · 화이트 원석 포인트 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637664",
    "HLGE051-PW", "귀걸이", "14K 골드", "헬로키티 스터드",
    "키티051화이트귀걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니쳐 14K 골드 귀걸이 HLGE051-PW입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "시그니쳐", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 · 헬로키티 스터드 · 화이트 원석 포인트 (PW)"]],
)

KR_CHAIN_LONG = jewelry(
    "kr-jewelry-14k-gold-chain-long-earrings-kitty",
    "산리오 헬로키티주얼리 14K골드 체인 롱귀걸이 HLGE250-P",
    "프리미엄 14K 골드 체인 롱귀걸이 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637846",
    "HLGE250-P", "롱귀걸이", "14K 골드", "체인 롱 스타일",
    "키티롱귀걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 체인 롱귀걸이 HLGE250-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "롱귀걸이", "14K골드", "체인", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 체인 롱귀걸이"]],
)

KR_252_EAR = jewelry(
    "kr-jewelry-14k-gold-earrings-hlge252p-kitty",
    "산리오 헬로키티주얼리 14K골드 귀걸이 HLGE252-P",
    "프리미엄 14K 골드 헬로키티 스터드 귀걸이 · 원석 포인트 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637786",
    "HLGE252-P", "귀걸이", "14K 골드", "헬로키티 스터드",
    "키티252귀걸이",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 귀걸이 HLGE252-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 헬로키티 스터드 · 원석 포인트"]],
)

KR_PIERCING = jewelry(
    "kr-jewelry-14k-gold-piercing-5types-kitty",
    "산리오 헬로키티주얼리 14K골드 피어싱 5종 택1 HLGE2545678",
    "프리미엄 14K 골드 헬로키티 피어싱 5종 중 택1 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637598",
    "HLGE2545678", "피어싱 (5종 택1)", "14K 골드", "5종 중 1개 선택",
    "키티피어싱",
    "2026-12-27 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 피어싱 5종 택1 상품입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "피어싱", "14K골드", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 헬로키티 피어싱 · 5종 옵션 중 택1"]],
)

NEW_ITEMS = [
    RUSSET,
    AWAJI,
    LINEFRIENDS,
    ROPE,
    GU,
    NAGAI,
    AARDVARK,
    SAN_WALLET,
    EAR_TOTE,
    SWEET,
    PETITMAIN,
    KR_LAB_NECK,
    KR_298_NECK,
    KR_051_NECK,
    KR_291_NECK,
    KR_LAB_EAR,
    KR_051P_EAR,
    KR_051PW_EAR,
    KR_CHAIN_LONG,
    KR_252_EAR,
    KR_PIERCING,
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
    data["notice"] = "가격·재고·행사 기간은 2026-12-27 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
