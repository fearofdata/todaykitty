#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 09:22 '타 채널 일일 소싱' — 신규 11건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 채널(29CM) 1건은 가격을 '판매처 확인'으로 두고 페이지에서 확인한 사실만 옮겼다.
  (올리브영 2026 어워즈/연말 선물 기획전 후보 B000001005526 과 동일 상품이지만
   올리브영 페이지가 Cloudflare 차단으로 열리지 않아 29CM 판매 페이지로 반영)
- 일본 공식 발매 안내(산리오 공식 news 12.16~12.18) 10건은 공식 발표 고정가(엔화)만 옮겼다.

1) cm29-insta360-go-ultra-kitty — 인스타360 GO Ultra 헬로키티 리미티드 에디션 (29CM)
2) jp-chibitomo-secret-keychain-2026 — 산리오 시크릿 ちびっとも 키홀더 3종 (12.24 발매)
3) jp-ftoys-idol-omamori-keychain — 에프토이즈 키미에몬☆아이돌 오마모리풍 키홀더 (발매 중)
4) jp-sega-yumyum-mart-snack — 세가 페이브 Kawaii YumYum MART 스낵 (발매 중)
5) jp-shirohato-kitty-bra-shorts — HELLO KITTY × Mon cher pigeon* 노와이어 브라·쇼츠 세트 (발매 중)
6) jp-morimoto-lame-gamaguchi — 모리모토산교 라메가마구치 (12월 하순 발매 · 예약 접수 중)
7) jp-bleague-sanrio-collab-2026 — B.LEAGUE × 산리오 캐릭터즈 콜라보 굿즈 (12.26 팝업 선행)
8) jp-econeco-kitty-collab — ECONECO × 산리오 캐릭터즈 봉제인형·마스코트 참 (발매 중)
9) jp-asknowas-pet-walking-bag — AS KNOW AS plus 산리오 캐릭터즈 산책 가방 (12.24 발매)
10) jp-bandai-ouen-potato-stick — 반다이 키미오오엔! 포테토스틱 (12.21 발매)
11) jp-shobido-card-case-2026 — 쇼비도 SA 카드케이스 (발매 중)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

CM29_INSTA360 = {
    "id": "cm29-insta360-go-ultra-kitty",
    "date": "2026-12-20",
    "date_label": "상시 판매 · 12.20 확인",
    "badge": "29CM",
    "category": "굿즈",
    "title": "인스타360 GO Ultra 헬로키티 리미티드 에디션",
    "subtitle": "핑크 키티 에디션 액션캠 · 29CM 리미티드 오더 · 무료배송 · 3일 이내 배송 시작",
    "image": "./assets/items/cm29-insta360-go-ultra-kitty.jpg?v=2026122001",
    "imageCredit": "인스타360 / 29CM",
    "store": "29CM",
    "price": "판매처 확인",
    "icon": "📷",
    "link": "https://www.29cm.co.kr/products/4004475",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["29CM", "인스타360", "액션캠", "카메라", "리미티드", "키티", "신상"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM · 무료배송 (제주·도서산간 8,000원 추가) · 3일 이내 배송 시작 · 리미티드 오더",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/4004475"},
        {"label": "29CM 인스타360 브랜드관", "url": "https://www.29cm.co.kr/store/brand/89612"},
    ],
    "stock_guide": {
        "app": "29CM",
        "steps": [
            "29CM에서 '인스타360 GO Ultra 헬로키티'로 검색",
            "상품 페이지에서 재고·배송 일정 확인 (3일 이내 배송 시작)",
            "29CM 무료배송 (제주·도서산간 8,000원 추가)",
        ],
        "tip": "2026-12-20 29CM 상품 페이지에서 확인한 상품입니다. 가격·할인은 판매처에서 확인하세요. 실시간 가격은 싣지 않습니다.",
    },
    "specs": [
        ["품명", "[360/PRD] Insta360 GO Ultra x Hello Kitty (품번 6942590200573)"],
        ["브랜드", "인스타360 (Insta360) / 주식회사 이수 인터내셔널"],
        ["분류", "컴퓨터/디지털 > 사진 > 카메라"],
        ["제조국", "중국"],
        ["배송", "무료배송 · 3일 이내 배송 시작"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-20 29CM 상품 페이지에서 확인했습니다. 올리브영 2026 어워즈/연말 선물 기획전 후보(상품번호 B000001005526)와 동일 상품이며, 올리브영 페이지가 해외 접속 차단(Cloudflare)으로 열리지 않아 29CM 판매 페이지 링크로 반영합니다. 가격은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["여행·테마파크", "패션·소품"],
    "dm_keyword": "고울트라키티",
    "direct_url": "https://todaykitty.kr/#cm29-insta360-go-ultra-kitty",
}

JP_CHIBITOMO = {
    "id": "jp-chibitomo-secret-keychain-2026",
    "date": "2026-12-20",
    "date_label": "12.24 발매 · D-4",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오캐릭터즈 시크릿 ちびっとも 키홀더 3종 (기모노·에네기모노·마네키네코)",
    "subtitle": "12.24 발매 · 시크릿 키홀더 각 8종 랜덤 · 기모노·에네기모노·마네키네코 테마 · 각 946엔",
    "image": "./assets/items/jp-chibitomo-secret-keychain-2026.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
    "price": "각 946엔",
    "icon": "🎎",
    "link": "https://www.sanrio.co.jp/news/goods/mx-chibitomo-202612/",
    "link_label": "산리오 공식 발매 안내 (12.16)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "치비토모", "키홀더", "블라인드", "12월 24일"],
    "sale_method": "온·오프라인",
    "sale_note": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 · 12/24(목) 10:00 발매 (온라인 확인 9:30~)",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
    "price_table": [
        {"name": "シークレットキーホルダー 着物 (전 8종)", "released": "12.24", "price": "각 946엔", "channel": "산리오 매장·온라인"},
        {"name": "シークレットキーホルダー 縁起物 (전 8종)", "released": "12.24", "price": "각 946엔", "channel": "산리오 매장·온라인"},
        {"name": "シークレットキーホルダー まねき猫 (전 8종)", "released": "12.24", "price": "각 946엔", "channel": "산리오 매장·온라인"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.16)", "url": "https://www.sanrio.co.jp/news/goods/mx-chibitomo-202612/"},
    ],
    "stock_guide": {
        "app": "산리오 온라인숍 (일본)",
        "steps": [
            "12/24(목) 10:00부터 산리오 직영점·백화점 산리오 코너, 산리오 온라인숍에서 발매 (온라인 상품 확인은 9:30~)",
            "기모노·에네기모노·마네키네코 3가지 테마, 각 시리즈 전 8종 랜덤(시크릿 타입)",
            "1인당 각 시리즈 8개까지 구매 제한 (매장 12/24~27 · 온라인 12/24~28)",
            "전 8종이 모두 든 컴플리트 세트로도 구매 가능 (점포·재고에 따라 다름)",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.24(목) 10:00"],
        ["라인업", "シークレットキーホルダー 着物·縁起物·まねき猫 (각 전 8종 랜덤)"],
        ["가격", "각 946엔 (세금 포함)"],
        ["판매처", "산리오 직영점·백화점 산리오 코너, 산리오 온라인숍"],
        ["구매 제한", "1인 각 시리즈 8개까지 (매장 12/24~27 · 온라인 12/24~28)"],
    ],
    "note": "2026-12-16 산리오 공식 발매 안내(日)에서 확인했습니다. 코스튬으로 변신하는 작은 친구 'ちびっとも' 시리즈의 시크릿 키홀더 3종(기모노·에네기모노·마네키네코)이며 각 8종 랜덤입니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "치비토모키티",
    "direct_url": "https://todaykitty.kr/#jp-chibitomo-secret-keychain-2026",
}

JP_FTOYS = {
    "id": "jp-ftoys-idol-omamori-keychain",
    "date": "2026-12-20",
    "date_label": "발매 중 · 12.18 공개",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오캐릭터즈 키미니무츄☆아이돌 오마모리풍 키홀더 (에프토이즈)",
    "subtitle": "발매 중 · 헬로키티 등 전 10종 랜덤 · 키홀더+대지+츄잉껌 · 각 385엔",
    "image": "./assets/items/jp-ftoys-idol-omamori-keychain.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "일본 편의점·슈퍼 과자 코너 · 가전 양판점 완구 코너 · 홈비 숍 (일본)",
    "price": "385엔",
    "icon": "🍬",
    "link": "https://www.sanrio.co.jp/news/goods/mx-ftoys-keyholder-20261218/",
    "link_label": "산리오 공식 발매 안내 (12.18)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "에프토이즈", "키홀더", "블라인드", "오마모리", "발매 중"],
    "sale_method": "현장 판매",
    "sale_note": "편의점·슈퍼 과자 코너, 가전 양판점 완구 코너, 홈비 숍, 모형점, 전문점 등에서 발매 중",
    "channel_type": "offline",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "キミに夢中☆アイドルのお守り風キーホルダー (전 10종 랜덤)", "released": "발매 중", "price": "각 385엔", "channel": "편의점·슈퍼 과자 코너 등"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/mx-ftoys-keyholder-20261218/"},
        {"label": "에프토이즈 상품 정보", "url": "https://f-toys.net/item/kiminimuchu_acrylic/"},
    ],
    "stock_guide": {
        "app": "일본 편의점·슈퍼 등 매장",
        "steps": [
            "편의점·슈퍼 과자 코너, 가전 양판점 완구 코너, 홈비 숍, 모형점, 전문점 등에서 발매 중",
            "키홀더 1개 + 귀여운 대지 1장 + 츄잉껌 1알 구성 (전 10종 랜덤)",
            "헬로키티·마이멜로디·쿠로미·포무포무푸린·시나모롤 등 10종",
        ],
        "tip": "가격은 메이커 희망 소매가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.18 공개)"],
        ["구성", "키홀더 1개 + 대지 1장 + 츄잉껌 1알"],
        ["라인업", "헬로키티, 마이멜로디, 쿠로미, 포무포무푸린, 시나모롤, 포챠코, 태신사무, 배츠마루, 한교동, 아히루노페크루&케로케로케로피 (전 10종 랜덤)"],
        ["가격", "각 385엔 (세금 포함)"],
        ["판매처", "편의점·슈퍼 과자 코너, 가전 양판점 완구 코너, 홈비 숍, 모형점, 전문점 등"],
    ],
    "note": "2026-12-18 산리오 공식 발매 안내(日)에서 확인했습니다. 에프토이즈·컨펙트의 '키미에몬☆아이돌 오마모리풍 키홀더' 캔디토이로, 전 10종 랜덤입니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "에프토이즈키티",
    "direct_url": "https://todaykitty.kr/#jp-ftoys-idol-omamori-keychain",
}

JP_YUMYUM = {
    "id": "jp-sega-yumyum-mart-snack",
    "date": "2026-12-20",
    "date_label": "발매 중 · 12.17 공개",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "세가 페이브 Kawaii YumYum MART 스낵 (헬로키티 칩스 등 전 6종)",
    "subtitle": "발매 중 · 스낵 포치 안 캐릭터 인형 · 헬로키티 칩스 등 6종 · 각 1,980엔",
    "image": "./assets/items/jp-sega-yumyum-mart-snack.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "전국 장난감 매장 · 세가 페이브 스토어 · Amazon 등 EC (일본)",
    "price": "각 1,980엔",
    "icon": "🍟",
    "link": "https://www.sanrio.co.jp/news/goods/mx-kawaii-yumyum-mart-20261217/",
    "link_label": "산리오 공식 발매 안내 (12.17)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "세가 페이브", "봉제", "포치", "스낵", "발매 중"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 장난감 매장 · 세가 페이브 스토어·Amazon 등 EC · 발매 중",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "Kawaii YumYum MART スナック (전 6종)", "released": "발매 중", "price": "각 1,980엔", "channel": "장난감 매장·EC"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.17)", "url": "https://www.sanrio.co.jp/news/goods/mx-kawaii-yumyum-mart-20261217/"},
        {"label": "세가 토이 산리오 라인업", "url": "https://www.segatoys.co.jp/brand/sanrio/"},
        {"label": "세가 페이브 스토어 산리오 컬렉션", "url": "https://segafavestore.jp/collections/sanrio-hobby"},
    ],
    "stock_guide": {
        "app": "세가 페이브 스토어 (일본)",
        "steps": [
            "전국 장난감 매장·세가 페이브 스토어·Amazon 등 EC에서 발매 중",
            "스낵 포치 안에 캐릭터 모티프 봉제 인형이 들어 있는 구성",
            "헬로키티(칩스)·쿠로미(밀크초콜릿)·시나모롤(팝콘)·마이멜로디(딸기쿠키)·배츠마루(센베)·한교동(소다캔디) 전 6종",
        ],
        "tip": "가격은 메이커 희망 소매가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.17 공개)"],
        ["라인업", "헬로키티 칩스, 쿠로미 밀크초콜릿, 시나모롤 팝콘, 마이멜로디 딸기쿠키, 배츠마루 센베, 한교동 소다캔디 (전 6종)"],
        ["가격", "각 1,980엔 (세금 포함 · 메이커 희망 소매가)"],
        ["판매처", "전국 장난감 매장, 세가 페이브 스토어, Amazon 등 EC"],
        ["브랜드", "세가 페이브 (Kawaii YumYum MART 제2탄)"],
    ],
    "note": "2026-12-17 산리오 공식 발매 안내(日)에서 확인했습니다. 세가 페이브 봉제 브랜드 'Kawaii YumYum MART'의 산리오 제2탄 스낵 테마로, 스낵 모양 포치 안에 캐릭터 봉제 인형이 들어 있습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "야무야무키티",
    "direct_url": "https://todaykitty.kr/#jp-sega-yumyum-mart-snack",
}

JP_SHIROHATO = {
    "id": "jp-shirohato-kitty-bra-shorts",
    "date": "2026-12-20",
    "date_label": "발매 중 · 12.16 공개",
    "badge": "일본 현지",
    "category": "패션·언더웨어",
    "title": "HELLO KITTY × Mon cher pigeon* 노와이어 브라·쇼츠 세트",
    "subtitle": "발매 중 · 블랙·아이보리 2색 · M/L/LL · 레이스 속 키티 · 각 2,970엔",
    "image": "./assets/items/jp-shirohato-kitty-bra-shorts.jpg?v=2026122001",
    "imageCredit": "SHIROHATO / 산리오 (SANRIO CO., LTD.)",
    "store": "SHIROHATO 공식 통판 · ZOZOTOWN·라쿠텐·Yahoo!쇼핑·Qoo10 등",
    "price": "각 2,970엔",
    "icon": "🎀",
    "link": "https://www.sanrio.co.jp/news/goods/kt-shirohato-underwear-20261216/",
    "link_label": "산리오 공식 발매 안내 (12.16)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "SHIROHATO", "언더웨어", "브라렛", "레이스", "발매 중"],
    "sale_method": "온라인 판매",
    "sale_note": "SHIROHATO 공식 통판 · 라쿠텐·Yahoo!쇼핑·ZOZOTOWN·Qoo10 등 EC · 발매 중",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "HELLO KITTY × Mon cher pigeon* ノンワイヤーブラジャー ショーツ セット", "released": "발매 중", "price": "각 2,970엔", "channel": "SHIROHATO 공식·EC"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.16)", "url": "https://www.sanrio.co.jp/news/goods/kt-shirohato-underwear-20261216/"},
        {"label": "SHIROHATO 공식 통판 이벤트 페이지", "url": "https://www.wakudoki.ne.jp/l/pc/event/mcp_sanrio2026"},
    ],
    "stock_guide": {
        "app": "SHIROHATO 공식 통판 (일본)",
        "steps": [
            "SHIROHATO 공식 통판·라쿠텐·Yahoo!쇼핑·ZOZOTOWN·Qoo10 등에서 발매 중",
            "블랙·아이보리 2색, 사이즈 M/L/LL",
            "레이스 안에 키티 얼굴이 들어간 노와이어 브라·쇼츠 세트, 리본 프런트 참",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.16 공개)"],
        ["구성", "노와이어 브라+쇼츠 세트"],
        ["색상", "블랙, 아이보리 (2색)"],
        ["사이즈", "M / L / LL"],
        ["가격", "각 2,970엔 (세금 포함)"],
        ["판매처", "SHIROHATO 공식 통판, 라쿠텐·Yahoo!쇼핑·ZOZOTOWN·Qoo10 등"],
    ],
    "note": "2026-12-16 산리오 공식 발매 안내(日)에서 확인했습니다. SHIROHATO의 'Mon cher pigeon*'가 헬로키티와 콜라보한 노와이어 브라·쇼츠 세트입니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "시로하토키티",
    "direct_url": "https://todaykitty.kr/#jp-shirohato-kitty-bra-shorts",
}

JP_MORIMOTO = {
    "id": "jp-morimoto-lame-gamaguchi",
    "date": "2026-12-20",
    "date_label": "12월 하순 발매 · 예약 접수 중",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "모리모토산교 산리오캐릭터즈 라메가마구치 (전 6종)",
    "subtitle": "12월 하순 발매 · 반짝이는 라메 비닐 동전지갑 · 헬로키티 등 6종 · 각 770엔",
    "image": "./assets/items/jp-morimoto-lame-gamaguchi.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "전국 양판점·팬시숍 · 모리모토산교 온라인숍 (일본)",
    "price": "각 770엔",
    "icon": "👛",
    "link": "https://www.sanrio.co.jp/news/goods/mx-morimoto-clasp-purse-20261217/",
    "link_label": "산리오 공식 발매 안내 (12.17)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "모리모토산교", "가마구치", "동전지갑", "라메", "12월 하순"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 양판점·팬시숍 · 모리모토산교 온라인숍 예약 접수 중 · 12월 하순 일반 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "ラメがまぐち (전 6종)", "released": "12월 하순", "price": "각 770엔", "channel": "양판점·팬시숍·온라인숍"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.17)", "url": "https://www.sanrio.co.jp/news/goods/mx-morimoto-clasp-purse-20261217/"},
    ],
    "stock_guide": {
        "app": "모리모토산교 온라인숍 (일본)",
        "steps": [
            "모리모토산교 온라인숍에서 예약 접수 중 (일반 발매는 12월 하순)",
            "전국 양판점·팬시숍에서도 12월 하순부터 일반 발매",
            "헬로키티·쿠로미·마이멜로디·슈가바니즈·시나모롤·우사하나 전 6종",
            "라메 비닐 소재라 반짝이는 배경 위에 캐릭터가 들어간 큰 가마구치",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026년 12월 하순 (온라인숍 예약 접수 중)"],
        ["라인업", "헬로키티, 쿠로미, 마이멜로디, 슈가바니즈, 시나모롤, 우사하나 (전 6종)"],
        ["가격", "각 770엔 (세금 포함)"],
        ["소재", "비닐 (라메 가공)"],
        ["판매처", "전국 양판점·팬시숍, 모리모토산교 온라인숍"],
    ],
    "note": "2026-12-17 산리오 공식 발매 안내(日)에서 확인했습니다. 라메 비닐 소재의 큰 가마구치로 동전지갑·소품함으로 쓸 수 있습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "라메가마구치",
    "direct_url": "https://todaykitty.kr/#jp-morimoto-lame-gamaguchi",
}

JP_BLEAGUE = {
    "id": "jp-bleague-sanrio-collab-2026",
    "date": "2026-12-20",
    "date_label": "12.26 팝업 선행 판매",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "B.LEAGUE × 산리오 캐릭터즈 콜라보 굿즈 (전 6아이템)",
    "subtitle": "12.26 팝업 선행 · 헬로키티 등 12캐릭터 · 무뉴구루미 키링·앉은자세 파우치 등 550~2,980엔",
    "image": "./assets/items/jp-bleague-sanrio-collab-2026.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "and ST TOKYO 팝업 · B.LEAGUE 공식 온라인숍 · IG 아레나 (일본)",
    "price": "550~2,980엔",
    "icon": "🏀",
    "link": "https://www.sanrio.co.jp/news/goods/mx-bleague-20261218/",
    "link_label": "산리오 공식 발매 안내 (12.18)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "B.LEAGUE", "농구", "콜라보", "팝업", "12월 26일"],
    "sale_method": "현장 판매",
    "sale_note": "12/26(토)~2027/1/11(월·공휴일) and ST TOKYO 팝업 선행 · 2027/1/15~17 IG 아레나 · 일부 아이템은 1월 하순 이후 일부 경기장",
    "channel_type": "offline",
    "dday": {"type": "upcoming", "from": "2026-12-26", "label": "팝업 선행"},
    "price_table": [
        {"name": "むにゅぐるみキーホルダー (전 12종)", "released": "12.26", "price": "각 2,500엔", "channel": "팝업·공식숍"},
        {"name": "おすわり巾着 (전 5종)", "released": "12.26", "price": "각 2,980엔", "channel": "팝업·공식숍"},
        {"name": "おなまえキーホルダー (전 12종)", "released": "12.26", "price": "각 1,200엔", "channel": "팝업·공식숍"},
        {"name": "スクエアラメポーチ (전 6종)", "released": "12.26", "price": "각 1,800엔", "channel": "팝업·공식숍"},
        {"name": "ホログラムステッカー (전 12종)", "released": "12.26", "price": "각 550엔", "channel": "팝업·공식숍"},
        {"name": "ハンドタオル", "released": "12.26", "price": "1,000엔", "channel": "팝업·공식숍"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/mx-bleague-20261218/"},
        {"label": "B.LEAGUE ALL-STAR 2027 공식 사이트", "url": "https://www.bleague.jp/all-stargame2027/"},
    ],
    "stock_guide": {
        "app": "and ST TOKYO 팝업 (일본 도쿄)",
        "steps": [
            "12/26(토)~2027/1/11(월·공휴일) and ST TOKYO(도쿄 하라주쿠 WITH HARAJUKU 1F) 팝업에서 선행 판매",
            "2027/1/15(금)~17(일) IG 아레나(아이치) B.LEAGUE ALL-STAR 2027 공식 굿즈 숍에서도 판매",
            "むにゅぐるみキーホルダー·おすわり巾着은 2027년 1월 하순 이후 일부 경기장에서도 판매",
            "클럽별 판매 여부는 다름 (자세한 내용은 각 클럽 발표)",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["판매 시작", "2026.12.26(토) 팝업 선행"],
        ["팝업 기간", "2026.12.26~2027.1.11 (and ST TOKYO)"],
        ["라인업", "むにゅぐるみキーホルダー 12종 2,500엔 · おすわり巾着 5종 2,980엔 · 이름 키홀더 12종 1,200엔 · 스퀘어 라메 파우치 6종 1,800엔 · 홀로그램 스티커 12종 550엔 · 핸드타월 1,000엔"],
        ["캐릭터", "헬로키티, 마이멜로디, 쿠로미, 시나모롤, 포무포무푸린, 포챠코, 한교동, 아히루노페크루, 배츠마루, 우사하나, 구데타마, 코로코로크린"],
        ["판매처", "and ST TOKYO 팝업, IG 아레나 공식 굿즈 숍, B.LEAGUE 공식 온라인숍"],
    ],
    "note": "2026-12-18 산리오 공식 발매 안내(日)에서 확인했습니다. 일본 프로농구 B.LEAGUE와 산리오 캐릭터즈의 콜라보 굿즈로, 12/26부터 and ST TOKYO 팝업에서 선행 판매합니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품", "선물·파티"],
    "dm_keyword": "비리그키티",
    "direct_url": "https://todaykitty.kr/#jp-bleague-sanrio-collab-2026",
}

JP_ECONECO = {
    "id": "jp-econeco-kitty-collab",
    "date": "2026-12-20",
    "date_label": "발매 중 · 12.16 공개",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "ECONECO × 산리오 캐릭터즈 봉제인형·마스코트 참 (헬로키티 등 4종)",
    "subtitle": "발매 중 · 헬로키티·마이멜로디·쿠로미·시나모롤 · 봉제 3,960엔 / 참 1,980엔",
    "image": "./assets/items/jp-econeco-kitty-collab.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "전국 팬시숍 · nipopo 온라인숍 (일본)",
    "price": "1,980~3,960엔",
    "icon": "🧸",
    "link": "https://www.sanrio.co.jp/news/goods/mx-econeco-20261216/",
    "link_label": "산리오 공식 발매 안내 (12.16)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "ECONECO", "콜라보", "봉제", "마스코트", "발매 중"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 팬시숍 · nipopo 온라인숍 등에서 발매 중",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "ぬいぐるみ (전 4종)", "released": "발매 중", "price": "각 3,960엔", "channel": "팬시숍·nipopo"},
        {"name": "マスコットチャーム (전 4종)", "released": "발매 중", "price": "각 1,980엔", "channel": "팬시숍·nipopo"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.16)", "url": "https://www.sanrio.co.jp/news/goods/mx-econeco-20261216/"},
        {"label": "nipopo 봉제인형 상품 페이지", "url": "https://ndionline.net/collections/sanrio/products/econecosanrio_plushtoy"},
        {"label": "nipopo 마스코트 참 상품 페이지", "url": "https://ndionline.net/collections/sanrio/products/econecosanrio_mc"},
    ],
    "stock_guide": {
        "app": "nipopo 온라인숍 (일본)",
        "steps": [
            "전국 팬시숍·nipopo 온라인숍 등에서 발매 중",
            "캐릭터는 마이멜로디·쿠로미·헬로키티·시나모롤 4종",
            "봉제인형(각 3,960엔)과 마스코트 참(각 1,980엔) 2가지 타입",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.16 공개)"],
        ["캐릭터", "마이멜로디, 쿠로미, 헬로키티, 시나모롤 (전 4종)"],
        ["구성", "봉제인형 각 3,960엔 · 마스코트 참 각 1,980엔"],
        ["판매처", "전국 팬시숍, nipopo 온라인숍 등"],
        ["콜라보", "일러스트레이터 에코네코 (ECONECO)"],
    ],
    "note": "2026-12-16 산리오 공식 발매 안내(日)에서 확인했습니다. 일러스트레이터 에코네코(ECONECO)와 산리오 캐릭터즈의 콜라보 봉제인형·마스코트 참입니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "에코네코키티",
    "direct_url": "https://todaykitty.kr/#jp-econeco-kitty-collab",
}

JP_ASKNOWAS = {
    "id": "jp-asknowas-pet-walking-bag",
    "date": "2026-12-20",
    "date_label": "12.24 발매 · 12.18 ZOZOTOWN 선행 예약",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "AS KNOW AS plus × 산리오 캐릭터즈 산책 가방 (헬로키티 등 전 7종)",
    "subtitle": "12.24 발매 · 2WAY 숄더 · 보틀 홀더·마너백 포켓 · 보아 얼굴 · 각 4,950엔",
    "image": "./assets/items/jp-asknowas-pet-walking-bag.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "AS KNOW AS plus 취급점 · ZOZOTOWN · 라쿠텐 패션 (일본)",
    "price": "각 4,950엔",
    "icon": "🐕",
    "link": "https://www.sanrio.co.jp/news/goods/mx-asknowas-pet-goods-20261216/",
    "link_label": "산리오 공식 발매 안내 (12.16)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "AS KNOW AS plus", "강아지", "산책", "가방", "12월 24일"],
    "sale_method": "온·오프라인",
    "sale_note": "ZOZOTOWN·라쿠텐 패션 선행 예약 12/18(금) 18:00~ · 전국 취급점 12/24(목) 10:00 발매",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
    "price_table": [
        {"name": "お散歩バッグ (전 7종)", "released": "12.24", "price": "각 4,950엔", "channel": "취급점·ZOZOTOWN·라쿠텐 패션"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.16)", "url": "https://www.sanrio.co.jp/news/goods/mx-asknowas-pet-goods-20261216/"},
    ],
    "stock_guide": {
        "app": "AS KNOW AS plus 취급점 (일본)",
        "steps": [
            "ZOZOTOWN·라쿠텐 패션에서는 12/18(금) 18:00부터 선행 예약",
            "전국 AS KNOW AS plus 취급점에서 12/24(목) 10:00 발매",
            "캐릭터는 헬로키티·한교동·쿠로미·포무포무푸린·포챠코·우사하나·시나모롤 전 7종",
            "2WAY 숄더 사양, 보틀 홀더·마너백 포켓 포함, 캐릭터 얼굴은 보아 소재",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.24(목) 10:00 (ZOZOTOWN·라쿠텐 패션 선행 예약 12.18 18:00~)"],
        ["라인업", "헬로키티, 한교동, 쿠로미, 포무포무푸린, 포챠코, 우사하나, 시나모롤 (전 7종)"],
        ["가격", "각 4,950엔 (세금 포함)"],
        ["사양", "2WAY 숄더, 보틀 홀더·마너백 포켓 부착, 캐릭터 얼굴 보아 소재"],
        ["판매처", "AS KNOW AS plus 취급점, ZOZOTOWN, 라쿠텐 패션"],
    ],
    "note": "2026-12-16 산리오 공식 발매 안내(日)에서 확인했습니다. AS KNOW AS plus의 반려견 산책 가방 라인으로, 헬로키티 등 전 7종입니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "산책가방키티",
    "direct_url": "https://todaykitty.kr/#jp-asknowas-pet-walking-bag",
}

JP_BANDAI = {
    "id": "jp-bandai-ouen-potato-stick",
    "date": "2026-12-20",
    "date_label": "12.21 발매 · D-1",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "반다이 산리오캐릭터즈 키미오오엔! 포테토스틱 (버터간장맛)",
    "subtitle": "12.21 발매 · 응원 스티커 전 26종 랜덤 1장 · 32g · 각 181엔",
    "image": "./assets/items/jp-bandai-ouen-potato-stick.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "전국 양판점 과자 코너 등 (일본)",
    "price": "181엔",
    "icon": "🥔",
    "link": "https://www.sanrio.co.jp/news/goods/mx-bandai-potato-sticks-20261218/",
    "link_label": "산리오 공식 발매 안내 (12.18)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "반다이", "포테토스틱", "스티커", "과자", "12월 21일"],
    "sale_method": "현장 판매",
    "sale_note": "12/21(월)부터 전국 양판점 과자 코너 등에서 발매",
    "channel_type": "offline",
    "dday": {"type": "upcoming", "from": "2026-12-21", "label": "발매"},
    "price_table": [
        {"name": "サンリオキャラクターズ きみをおうえん！ポテトスティック", "released": "12.21", "price": "각 181엔", "channel": "양판점 과자 코너"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.18)", "url": "https://www.sanrio.co.jp/news/goods/mx-bandai-potato-sticks-20261218/"},
        {"label": "반다이 캔디 상품 페이지", "url": "https://www.bandai.co.jp/candy/products/2026/4570117934728000.html"},
    ],
    "stock_guide": {
        "app": "일본 양판점 과자 코너",
        "steps": [
            "12/21(월)부터 전국 양판점 과자 코너 등에서 발매",
            "포테토스틱(버터간장맛) 32g + 응원 스티커 1장 (전 26종 랜덤)",
            "스티커는 매트한 입체감의 로제트·상장 타입 등 26종",
        ],
        "tip": "가격은 메이커 희망 소매가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "2026.12.21(월)"],
        ["구성", "포테토스틱(버터간장맛) 32g + 응원 스티커 1장 (전 26종 랜덤)"],
        ["가격", "각 181엔 (세금 포함 · 메이커 희망 소매가)"],
        ["판매처", "전국 양판점 과자 코너 등"],
        ["브랜드", "반다이"],
    ],
    "note": "2026-12-18 산리오 공식 발매 안내(日)에서 확인했습니다. 반다이의 산리오 캐릭터즈 응원 콘셉트 과자로, 헬로키티 등 캐릭터 스티커가 1장 들어 있습니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티"],
    "dm_keyword": "포테토키티",
    "direct_url": "https://todaykitty.kr/#jp-bandai-ouen-potato-stick",
}

JP_SHOBIDO = {
    "id": "jp-shobido-card-case-2026",
    "date": "2026-12-20",
    "date_label": "발매 중 · 12.16 공개",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "쇼비도 산리오캐릭터즈 SA 카드케이스 (헬로키티 등 전 6종)",
    "subtitle": "발매 중 · 폭신한 소재+펄 장식 · 헬로키티 등 6종 · 각 2,200엔",
    "image": "./assets/items/jp-shobido-card-case-2026.jpg?v=2026122001",
    "imageCredit": "산리오 (SANRIO CO., LTD.)",
    "store": "전국 버라이어티숍·잡화점 · 쇼비도 온라인스토어 (일본)",
    "price": "각 2,200엔",
    "icon": "💳",
    "link": "https://www.sanrio.co.jp/news/goods/mx-shobido-card-case-20261216/",
    "link_label": "산리오 공식 발매 안내 (12.16)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "쇼비도", "카드케이스", "파우치", "발매 중"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 버라이어티스토어·잡화점 · 쇼비도 ONLINE STORE 등에서 발매 중",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "SAカードケースシリーズ (전 6종)", "released": "발매 중", "price": "각 2,200엔", "channel": "버라이어티숍·온라인스토어"},
    ],
    "channels": [
        {"label": "산리오 공식 발매 안내 (2026.12.16)", "url": "https://www.sanrio.co.jp/news/goods/mx-shobido-card-case-20261216/"},
        {"label": "쇼비도 온라인스토어 상품 페이지", "url": "https://x.gd/jxynz"},
    ],
    "stock_guide": {
        "app": "쇼비도 온라인스토어 (일본)",
        "steps": [
            "전국 버라이어티스토어·잡화점, 쇼비도 ONLINE STORE 등에서 발매 중",
            "캐릭터는 헬로키티·마이멜로디·쿠로미·시나모롤·포챠코·한교동 전 6종",
            "폭신한 소재와 펄 장식이 포인트인 카드케이스",
        ],
        "tip": "가격은 공식 발표가(세금 포함 엔화)입니다. 국내 판매 여부는 확인되지 않았습니다.",
    },
    "specs": [
        ["발매", "발매 중 (2026.12.16 공개)"],
        ["라인업", "헬로키티, 마이멜로디, 쿠로미, 시나모롤, 포챠코, 한교동 (전 6종)"],
        ["가격", "각 2,200엔 (세금 포함)"],
        ["특징", "폭신한 소재 + 펄 장식"],
        ["판매처", "전국 버라이어티스토어·잡화점, 쇼비도 ONLINE STORE 등"],
    ],
    "note": "2026-12-16 산리오 공식 발매 안내(日)에서 확인했습니다. 쇼비도(粧美堂)의 SA 카드케이스 시리즈로 전 6종입니다. 가격은 공식 발표가(세금 포함 엔화)입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "카드케이스키티",
    "direct_url": "https://todaykitty.kr/#jp-shobido-card-case-2026",
}

NEW_ITEMS = [
    # 최종 순서(위에서부터): 29CM → 산리오 시크릿 키홀더 → 발매 중 5종 → 12월 하순/12.24/12.26/12.21
    CM29_INSTA360,
    JP_CHIBITOMO,
    JP_FTOYS,
    JP_YUMYUM,
    JP_SHIROHATO,
    JP_MORIMOTO,
    JP_BLEAGUE,
    JP_ECONECO,
    JP_ASKNOWAS,
    JP_BANDAI,
    JP_SHOBIDO,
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
            raise SystemExit("[x] 이미 있는 dm_keyword: %s" % new["dm_keyword"])
        img = ROOT / new["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        ids.add(new["id"])
        kws.add(new.get("dm_keyword"))

    for new in reversed(NEW_ITEMS):
        items.insert(0, new)

    data["updated"] = "2026-12-20"
    data["notice"] = "가격·재고·행사 기간은 2026-12-20 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
