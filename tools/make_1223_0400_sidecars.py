#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 04:00 회차(확정 10종 테마 로테이션 · 3토픽 × 토픽별 2편 = 신작 릴스 6편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-23-0400.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-23"

PIECE_ITEMS = {
    "pack-1223-0400-bedding": [
        ("ohou-kitty-blue-duvet-cover", "하트앤솔 헬로키티 블루 면100 이불커버 세트 · 오늘의집"),
        ("ohou-kitty-blanket-ribbon", "산리오캐릭터즈 헬로키티 차렵이불 뉴리본 · 오늘의집"),
        ("cshop-blanket-flannel-nap-kitty", "헬로키티 플란넬 낮잠 담요 150×110cm (MTK402) · 크리에이터샵"),
    ],
    "pack-1223-0400-cushion": [
        ("cshop-pillow-body-redclassic-kitty", "헬로키티 통통바디필로우 (레드) · 크리에이터샵"),
        ("cshop-cushion-face-red-classic", "헬로키티 얼굴쿠션 (레드클래식) · 크리에이터샵"),
        ("ohou-kitty-tissue-cover-red", "나라홈데코 산리오캐릭터즈 헬로키티 티슈커버 · 오늘의집"),
    ],
    "pack-1223-0400-brunch": [
        ("ohou-kitty-vintage-brunch-set", "보퀴진 헬로키티 빈티지 브런치 1인세트 · 오늘의집"),
        ("cshop-mug-square-dot-kitty", "헬로키티 사각 머그잔 (핑크·퍼플 도트) · 크리에이터샵"),
        ("cshop-cup-straw-kitty-250", "헬로키티 컵앤스트로 250ml · 크리에이터샵"),
    ],
    "pack-1223-0400-lunch": [
        ("cshop-lunchbox-kitty", "헬로키티 도시락통 · 크리에이터샵"),
        ("cshop-bottle-one-touch-480", "헬로키티 원터치 어깨끈 물통 480ml · 크리에이터샵"),
        ("cshop-chopsticks-big-ribbon", "헬로키티 빅리본 젓가락세트 · 크리에이터샵"),
    ],
    "pack-1223-0400-keyring": [
        ("cshop-keyring-wood-tanning-kitty", "우드 태닝키티 인형 키링 · 크리에이터샵"),
        ("cshop-keyring-bakery-sanrio", "산리오 베이커리 키링 인형 (빵 열쇠고리) · 크리에이터샵"),
        ("cshop-keyring-doll-houndstooth", "키티 인형 키링 (하운드투스 패턴) · 크리에이터샵"),
    ],
    "pack-1223-0400-luxury": [
        ("cshop-9090gal-kitty-keychain", "9090girl × HELLO KITTY Gal Kitty 키링 · 크리에이터샵"),
        ("cshop-9090-kitty-tote-bag", "9090 헬로키티 토트 백 · 크리에이터샵"),
        ("cshop-pouch-baggu-lunchbag-kitty", "BAGGU 바쿠 런치백 산리오 헬로키티 · 크리에이터샵"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
    "kyobo": "교보문고 제휴 링크",
    "gmarket": "G마켓 제휴 링크",
    "klook": "클룩 제휴 링크",
}

META_EXTRA = {
    "pack-1223-0400-bedding": {
        "design_theme": "dual_spread",
        "design_theme_label": "⑦ 2단 매거진 스프레드 (dual_spread)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "하트앤솔 헬로키티 블루 면100 이불커버 세트 — 오늘의집 제휴 직링크 · 블루 스트라이프 면100 이불커버 세트(베개커버 포함) · 실물 사진(1200×1200) · 10만 원대 프리미엄 · 12/21 01:00 회차(키티프리미엄) 이후 재사용",
            "산리오캐릭터즈 헬로키티 차렵이불 뉴리본 — 오늘의집 제휴 직링크 · 150×200cm 핑크 헬로키티 차렵이불 · 실물 사진(800×800) · 12/18 04:00 회차 이후 재사용",
            "헬로키티 플란넬 낮잠 담요 150×110cm (MTK402) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 150×110cm 플란넬 헬로키티 담요 · 실물 사진(800×800) · 2026-12-21 10:30 크리에이터샵 신규 등록 · 12/21 19:30 회차(키티겨울방) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(이불커버·차렵이불의 헬로키티 패턴과 담요의 헬로키티 일러스트 포함) · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "오늘의집·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 04:00 확인",
        "revision_note": "2026-12-23 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑦ 2단 매거진 스프레드). 토픽 ① 키티 겨울 침실 첫째 편 — '키티겨울침구' 새 축(블루 이불커버 세트·차렵이불 뉴리본·플란넬 낮잠 담요). 10만 원대 프리미엄 이불커버 세트를 포함했다. 직전 01:00 회차(키티연말선물·키티겨울파우치)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "2단 매거진 스프레드(⑦) — 상단 실사 55% + 하단 화이트 텍스트 블록 45%(큰 넘버 01 + 명사형 설명). 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티겨울침구] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-0400-cushion": {
        "design_theme": "soft_ivory",
        "design_theme_label": "⑧ 소프트 아이보리 에디트 (soft_ivory)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 통통바디필로우 (레드) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 레드클래식 헬로키티 통통바디필로우 · 실물 사진(800×800) · 12/21 07:30 회차(키티쿠션) 이후 재사용",
            "헬로키티 얼굴쿠션 (레드클래식) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 레드클래식 쿠션 · 실물 사진(800×800) · 12/21 07:30 회차(키티쿠션) 이후 재사용",
            "나라홈데코 산리오캐릭터즈 헬로키티 티슈커버 — 오늘의집 제휴 직링크 · 헬로키티 얼굴이 달린 레드 티슈커버 · 실물 사진(800×800) · 12/20 01:00 회차 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 티슈커버 사진 배경의 붉은 조명은 연출 소품(다른 산리오 캐릭터 아님) · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "크리에이터샵·오늘의집 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 04:00 확인",
        "revision_note": "2026-12-23 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑧ 소프트 아이보리 에디트). 토픽 ① 키티 겨울 침실 둘째 편 — '키티침실쿠션' 새 축(통통바디필로우·얼굴쿠션·티슈커버). 같은 토픽 앞 편(키티겨울침구)과 상품 겹침 없음. 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "소프트 아이보리 에디트(⑧) — 연한 아이보리/블러쉬 단색(#FDF7F8) · 버건디·차콜 타이포 · 직각 사진 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티침실쿠션] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-0400-brunch": {
        "design_theme": "editorial_white",
        "design_theme_label": "① 매거진 에디토리얼 (editorial_white)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "보퀴진 헬로키티 빈티지 브런치 1인세트 — 오늘의집 제휴 직링크 · 헬로키티 체크 플레이트와 머그가 함께 든 1인 브런치 세트 · 실물 사진(1000×1000) · 12/20 13:00 회차(키티브런치) 이후 재사용",
            "헬로키티 사각 머그잔 (핑크·퍼플 도트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크·퍼플 도트 사각 머그잔 · 실물 사진(1000×1000) · 2026-12-21 10:40 크리에이터샵 소급 등록 · 12/21 19:30 회차(키티겨울방) 이후 재사용",
            "헬로키티 컵앤스트로 250ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 빨대컵 250ml · 실물 사진(800×800) · 12/20 07:30 회차 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 컵앤스트로 사진의 아이는 실제 사용 연출 컷 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "오늘의집·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 04:00 확인",
        "revision_note": "2026-12-23 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ① 매거진 에디토리얼). 토픽 ② 키티 아침 식탁 첫째 편 — '키티아침식탁' 새 축(빈티지 브런치 세트·사각 머그잔·컵앤스트로). 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "매거진 에디토리얼(①) — 화이트(#FFFFFF) 바탕 · 얇은 헤어라인 · 세리프 대형 제목 · 큰 무테두리 실사. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티아침식탁] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-0400-lunch": {
        "design_theme": "fullbleed_lookbook",
        "design_theme_label": "② 풀블리드 룩북 (fullbleed_lookbook)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 도시락통 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 360ml 1단 헬로키티 도시락통 · 실물 사진(800×607) · 12/21 04:00 회차(키티도시락) 이후 재사용 · 사진 속 작은 동물 픽은 음식 장식 소품(다른 산리오 캐릭터 아님)",
            "헬로키티 원터치 어깨끈 물통 480ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 어깨끈이 달린 원터치 헬로키티 물통 480ml · 실물 사진(600×600) · 첫 릴스 사용",
            "헬로키티 빅리본 젓가락세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 빅리본 케이스에 든 젓가락세트 · 실물 사진(600×600) · 12/22 07:30 회차(키티수저) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 04:00 확인",
        "revision_note": "2026-12-23 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ② 풀블리드 룩북). 토픽 ② 키티 아침 식탁 둘째 편 — '키티도시락통' 새 축(도시락통·원터치 물통·빅리본 젓가락세트). 물통은 첫 릴스 사용. 같은 토픽 앞 편(키티아침식탁)과 상품 겹침 없음. 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "풀블리드 룩북(②) — 100% 화면 꽉 채운 실사 + 얇은 상하 스크림 + 화이트 산세리프 타이포. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티도시락통] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-0400-keyring": {
        "design_theme": "archive_film",
        "design_theme_label": "④ 아카이브 필름 (archive_film)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "우드 태닝키티 인형 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 우드 비즈 스트랩이 달린 태닝키티 인형 키링 · 실물 사진(800×800) · 12/19 22:00 회차 이후 재사용",
            "산리오 베이커리 키링 인형 (빵 열쇠고리) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 빵 모자를 쓴 헬로키티 베이커리 키링 인형 · 실물 사진(1000×1000) · 2026-12-21 10:40 크리에이터샵 소급 등록 · 12/22 01:00 회차(키티포근) 이후 재사용",
            "키티 인형 키링 (하운드투스 패턴) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 하운드투스·체크·플리츠 패턴 헬로키티 인형 키링 · 실물 사진(1000×1000) · 12/19 01:00 회차 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(하운드투스 패턴 사진의 6종 인형 모두 헬로키티) · 사진의 'Sanrio'·'HELLO KITTY BAKERY' 문구는 상품·브랜드 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 04:00 확인",
        "revision_note": "2026-12-23 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ④ 아카이브 필름). 토픽 ③ 키티 키링 & 프리미엄 소지품 첫째 편 — '키티인형참' 새 축(우드 태닝키티·베이커리 키링·하운드투스 패턴). 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "아카이브 필름(④) — 크림 종이(#F4F1EA) 바탕 · 화이트 인화 사진 프레임 · 감성 세리프 제목 + 모노 캡션. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티인형참] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-0400-luxury": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "9090girl × HELLO KITTY Gal Kitty 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 9090girl 콜라보 Gal Kitty 인형 키링 · 실물 사진(640×640) · 12/21 01:00 회차(키티프리미엄) 이후 재사용 · 사진의 '© 2025 SANRIO CO., LTD. APPROVAL NO. L664568'은 공식 라이선스 표기",
            "9090 헬로키티 토트 백 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 9090girl 콜라보 블랙 헬로키티 토트 백 · 실물 사진(640×640) · 12/21 01:00 회차(키티프리미엄) 이후 재사용",
            "BAGGU 바쿠 런치백 산리오 헬로키티 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 패턴 보냉 런치백 · 실물 사진(700×700) · 12/19 19:30 회차(키티가방) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 사진의 '9090girl' 스크립트는 콜라보 브랜드 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 04:00 확인",
        "revision_note": "2026-12-23 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). 토픽 ③ 키티 키링 & 프리미엄 소지품 둘째 편 — '키티럭셔리' 새 축(9090girl Gal Kitty 키링·9090 토트 백·BAGGU 런치백). 같은 토픽 앞 편(키티인형참)과 상품 겹침 없음. 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "카탈로그 인덱스(⑨) — 상단 스펙 인덱스 라인(ITEM / STORE / KEYWORD) + 큰 제품 컷 + 하단 요약. 5컷(표지 + 상품 3 + '저장용 목차' + 댓글 [키티럭셔리] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
}


def main() -> int:
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    items = {i["id"]: i for i in json.loads(DATA.read_text(encoding="utf-8"))["items"]}
    OUT.mkdir(parents=True, exist_ok=True)

    for piece in pack["pieces"]:
        pid = piece["id"]
        (OUT / (pid + ".caption.txt")).write_text(
            piece["caption"] + "\n\n" + piece["caption_hashtags"] + "\n", encoding="utf-8")

        prods = []
        for iid, note in PIECE_ITEMS[pid]:
            rec = items[iid]
            aff = rec.get("affiliate_links") or {}
            channel = next(iter(aff), None)
            if not channel:
                raise SystemExit("[x] 제휴 링크 없는 상품: %s" % iid)
            prods.append({
                "name": rec["title"],
                "note": note,
                "store": rec["store"],
                "link": aff[channel],
                "affiliate": CHANNEL[channel],
            })

        extra = META_EXTRA[pid]
        cuts = 1 + len(prods) + 1
        durations = piece.get("reel_durations") or []
        video_desc = ("%s.mp4 · 1080x1920 · 30fps · 총 %.1f초(%.1f초 × %d컷) · H.264 + 무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                      % (pid, sum(durations) if durations else 0.0,
                         (sum(durations) / len(durations)) if durations else 0.0, len(durations) or cuts, pid))
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": cuts,
            "video": video_desc,
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_theme"],
            "reel_theme": piece["reel_theme"],
            "price_note": "2026-12-18 원칙에 따라 가격 미기재 — 판매처에서 확인",
            "products": prods,
            "verified_facts": extra["verified_facts"],
            "source": extra["source"],
            "revision_note": extra["revision_note"],
            "production_note": extra["production_note"],
            "design_theme": extra["design_theme"],
            "design_theme_label": extra["design_theme_label"],
        }
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
