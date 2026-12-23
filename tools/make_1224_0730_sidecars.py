#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 07:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-24-0730.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-24"

PIECE_ITEMS = {
    "pack-1224-0730-phone": [
        ("cshop-wallet-card-heartpop-kitty", "산리오 하트팝 키티 카드지갑 · 크리에이터샵"),
        ("cshop-case-iphone16-pro-kitty", "아이폰16 프로 케이스 (헬로키티) · 크리에이터샵"),
        ("cshop-case-airpods-kitty-keyring", "키티 에어팟 케이스 (프로3·전기종 키링 세트) · 크리에이터샵"),
    ],
    "pack-1224-0730-morning": [
        ("cshop-tumbler-engraved-350-kitty", "헬로키티 각인 텀블러 350ml · 크리에이터샵"),
        ("cshop-toothbrush-cup-set-kitty", "헬로키티 칫솔·치약 케이스 양치컵 세트 · 크리에이터샵"),
        ("cshop-hair-oil-loreal-kitty", "로레알파리 엑스트라오디네리 오일 누드 100ml · 크리에이터샵"),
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

# 크리에이터샵 경유(redirect) 링크 — 쇼핑커넥트 /affiliates/ 제휴가 아닌 링크는 정직하게 따로 표기
AFFILIATE_OVERRIDE = {
    ("pack-1224-0730-morning", "cshop-hair-oil-loreal-kitty"): "네이버 크리에이터샵 경유(redirect) 링크",
}

META_EXTRA = {
    "pack-1224-0730-phone": {
        "design_theme": "archive_film",
        "design_theme_label": "④ 아카이브 필름 (archive_film)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 하트팝 키티 카드지갑 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 큰 하트 안에서 헬로키티가 윙크하는 맥세이프 카드지갑 · 실물 사진(800×800) · 12.12 등록 · 12.18 22:00 회차 이후 재사용",
            "아이폰16 프로 케이스 (헬로키티) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 리본을 단 헬로키티가 들어간 투명 케이스 · 맥세이프 링 · 실물 사진(750×750) · 12.12 등록 · 12.21 04:00 회차 이후 재사용",
            "키티 에어팟 케이스 (프로3·전기종 키링 세트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴이 들어간 에어팟 케이스 · 레드·핑크 체크 2종 · 키링 세트 · 실물 사진(1000×1000) · 12.17 13:00 등록 · 12.21 04:00 회차 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 카드지갑의 '© '26 SANRIO'는 상품 자체 표기 · 사진 속 책·인형은 배경 소품 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 미니 파우치 키링(600×600 저해상도) · 씨플 헬로키티 욕실화·사무실 방석(쿠팡 저해상도) · 산리오 골드 인형 키링('Sanrio' 로고 오버레이) · 산리오 맥세이프 그립톡·키링 워터볼(다캐릭터)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 07:30 확인",
        "revision_note": "2026-12-24 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ④ 아카이브 필름). 크리에이터샵 헬로키티 폰소품 3종으로 '키티폰소품' 새 축. 직전 04:00 회차 마지막 편 테마 ③ 스플릿 3분할 콜라주(split_collage) 연속 사용을 피했다. 12-24 01:00·04:00 사용 상품·키워드(키티패션·키티사각파우치·키티문구선물·키티데스크소품·키티대용량파우치·키티이중파우치·키티블라인드·키티그립톡)와 겹치지 않는다.",
        "production_note": "아카이브 필름(④) — 크림 종이(#F4F1EA) 바탕 · 화이트 인화 사진 프레임 · 감성 세리프 제목 + 모노 캡션. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 필름 스트립 + 댓글 [키티폰소품] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1224-0730-morning": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 각인 텀블러 350ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티가 각인된 원터치 스텐 빨대 텀블러 350ml(핑크) · 실물 사진(1000×1000) · 12.21 10:40 등록 · 12.21 22:00 회차 이후 재사용",
            "헬로키티 칫솔·치약 케이스 양치컵 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 칫솔·치약을 한 통에 넣는 핑크 양치컵 세트 · 실물 사진(800×800) · 12.22 10:20 등록 · 12.22 13:00 회차 이후 재사용",
            "로레알파리 엑스트라오디네리 오일 누드 100ml — 네이버 크리에이터샵 경유(redirect) 링크(쇼핑커넥트 /affiliates/ 제휴 아님) · 화이트머스크향 헤어 오일 100ml 헬로키티 한정기획 · 헬로키티 브러시 증정 · 실물 사진(1000×1000) · 12.21 10:40 등록 · 12.22 04:00 회차 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(텀블러의 작은 곰돌이는 테디베어 일러스트) · 'L'ORÉAL PARIS'·'© 2026 SANRIO CO., LTD.'는 상품·브랜드 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 서머 데이즈 바스타올(사진 좌상단 '바스 타올' 배지·여백 과다) · 헬로키티 바스타월 60x120cm(600×600 저해상도) · 산리오 접이식 거울빗(다캐릭터) · 헬로키티 메쉬 미니 파우치·골드참 파우치('Sanrio' 로고 오버레이) · 꼬망 만년 스탬프('Green' 표기) · 미니 원형 씰 스티커('Green' 표기·488×442 저해상도)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴·경유 링크와 실물 사진 · 2026-12-24 07:30 확인",
        "revision_note": "2026-12-24 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). 크리에이터샵 헬로키티 아침 소품 3종으로 '키티아침루틴' 새 축. 직전 04:00 회차 마지막 편 테마 ③ 스플릿 3분할 콜라주(split_collage) 연속 사용을 피했다. 12-24 01:00·04:00 사용 상품·키워드(키티패션·키티사각파우치·키티문구선물·키티데스크소품·키티대용량파우치·키티이중파우치·키티블라인드·키티그립톡)와 겹치지 않는다.",
        "production_note": "카탈로그 인덱스(⑨) — 상단 스펙 인덱스 라인(ITEM/STORE/KEYWORD) · 큰 제품 컷 · 하단 요약. 5컷(표지 + 상품 3 + '저장용 목차' 인덱스 + 댓글 [키티아침루틴] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
                "affiliate": AFFILIATE_OVERRIDE.get((pid, iid), CHANNEL[channel]),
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
