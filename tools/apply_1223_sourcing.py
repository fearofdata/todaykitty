#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 10:05 '타 채널 일일 소싱' — 신규 9건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내 채널(스타벅스·신세계쇼핑) 4건은 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발매 안내(산리오·시마무라(인사이드 보도)·쥰 PR TIMES) 5건은 공식 발표 고정가(엔화)만 옮겼다.

1) jp-shimamura-black-cushion-tissue-2026 — 시마무라 산리오 캐릭터즈 블랙 쿠션·티슈박스커버 (12.23 발매)
2) jp-tabekko-sanrio-collab-2026 — たべっ子どうぶつ×산리오 캐릭터즈 (12.22 판매 시작)
3) jp-amour-heart-sanrio-2026 — 모리모토산교×스튜디오하늘×산리오 '아무르 하트 시리즈' (12.22)
4) jp-manekineko-kitty-2026 — 산리오 まねき猫 디자인 시리즈 (12.24 발매)
5) jp-vis-kitty-tweed-bag-2026 — VIS×헬로키티 퀼팅 체인백·리본 미들 토트백·트위드 니트 (12.24 발매)
6) sb-snowball-demitasse-kitty — 스타벅스 스위트 헬로키티 스노우볼 데미 머그 89ml (12.24 07:00)
7) kr-jewelry-nabi-silver-necklace-kitty — 산리오 헬로키티주얼리 나비컬렉션 실버 목걸이 (프리미엄)
8) kr-jewelry-nabi-silver-bracelet-kitty — 산리오 헬로키티주얼리 나비컬렉션 실버 팔찌 (프리미엄)
9) kr-jewelry-tennis-silver-bracelet-kitty — 산리오 헬로키티주얼리 실버 테니스 팔찌 (프리미엄)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-23"
IMG_VER = "2026122301"

SHIMAMURA = {
    "id": "jp-shimamura-black-cushion-tissue-2026",
    "date": DATE,
    "date_label": "12.23 발매 · 시마무라 매장·온라인",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "시마무라 산리오 캐릭터즈 블랙 쿠션·티슈박스커버 (12.23 발매)",
    "subtitle": "12.23 발매 · 블랙·그레이 톤 · 스토퍼 프리 시트 쿠션 1,990엔 · 시트 쿠션 890엔 · 멀티 쿠션 990엔 · 티슈박스커버 1,490엔 · 헬로키티·쿠로미·배드바츠마루",
    "image": f"./assets/items/jp-shimamura-black-cushion-tissue-2026.jpg?v={IMG_VER}",
    "imageCredit": "しまむら (SHIMAMURA) / © SANRIO",
    "store": "시마무라 전국 매장 · 시마무라파크 온라인 (일본)",
    "price": "890~1,990엔",
    "icon": "🖤",
    "link": "https://www.inside-games.jp/article/2026/12/22/193184.html",
    "link_label": "발매 보도 (인사이드 12.22)",
    "affiliate_links": {},
    "tags": ["일본", "시마무라", "しまむら", "쿠션", "티슈커버", "산리오", "컬래버"],
    "sale_method": "온·오프라인",
    "sale_note": "전국 시마무라 매장 · 시마무라파크 온라인 15:00~ · 2026.12.23(수) 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "ストッパー付きフリーシートクッション (헬로키티·쿠로미·배드바츠마루)", "released": "12.23", "price": "각 1,990엔", "channel": "시마무라"},
        {"name": "ストッパー付きシートクッション (헬로키티·쿠로미·배드바츠마루)", "released": "12.23", "price": "각 890엔", "channel": "시마무라"},
        {"name": "マルチクッション (헬로키티·쿠로미·배드바츠마루)", "released": "12.23", "price": "각 990엔", "channel": "시마무라"},
        {"name": "ティッシュボックスカバー (헬로키티·쿠로미·배드바츠마루)", "released": "12.23", "price": "각 1,490엔", "channel": "시마무라"},
    ],
    "channels": [
        {"label": "발매 보도 (인사이드 12.22)", "url": "https://www.inside-games.jp/article/2026/12/22/193184.html"},
    ],
    "stock_guide": {
        "app": "시마무라 (일본)",
        "steps": [
            "12.23(수)부터 전국 시마무라 매장에서 판매",
            "같은 날 15:00부터 시마무라파크(온라인스토어)에서도 판매",
            "헬로키티·쿠로미·배드바츠마루 3캐릭터 전개 — 품번 319-0448~319-0459",
        ],
        "tip": "2026-12-22 인사이드 보도에서 확인한 상품입니다. 가격은 세금 포함 엔화 표시가(本体 890~1,990円)입니다.",
    },
    "specs": [
        ["발매", "2026.12.23(수) · 온라인 15:00~"],
        ["브랜드", "しまむら (SHIMAMURA) × 산리오캐릭터즈"],
        ["라인업", "ストッパー付きフリーシートクッション · ストッパー付きシートクッション · マルチクッション · ティッシュボックスカバー"],
        ["캐릭터", "헬로키티 · 쿠로미 · 배드바츠마루"],
        ["가격", "890 ~ 1,990엔 (세금 포함)"],
        ["판매처", "전국 시마무라 매장, 시마무라파크 온라인"],
    ],
    "note": "2026-12-23 인사이드 발매 보도(12.22)와 시마무라 공식 발표 내용에서 확인했습니다. 블랙·그레이 톤의 산리오캐릭터즈 쿠션 4종과 티슈박스커버로, 헬로키티·쿠로미·배드바츠마루 3캐릭터가 각각 준비됩니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["홈리빙·자취방", "패션·소품"],
    "dm_keyword": "시마무라블랙쿠션",
    "direct_url": "https://todaykitty.kr/#jp-shimamura-black-cushion-tissue-2026",
}

TABEKKO = {
    "id": "jp-tabekko-sanrio-collab-2026",
    "date": DATE,
    "date_label": "12.22 판매 시작 · 아니마루!",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "たべっ子どうぶつ × 산리오 캐릭터즈 (스타일업 마스코트 라이온군×헬로키티 등)",
    "subtitle": "12.22 판매 시작 · 라이온군×헬로키티 스타일업 마스코트 3,520엔 · 미니어처 피규어 컬렉션 10종 각 1,650엔 · 가면무도회 마스코트 미러 10종 각 1,430엔",
    "image": f"./assets/items/jp-tabekko-sanrio-collab-2026.jpg?v={IMG_VER}",
    "imageCredit": "たべっ子どうぶつ × 산리오캐릭터즈 / © SANRIO",
    "store": "아니마루! (TBS·MBS 애니 공식 온라인) · TBS 스토어 · TOHO시네마즈 (일본)",
    "price": "1,430~3,520엔",
    "icon": "🦁",
    "link": "https://www.sanrio.co.jp/news/goods/mx-tbs-tabekko-20261222/",
    "link_label": "산리오 공식 안내 (12.22)",
    "affiliate_links": {},
    "tags": ["일본", "たべっ子どうぶつ", "다베코", "산리오", "컬래버", "마스코트"],
    "sale_method": "온·오프라인",
    "sale_note": "아니마루! 온라인 판매 중 · 2027.1.8(금)~ TBS 스토어·TOHO시네마즈 순차 발매",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "스타일업 마스코트 らいおんくん×ハローキティ", "released": "12.22", "price": "3,520엔", "channel": "아니마루!"},
        {"name": "미니어처 피규어 컬렉션 (전 10종)", "released": "12.22", "price": "각 1,650엔", "channel": "아니마루!"},
        {"name": "미니어처 피규어 컬렉션 BOX", "released": "12.22", "price": "16,500엔", "channel": "아니마루!"},
        {"name": "着ぐるみマスコットミラー (전 10종)", "released": "12.22", "price": "각 1,430엔", "channel": "아니마루!"},
    ],
    "channels": [
        {"label": "산리오 공식 안내 (12.22)", "url": "https://www.sanrio.co.jp/news/goods/mx-tbs-tabekko-20261222/"},
        {"label": "아니마루! 특설 페이지", "url": "https://animaru.jp/anmr/shop/prg/tabekko"},
    ],
    "stock_guide": {
        "app": "아니마루! (일본)",
        "steps": [
            "TBS·MBS 애니 공식 온라인 스토어 '아니마루!'에서 판매 중",
            "2027.1.8(금)부터 TBS 스토어(도쿄)·전국 TOHO시네마즈에서 순차 판매",
            "일부 TOHO시네마즈 지점은 취급 없음 · 도에서는 미니어처 피규어 BOX 미취급",
        ],
        "tip": "2026-12-22 산리오 공식 안내에서 확인한 상품입니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["판매 시작", "2026.12.22(화) 아니마루! · 2027.1.8(금)~ TBS 스토어·TOHO시네마즈"],
        ["브랜드", "たべっ子どうぶつ (기리코) × 산리오캐릭터즈"],
        ["라인업", "스타일업 마스코트 라이온군×헬로키티 · 미니어처 피규어 컬렉션 10종 · 가면무도회 마스코트 미러 10종"],
        ["가격", "1,430 ~ 3,520엔 (세금 포함)"],
        ["판매처", "아니마루! 온라인, TBS 스토어, TOHO시네마즈"],
    ],
    "note": "2026-12-22 산리오 공식 안내에서 확인했습니다. たべっ子どうぶつ(다베코 동물)와 산리오캐릭터즈의 신작 콜라보로, 라이온군×헬로키티 스타일업 마스코트 3,520엔·미니어처 피규어 컬렉션 10종·가면무도회 마스코트 미러 10종이 나옵니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "다베코키티",
    "direct_url": "https://todaykitty.kr/#jp-tabekko-sanrio-collab-2026",
}

AMOUR = {
    "id": "jp-amour-heart-sanrio-2026",
    "date": DATE,
    "date_label": "12.22 판매 중 · 전국 양판점",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "모리모토산교 × 스튜디오하늘 × 산리오 캐릭터즈 아무르 하트 시리즈",
    "subtitle": "12.22 공개 · 누이구루미 마스코트 세트(헬로키티&포포) 각 3,300엔 · 페이스 포치 각 2,860엔 · 누이구루미용 칼라 1,320엔",
    "image": f"./assets/items/jp-amour-heart-sanrio-2026.jpg?v={IMG_VER}",
    "imageCredit": "森本産業 × Studio Haneul / © SANRIO",
    "store": "전국 양판점 · 모리모토산교 온라인숍 (일본)",
    "price": "1,320~3,300엔",
    "icon": "💗",
    "link": "https://www.sanrio.co.jp/news/goods/mx-morimoto-20261222/",
    "link_label": "산리오 공식 안내 (12.22)",
    "affiliate_links": {},
    "tags": ["일본", "모리모토산교", "스튜디오하늘", "산리오", "컬래버", "누이구루미"],
    "sale_method": "온·오프라인",
    "sale_note": "발매 중 · 전국 양판점, 모리모토산교 온라인숍",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "누이구루미 마스코트 세트 (헬로키티&포포·쿠로미&타르트·시나모롤&팜)", "released": "12.22", "price": "각 3,300엔", "channel": "전국 양판점"},
        {"name": "페이스 포치 (쿠로미&타르트·시나모롤&팜)", "released": "12.22", "price": "각 2,860엔", "channel": "전국 양판점"},
        {"name": "누이구루미용 칼라 (전 6종·랜덤)", "released": "12.22", "price": "단품 1,320엔 · BOX 7,920엔", "channel": "전국 양판점"},
    ],
    "channels": [
        {"label": "산리오 공식 안내 (12.22)", "url": "https://www.sanrio.co.jp/news/goods/mx-morimoto-20261222/"},
    ],
    "stock_guide": {
        "app": "모리모토산교 (일본)",
        "steps": [
            "전국 양판점 또는 모리모토산교 온라인숍에서 'アムールハート' 검색",
            "누이구루미 마스코트 세트(헬로키티&포포) / 페이스 포치 / 누이구루미용 칼라 중 선택",
            "칼라는 블라인드 포장이라 디자인 선택 불가 · BOX는 6개입",
        ],
        "tip": "2026-12-22 산리오 공식 안내에서 확인한 상품입니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["판매", "2026.12.22 공개 · 발매 중"],
        ["브랜드", "森本産業 × Studio Haneul (스튜디오하늘) × 산리오캐릭터즈"],
        ["라인업", "페이스 포치 2종 · 누이구루미 마스코트 세트 3종 · 누이구루미용 칼라 6종"],
        ["헬로키티", "누이구루미 마스코트 세트 '헬로키티&포포' · 칼라 '헬로키티'"],
        ["가격", "1,320 ~ 3,300엔 (세금 포함)"],
        ["판매처", "전국 양판점, 모리모토산교 온라인숍 등"],
    ],
    "note": "2026-12-22 산리오 공식 안내에서 확인했습니다. 모리모토산교가 스튜디오하늘과 산리오캐릭터즈의 한정 아트 '아무르 하트 시리즈'를 발매했습니다. 헬로키티는 누이구루미 마스코트 세트(헬로키티&포포)와 누이구루미용 칼라로 나옵니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "아무르하트키티",
    "direct_url": "https://todaykitty.kr/#jp-amour-heart-sanrio-2026",
}

MANEKI = {
    "id": "jp-manekineko-kitty-2026",
    "date": DATE,
    "date_label": "12.24 발매 · 산리오 직영점·온라인",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "산리오 まねき猫 디자인 시리즈 (헬로키티 누이구루미·마스코트 홀더 등)",
    "subtitle": "12.24 발매 · 헬로키티 누이구루미 3,696엔 · 마스코트 홀더 6종 각 2,497엔 · 배그 참 6종 각 990엔 · 스티커 440엔 · 캐릭터형 긴차쿠 3종 각 1,650엔",
    "image": f"./assets/items/jp-manekineko-kitty-2026.jpg?v={IMG_VER}",
    "imageCredit": "산리오 (SANRIO)",
    "store": "산리오 직영점 · 백화점 산리오 코너 · 산리오 온라인숍 (일본)",
    "price": "440~3,696엔",
    "icon": "🐱",
    "link": "https://www.sanrio.co.jp/news/goods/mx-maneki-neko-202612/",
    "link_label": "산리오 공식 안내 (12.16)",
    "affiliate_links": {},
    "tags": ["일본", "산리오", "마네키네코", "헬로키티", "누이구루미", "프리미엄"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-24(목) 발매 · 산리오 직영점·백화점 산리오 코너·산리오 온라인숍 (10:00~)",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
    "price_table": [
        {"name": "ハローキティ ぬいぐるみ (まねき猫デザイン)", "released": "12.24", "price": "3,696엔", "channel": "산리오"},
        {"name": "マスコットホルダー (전 6종)", "released": "12.24", "price": "각 2,497엔", "channel": "산리오"},
        {"name": "バッグチャーム (전 6종)", "released": "12.24", "price": "각 990엔", "channel": "산리오"},
        {"name": "ステッカー", "released": "12.24", "price": "440엔", "channel": "산리오"},
        {"name": "キャラクター形巾着 (전 3종)", "released": "12.24", "price": "각 1,650엔", "channel": "산리오"},
    ],
    "channels": [
        {"label": "산리오 공식 안내 (12.16)", "url": "https://www.sanrio.co.jp/news/goods/mx-maneki-neko-202612/"},
    ],
    "stock_guide": {
        "app": "산리오 (일본)",
        "steps": [
            "12.24(목) 산리오 직영점·백화점 산리오 코너·산리오 온라인숍에서 판매 (온라인 10:00~)",
            "헬로키티 누이구루미·마스코트 홀더·배그 참·스티커·캐릭터형 긴차쿠 중 선택",
            "일부 매장(아울렛·산리오 카페 등)은 취급하지 않음",
        ],
        "tip": "2026-12-16 산리오 공식 안내에서 확인한 상품입니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["발매", "2026.12.24(목) · 온라인 10:00~"],
        ["브랜드", "산리오 (SANRIO) まねき猫デザインシリーズ"],
        ["라인업", "누이구루미 3,696엔 · 마스코트 홀더 6종 2,497엔 · 배그 참 6종 990엔 · 스티커 440엔 · 캐릭터형 긴차쿠 3종 1,650엔"],
        ["특징", "행운의 마네키네코 디자인을 파스텔 컬러와 프릴로 꾸민新年 시리즈"],
        ["판매처", "산리오 직영점, 백화점 산리오 코너, 산리오 온라인숍"],
    ],
    "note": "2026-12-16 산리오 공식 안내에서 확인했습니다. 12.24(목) 발매되는 'まねき猫 디자인 시리즈'로, 헬로키티 누이구루미 3,696엔을 비롯해 마스코트 홀더·배그 참·스티커·캐릭터형 긴차쿠가 나옵니다. 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "bait",
    "season_themes": ["연말 선물", "신년"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "마네키네코키티",
    "direct_url": "https://todaykitty.kr/#jp-manekineko-kitty-2026",
}

VIS_BAG = {
    "id": "jp-vis-kitty-tweed-bag-2026",
    "date": DATE,
    "date_label": "12.24 발매 · VIS 매장·쥰 온라인",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "VIS × 헬로키티 퀼팅 체인백·리본 참 미들 2WAY 토트백 (트위드)",
    "subtitle": "12.24 발매 · 퀼팅 체인백 7,909엔 · 리본 참 미들 2WAY 토트백 8,459엔 · 리본 브로치 트위드 니트 카디건 7,909엔",
    "image": f"./assets/items/jp-vis-kitty-tweed-bag-2026.jpg?v={IMG_VER}",
    "imageCredit": "VIS (ジュン) / © SANRIO",
    "store": "VIS 각 점포 · 자도르 쥰 온라인 (일본)",
    "price": "7,909엔~",
    "icon": "👜",
    "link": "https://prtimes.com/main/html/rd/p/000001535.000006099.html",
    "link_label": "ジュン 공식 보도자료 (PR TIMES)",
    "affiliate_links": {},
    "tags": ["일본", "VIS", "타이니참", "가방", "트위드", "컬래버", "프리미엄"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-24(목) 발매 · VIS 각 점포 · 자도르 쥰 온라인",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
    "price_table": [
        {"name": "킬팅 체인백 (블랙 킬팅·블랙 트위드·에크루)", "released": "12.24", "price": "7,909엔", "channel": "VIS"},
        {"name": "리본 참 미들 2WAY 토트백 (블랙 킬팅·블랙 트위드)", "released": "12.24", "price": "8,459엔", "channel": "VIS"},
        {"name": "리본 브로치付き 트위드 니트 카디건", "released": "12.24", "price": "7,909엔", "channel": "VIS"},
    ],
    "channels": [
        {"label": "ジュン 공식 보도자료 (PR TIMES)", "url": "https://prtimes.com/main/html/rd/p/000001535.000006099.html"},
        {"label": "발매 보도 (패션프레스 12.16)", "url": "https://www.fashion-press.net/news/154752"},
    ],
    "stock_guide": {
        "app": "VIS (일본)",
        "steps": [
            "12.24(목)부터 VIS 각 점포와 자도르 쥰 온라인에서 판매",
            "퀼팅 체인백·리본 참 미들 토트백·트위드 니트 카디건 중 선택",
            "같은 콜라보의 페이스 포치 참·누이구루미 참은 12.16 기등록 상품",
        ],
        "tip": "2026-12-16 공식 보도자료에서 확인한 상품입니다. 가격은 세금 포함 엔화입니다.",
    },
    "specs": [
        ["발매", "2026.12.24(목)"],
        ["브랜드", "VIS (ビス · ジュン) × 헬로키티 × 타이니참"],
        ["라인업", "킬팅 체인백 7,909엔 · 리본 참 미들 2WAY 토트백 8,459엔 · 리본 브로치 트위드 니트 카디건 7,909엔 등 전 8형"],
        ["특징", "트위드·리본·골드 포인트의 홀리데이 콜라보"],
        ["판매처", "VIS 각 점포, 자도르 쥰 온라인"],
    ],
    "note": "2026-12-16 ジュン 공식 보도자료(PR TIMES)와 패션프레스 보도에서 확인했습니다. VIS × 헬로키티 콜라보 전 8형 중 가방·카디건 라인의 신규 반영분입니다(페이스 포치 참은 12.16 기등록). 가격은 세금 포함 엔화입니다.",
    "content_type": "global",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "비스키티가방",
    "direct_url": "https://todaykitty.kr/#jp-vis-kitty-tweed-bag-2026",
}

STARBUCKS = {
    "id": "sb-snowball-demitasse-kitty",
    "date": DATE,
    "date_label": "12.24 07:00 발매 · 스타벅스",
    "badge": "D-1",
    "category": "카페·푸드",
    "title": "스위트 헬로키티 스노우볼 데미 머그 89ml",
    "subtitle": "12.24 07:00 발매 · 화이트 크리스마스 스노우볼 데미 머그 89ml · 스타벅스 X 헬로키티",
    "image": f"./assets/items/sb-snowball-demitasse-kitty.jpg?v={IMG_VER}",
    "imageCredit": "스타벅스 코리아 (Starbucks Korea)",
    "store": "스타벅스 코리아 공식몰 · 매장",
    "price": "판매처 확인",
    "icon": "☕",
    "link": "https://www.starbucks.co.kr/menu/product_view.do?product_cd=9300000006931",
    "link_label": "스타벅스 코리아 상품 페이지",
    "affiliate_links": {},
    "tags": ["스타벅스", "스위트 헬로키티", "머그", "크리스마스", "컬래버"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-24(목) 07:00 발매 · 스타벅스 코리아 공식몰·매장 (수량 한정)",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
    "price_table": [
        {"name": "스위트 헬로키티 스노우볼 데미 머그 89ml", "released": "12.24", "price": "판매처 확인", "channel": "스타벅스 코리아"},
    ],
    "channels": [
        {"label": "스타벅스 코리아 상품 페이지", "url": "https://www.starbucks.co.kr/menu/product_view.do?product_cd=9300000006931"},
    ],
    "stock_guide": {
        "app": "스타벅스 코리아",
        "steps": [
            "12.24(목) 07:00부터 스타벅스 앱·공식몰·매장에서 판매 (수량 한정)",
            "상품 코드 9300000006931 '스위트 헬로키티 스노우볼 데미 머그 89ml' 검색",
            "재고·가격은 스타벅스 앱에서 확인",
        ],
        "tip": "스타벅스 코리아 공식 상품 페이지에서 확인한 상품입니다. 가격은 실시간 확인 원칙에 따라 적지 않았습니다.",
    },
    "specs": [
        ["발매", "2026-12-24(목) 07:00"],
        ["브랜드", "스타벅스 코리아 (Starbucks Korea) × 헬로키티"],
        ["품명", "스위트 헬로키티 스노우볼 데미 머그 89ml"],
        ["용량", "89ml"],
        ["판매처", "스타벅스 코리아 공식몰·매장"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-23 스타벅스 코리아 공식 상품 페이지에서 확인했습니다. 크리스마스 시즌 스타벅스 X 헬로키티 '스위트 헬로키티' 라인의 스노우볼 데미 머그로, 12.24(목) 07:00 발매 예정입니다. 가격·재고는 판매처에서 확인하세요.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티"],
    "dm_keyword": "스노우볼머그키티",
    "direct_url": "https://todaykitty.kr/#sb-snowball-demitasse-kitty",
}

JEWEL_NECKLACE = {
    "id": "kr-jewelry-nabi-silver-necklace-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.23 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 나비컬렉션 실버 목걸이 (화이트)",
    "subtitle": "10만 원대 프리미엄 925 실버 목걸이 · 헬로키티 나비 포인트 · 42cm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-nabi-silver-necklace-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "📿",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003502154",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "목걸이", "925실버", "프리미엄", "쥬얼리"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(화이트로듐도금) · 품번 HLSN330-W",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003502154"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 나비 목걸이' 또는 품번 HLSN330-W 검색",
            "화이트(925 실버 화이트로듐도금) · 핑크(HLSN330P) 중 선택",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "목걸이"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 Silver(화이트로듐도금), C.Z(화이트)"],
        ["치수", "키티 9.8×8mm · 총장 42cm(39cm에 O고리)"],
        ["품번", "HLSN330-W"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-23 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 나비컬렉션의 925 실버 목걸이(화이트)로, 헬로키티와 나비 포인트가 들어간 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티주얼리나비",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-nabi-silver-necklace-kitty",
}

JEWEL_BRACELET = {
    "id": "kr-jewelry-nabi-silver-bracelet-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.23 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 나비컬렉션 실버 팔찌 (핑크)",
    "subtitle": "10만 원대 프리미엄 925 실버(핑크 도금) 팔찌 · 헬로키티 나비 포인트 · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-nabi-silver-bracelet-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "📿",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003503024",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "팔찌", "925실버", "프리미엄", "쥬얼리"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(핑크 특수도금) · 품번 HLSBR330P",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003503024"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 나비 팔찌' 또는 품번 HLSBR330P 검색",
            "핑크(HLSBR330P) · 화이트(HLSBR330-1W) 중 선택",
            "상품 페이지에서 재고·가격·배송 일정 확인",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "팔찌"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925실버(핑크특수도금), C.Z(화이트)"],
        ["치수", "키티 9.8×8mm · 나비 6.4×4.8mm"],
        ["품번", "HLSBR330P"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-23 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 나비컬렉션의 925 실버 팔찌(핑크)로, 헬로키티와 나비 포인트가 들어간 10만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티나비팔찌",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-nabi-silver-bracelet-kitty",
}

JEWEL_TENNIS = {
    "id": "kr-jewelry-tennis-silver-bracelet-kitty",
    "date": DATE,
    "date_label": "상시 판매 · 12.23 확인",
    "badge": "프리미엄 쥬얼리",
    "category": "패션·언더웨어",
    "title": "산리오 헬로키티주얼리 실버 테니스 팔찌",
    "subtitle": "20만 원대 프리미엄 925 실버 테니스 팔찌 · 헬로키티 9×5.4mm 포인트 · 총장 23cm · 신세계쇼핑",
    "image": f"./assets/items/kr-jewelry-tennis-silver-bracelet-kitty.jpg?v={IMG_VER}",
    "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 신세계쇼핑",
    "store": "신세계쇼핑 · 신세계몰 (온라인)",
    "price": "판매처 확인",
    "icon": "💎",
    "link": "https://m.shinsegaetvshopping.com/display/detail/1003503026",
    "link_label": "신세계쇼핑 상품 페이지",
    "affiliate_links": {},
    "tags": ["산리오", "헬로키티주얼리", "팔찌", "테니스팔찌", "925실버", "프리미엄", "쥬얼리"],
    "sale_method": "온라인 판매",
    "sale_note": "신세계쇼핑 · 신세계몰 온라인 판매 · 925 실버(화이트) · 품번 HLSBR377",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "신세계쇼핑 상품 페이지", "url": "https://m.shinsegaetvshopping.com/display/detail/1003503026"},
        {"label": "신세계몰 헬로키티 브랜드관", "url": "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"},
    ],
    "stock_guide": {
        "app": "신세계쇼핑 · 신세계몰",
        "steps": [
            "신세계쇼핑·신세계몰에서 '헬로키티주얼리 테니스 팔찌' 또는 품번 HLSBR377 검색",
            "상품 페이지에서 재고·가격·배송 일정 확인",
            "같은 라인의 목걸이·나비 팔찌도 함께 비교 가능",
        ],
        "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["종류", "팔찌"],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", "925 Silver(화이트), C.Z"],
        ["치수", "메인 키티 9×5.4mm · 총장 23cm"],
        ["품번", "HLSBR377"],
        ["제조국", "중국"],
        ["판매처", "신세계쇼핑 · 신세계몰"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-23 신세계쇼핑 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리의 925 실버 테니스 팔찌로, 헬로키티 9×5.4mm 포인트가 들어간 20만 원대 프리미엄 쥬얼리입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "dm_keyword": "키티테니스팔찌",
    "direct_url": "https://todaykitty.kr/#kr-jewelry-tennis-silver-bracelet-kitty",
}

NEW_ITEMS = [
    SHIMAMURA,
    TABEKKO,
    AMOUR,
    MANEKI,
    VIS_BAG,
    STARBUCKS,
    JEWEL_NECKLACE,
    JEWEL_BRACELET,
    JEWEL_TENNIS,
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
    data["notice"] = "가격·재고·행사 기간은 2026-12-23 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
