#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 01:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-23-0100.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-23"

PIECE_ITEMS = {
    "pack-1223-0100-gift": [
        ("cshop-xmas-tree-starbucks-kitty", "스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트 · 크리에이터샵"),
        ("seven-keyring-set", "헬로키티 산타·눈사람 봉제인형 키링 · 세븐일레븐(쿠팡 제휴 대체 링크)"),
        ("cshop-pouch-bokjori-mini-red", "헬로키티 복조리 복주머니 미니파우치 3종세트 · 크리에이터샵"),
    ],
    "pack-1223-0100-pouch": [
        ("cshop-pouch-silver-ribbon-quilting", "헬로키티 실버 리본 퀼팅 파우치 · 크리에이터샵"),
        ("cshop-pouch-foam-handle-kitty", "헬로키티 폼 핸들 파우치 · 크리에이터샵"),
        ("cshop-pouch-multi-daithouse-kitty", "다잇하우스 헬로키티 멀티 파우치 · 크리에이터샵"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
}

META_EXTRA = {
    "pack-1223-0100-gift": {
        "design_theme": "bold_red_poster",
        "design_theme_label": "⑤ 볼드 레드 포스터 (bold_red_poster)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 스타벅스와 헬로키티가 함께 만든 크리스마스 미니 트리&오너먼트 세트 · 실물 사진(962×1282) · 12-21 19:30 회차(키티홀리데이) 이후 재사용",
            "헬로키티 산타·눈사람 봉제인형 키링 — 쿠팡파트너스 제휴 대체 링크(세븐일레븐 전국 매장 한정, 12.09 출시) · 산타 봉제인형 키링 + 스낵 / 눈사람 봉제인형 키링 + 스낵 2종 구성 · 실물 사진(1200×900) · 12-19 19:30 회차(키티산타) 이후 재사용",
            "헬로키티 복조리 복주머니 미니파우치 3종세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 복조리 복주머니 스트링 미니파우치 3종세트 · 실물 사진(800×800) · 12-19 13:00 회차(키티복주머니) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 사진 · 상품 인쇄의 'HELLO KITTY'·'STARBUCKS' 문구는 상품 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보와 데이터베이스의 세븐일레븐 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 01:00 확인",
        "revision_note": "2026-12-23 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑤ 볼드 레드 포스터). '키티연말선물' 새 축 — 스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트·헬로키티 산타·눈사람 봉제인형 키링·헬로키티 복조리 복주머니 미니파우치 3종세트. 직전 22:00 회차(키티봉제인형·키티학용품)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "볼드 레드 포스터(⑤) — 시그니처 레드(#D90429) 바탕 · 초대형 화이트 타이포 + 화이트 보더 실사. 5컷(표지 + 상품 3 + 댓글 [키티연말선물] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-0100-pouch": {
        "design_theme": "journal_press",
        "design_theme_label": "⑩ 저널 헤드라인 (journal_press)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 실버 리본 퀼팅 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 실버 퀼팅 원단에 리본 장식이 달린 헬로키티 파우치 · 실물 사진(1000×1000) · 12-19 13:00 회차(키티화장품) 이후 재사용",
            "헬로키티 폼 핸들 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · HELLO KITTY 폼 손잡이가 달린 대용량 화장품 파우치 · 실물 사진(1355×1355) · 12-20 22:00 회차(키티살림) 이후 재사용",
            "다잇하우스 헬로키티 멀티 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 패턴 멀티 대용량 파우치(레드·블랙) · 실물 사진(1254×1254) · 12-19 01:00 회차(키티정리함) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 실물 사진 · 상품 인쇄의 'HELLO KITTY' 문구와 사진 모서리의 'Sanrio' 브랜드 표기는 상품 표기 · 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 01:00 확인",
        "revision_note": "2026-12-23 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑩ 저널 헤드라인). '키티겨울파우치' 새 축 — 헬로키티 실버 리본 퀼팅 파우치·헬로키티 폼 핸들 파우치·다잇하우스 헬로키티 멀티 파우치. 직전 22:00 회차(키티봉제인형·키티학용품)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "저널 헤드라인(⑩) — 오프화이트(#FAF9F6) · 굵은 상하 더블 라인 + 신문 헤드라인형 명사 제목 + 실사 컷. 5컷(표지 + 상품 3 + 저장·댓글 [키티겨울파우치] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
