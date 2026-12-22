#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 22:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-22-2200.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-22"

PIECE_ITEMS = {
    "pack-1222-2200-plush": [
        ("cshop-doll-princess-keyring", "헬로키티 프린세스 인형 키링 · 크리에이터샵"),
        ("cshop-keyring-bee-costume-kitty", "헬로키티 벌꿀 코스튬 키링 · 크리에이터샵"),
        ("cshop-keyring-doll-leopard-rihap", "리햅 호피코트 태닝 키티 인형 키링 · 크리에이터샵"),
    ],
    "pack-1222-2200-stationery": [
        ("cshop-stationery-set-2-kitty", "헬로키티 문구세트 2종 · 크리에이터샵"),
        ("cshop-stationery-letter-set-kitty", "산리오 헬로키티 편지지 세트 G · 크리에이터샵"),
        ("cshop-stationery-supply-set-kitty", "헬로키티 문구 학용품 선물 세트 · 크리에이터샵"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
}

META_EXTRA = {
    "pack-1222-2200-plush": {
        "design_theme": "soft_ivory",
        "design_theme_label": "⑧ 소프트 아이보리 에디트 (soft_ivory)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 프린세스 인형 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트·블랙 드레스를 입은 헬로키티 프린세스 봉제 인형 키링(커스텀 백꾸·DIY 드레스 키홀더) · 실물 사진(800×800) · 12-19 22:00 회차(키티인형) 이후 재사용",
            "헬로키티 벌꿀 코스튬 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 꿀벌 옷을 입은 8cm 미니 헬로키티 봉제 키링(국내 라이선스) · 실물 사진(800×800) · 12-19 19:30 회차(키티산타) 이후 재사용",
            "리햅 호피코트 태닝 키티 인형 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 호피 코트를 입은 태닝 헬로키티 봉제 인형 키링 · 실물 사진(3000×4000) · 12-21 22:00 회차(키티방학) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 봉제 인형 사진 · 상품 사진 안 브랜드 표기 외 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 22:00 확인",
        "revision_note": "2026-12-22 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑧ 소프트 아이보리 에디트). '키티봉제인형' 새 축 — 헬로키티 프린세스 인형 키링·헬로키티 벌꿀 코스튬 키링·리햅 호피코트 태닝 키티 인형 키링. 직전 19:30 회차(키티스티커·키티토이)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "소프트 아이보리 에디트(⑧) — 연한 아이보리·블러쉬 단색(#FDF7F8) · 버건디/차콜 타이포 · 직각 사진 컷. 5컷(표지 + 상품 3 + 'KEEP THIS EDIT' 목차 + 댓글 [키티봉제인형] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1222-2200-stationery": {
        "design_theme": "editorial_white",
        "design_theme_label": "① 매거진 에디토리얼 (editorial_white)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 문구세트 2종 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 학용품이 든 문구세트 2종 구성(입학·졸업·신학기 선물 세트) · 실물 사진(800×800) · 12-20 19:30 회차(키티신년) 이후 재사용",
            "산리오 헬로키티 편지지 세트 G — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 손편지·카드에 쓰는 헬로키티 편지지 세트 · 실물 사진(1000×1000) · 12-20 04:00 회차(키티선물) 이후 재사용",
            "헬로키티 문구 학용품 선물 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 필통·볼펜·칫솔이 든 헬로키티 학용품 선물 세트 · 실물 사진(1000×1000) · 12-20 04:00 회차(키티공부방) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 실물 사진 · 상품 인쇄의 'HELLO KITTY' 문구는 상품 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 22:00 확인",
        "revision_note": "2026-12-22 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ① 매거진 에디토리얼). '키티학용품' 새 축 — 헬로키티 문구세트 2종·산리오 헬로키티 편지지 세트 G·헬로키티 문구 학용품 선물 세트. 직전 19:30 회차(키티스티커·키티토이)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "매거진 에디토리얼(①) — 화이트 바탕(#FFFFFF) · 얇은 헤어라인 · 세리프 제목 + 큰 무테두리 실사. 5컷(표지 + 상품 3 + 'SAVE FOR LATER' 목차 + 댓글 [키티학용품] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
