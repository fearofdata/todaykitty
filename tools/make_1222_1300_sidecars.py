#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 13:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-22-1300.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-22"

PIECE_ITEMS = {
    "pack-1222-1300-washcup": [
        ("cshop-toothbrush-cup-set-kitty", "헬로키티 칫솔·치약 케이스 양치컵 세트 (여행용 휴대용·핑크) · 크리에이터샵"),
        ("cshop-tumbler-ceramic-700-kitty", "헬로키티 대용량 세라믹 코팅 텀블러 700ml (빨대형·화이트) · 크리에이터샵"),
        ("cshop-tumbler-steel-350-kitty", "헬로키티 이중 스텐 텀블러 350ml · 크리에이터샵"),
    ],
    "pack-1222-1300-pouchbag": [
        ("cshop-pouch-check-double-kitty", "헬로키티 체크 이중 파우치 (레드) · 크리에이터샵"),
        ("cshop-pouch-mini-keyring-kitty", "헬로키티 미니 파우치 키링 (가방고리·에어팟·동전지갑) · 크리에이터샵"),
        ("cshop-keyring-doll-check-ribbon-kitty", "헬로키티 체크 리본 곰인형 타이니참 키링 · 크리에이터샵"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
}

META_EXTRA = {
    "pack-1222-1300-washcup": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 칫솔·치약 케이스 양치컵 세트 (여행용 휴대용·핑크) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 칫솔·치약 케이스와 양치컵이 함께 들어가는 여행용 휴대 양치 세트(핑크, 'Sweet Sweet' 문구) · 실물 사진(800×800) · 2026-12-22 10:20 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "헬로키티 대용량 세라믹 코팅 텀블러 700ml (빨대형·화이트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 세라믹 내부 코팅에 빨대형 뚜껑이 달린 700ml 대용량 텀블러(화이트, 핑크 리본 손잡이) · 실물 사진(1200×1200) · 2026-12-22 10:20 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "헬로키티 이중 스텐 텀블러 350ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 뚜껑이 달린 이중 스텐 보온보냉 텀블러 350ml(핑크) · 실물 사진(800×800) · 12-20 07:30 회차(키티물통) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 양치컵 세트 사진의 'Sweet Sweet' 문구와 텀블러 손잡이의 리본은 상품 디자인 표기 · 이중 스텐 텀블러 상단 흰 인형은 헬로키티 얼굴 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 13:00 확인",
        "revision_note": "2026-12-22 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). '키티양치' 새 축 — 칫솔·치약 케이스 양치컵 세트·대용량 세라믹 코팅 텀블러 700ml(12.22 크리에이터샵 신규 2종)·이중 스텐 텀블러 350ml. 직전 07:30 회차(키티수저·키티골프)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "카탈로그 인덱스(⑨) — 화이트 지면 · 상단 스펙 인덱스 라인(ITEM/STORE/KEYWORD) · 큰 제품 컷 · 하단 요약. 5컷(표지 + 상품 3 + '저장용 목차' + 댓글 [키티양치] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1222-1300-pouchbag": {
        "design_theme": "dual_spread",
        "design_theme_label": "⑦ 2단 매거진 스프레드 (dual_spread)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 체크 이중 파우치 (레드) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 체크 패턴 2단 이중 파우치(레드, 손목 스트랩) · 실물 사진(640×640) · 2026-12-22 10:20 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "헬로키티 미니 파우치 키링 (가방고리·에어팟·동전지갑) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 손잡이와 하트 키링이 달린 핑크 헬로키티 미니 파우치 · 실물 사진(600×600) · 2026-12-22 10:20 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "헬로키티 체크 리본 곰인형 타이니참 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 체크무늬 리본을 단 헬로키티와 곰인형 타이니참 인형 키링 · 실물 사진(1200×1200) · 2026-12-22 10:20 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(인형 키링의 곰은 헬로키티의 친구 타이니참) · 체크 이중 파우치 사진의 'HELLO KITTY' 문구는 상품 인쇄 표기 · 인형 키링 태그의 'HELLO KITTY'·'推し色マスコット'는 상품 태그 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 13:00 확인",
        "revision_note": "2026-12-22 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑦ 2단 매거진 스프레드). '키티가방고리' 새 축 — 체크 이중 파우치·미니 파우치 키링·체크 리본 타이니참 인형 키링(12.22 크리에이터샵 신규 3종). 직전 07:30 회차(키티수저·키티골프)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "2단 매거진 스프레드(⑦) — 상단 실사 55% + 하단 화이트 텍스트 블록(큰 넘버 + 명사형 설명) · 세리프 타이틀. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티가방고리] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
