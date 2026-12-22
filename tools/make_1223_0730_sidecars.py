#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 07:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-23-0730.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-23"

PIECE_ITEMS = {
    "pack-1223-0730-lamp": [
        ("ohou-kitty-keycap-lamp", "산리오 헬로키티 키캡 무드등 조명 · 오늘의집"),
        ("cp-kitty-peekaboo-lamp", "헬로키티 빼꼼 탁상 무드등 · 쿠팡"),
        ("cp-kitty-moodlight-tv", "키티 TV 오브제 무드등 · 쿠팡"),
    ],
    "pack-1223-0730-minibag": [
        ("cshop-pouch-face-patch-kitty", "헬로키티 얼굴패치 파우치 · 크리에이터샵"),
        ("cshop-pouch-pvc-large-kitty", "헬로키티 PVC 대용량 파우치 · 크리에이터샵"),
        ("cshop-bag-mini-strap-ready", "헬로키티 미니 스트랩 레디백 · 크리에이터샵"),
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
    "pack-1223-0730-lamp": {
        "design_theme": "mono_black",
        "design_theme_label": "⑥ 모노 블랙 럭셔리 (mono_black)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 키캡 무드등 조명 — 오늘의집 제휴 직링크 · 키캡 모양 헬로키티 무드등(단품) · 로이체 정품 · 실물 사진(1000×1000) · 12/21 04:00 회차(키티조명) 이후 재사용",
            "헬로키티 빼꼼 탁상 무드등 — 쿠팡파트너스 제휴 직링크 · 상자에서 빼꼼 내미는 실리콘 터치 탁상 무드등(리모컨) · 실물 사진(492×492) · 12/21 04:00 회차(키티조명) 이후 재사용",
            "키티 TV 오브제 무드등 — 쿠팡파트너스 제휴 직링크 · 레트로 TV 모양 홀리박스 오브제 무드등(핑크) · 실물 사진(492×492) · 12/21 04:00 회차(키티조명) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "오늘의집·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 07:30 확인",
        "revision_note": "2026-12-23 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑥ 모노 블랙 럭셔리). '키티무드등' 새 축(키캡 무드등·빼꼼 탁상 무드등·TV 오브제 무드등). 직전 04:00 회차(테마 ⑨ 카탈로그 인덱스 · 키티럭셔리 등 6편)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "모노 블랙 럭셔리(⑥) — 매트 블랙(#111111) 바탕 · 얇은 실버/화이트 라인 · 갤러리 컷 실사. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티무드등] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-0730-minibag": {
        "design_theme": "split_collage",
        "design_theme_label": "③ 스플릿 3분할 콜라주 (split_collage)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 얼굴패치 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 패치가 달린 데일리 파우치(화이트·블랙·레드) · 실물 사진(1000×1000) · 12/19 13:00 회차(키티화장품) 이후 재사용",
            "헬로키티 PVC 대용량 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 프린트 가득한 투명 PVC 대용량 파우치 · 실물 사진(800×800) · 12/20 13:00 회차(키티레드) 이후 재사용",
            "헬로키티 미니 스트랩 레디백 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 스트랩이 달린 미니 헬로키티 레디백(기내용) · 실물 사진(800×800) · 12/20 04:00 회차(키티외출) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 얼굴패치 파우치 사진의 'Sanrio' 문구는 공식 브랜드 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 07:30 확인",
        "revision_note": "2026-12-23 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ③ 스플릿 3분할 콜라주). '키티미니백' 새 축(얼굴패치 파우치·PVC 대용량 파우치·미니 스트랩 레디백). 직전 04:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "스플릿 3분할 콜라주(③) — 직각 3컷 그리드 + 미니멀 직각 인덱스 태그 · 화이트 바탕. 5컷(표지 + 상품 3 + '저장하고 천천히 골라' 목차 + 댓글 [키티미니백] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
