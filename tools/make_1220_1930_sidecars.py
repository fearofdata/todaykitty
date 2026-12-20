#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 19:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-20-1930.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-20"

PIECE_ITEMS = {
    "pack-1220-1930-newyear": [
        ("cshop-stationery-set-2-kitty", "헬로키티 문구세트 2종 · 네이버(크리에이터샵)"),
        ("cshop-sticker-bongbong-drop", "키티 핑크 봉봉 드롭 스티커 · 네이버(크리에이터샵)"),
        ("cshop-sticker-diary-kitty", "산리오 키티 다이어리 스티커 · 네이버(크리에이터샵)"),
    ],
    "pack-1220-1930-cozy": [
        ("cp-kitty-glassdeco-winter", "아모스 산리오 글라스데코 헬로키티 · 쿠팡"),
        ("cshop-sticker-deco-riseall", "라이즈올5 헬로키티 데코 스티커 · 네이버(크리에이터샵)"),
        ("cshop-pillow-square-bubbledream-sanrio", "산리오 사각바디필로우 (버블드림) · 네이버(크리에이터샵)"),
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
    "pack-1220-1930-newyear": {
        "design_theme": "bold_red_poster",
        "design_theme_label": "⑤ 볼드 레드 포스터 (bold_red_poster)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 문구세트 2종 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 학용품이 한 세트에 담긴 문구세트 2종 · 12/17 회차 이후 재사용",
            "키티 핑크 봉봉 드롭 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 볼록한 3D 입체 핑크 키티 스티커 · 12/17 회차 이후 재사용",
            "산리오 키티 다이어리 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 60매 방수 키티 스티커 · 12/16 회차 이후 재사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음 · 문구세트·다이어리 스티커 사진에는 헬로키티의 친구 캐릭터가 함께 보임)",
        ],
        "source": "크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 19:30 확인",
        "revision_note": "2026-12-20 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑤ 볼드 레드 포스터). '키티신년' 새 축 — 새 다이어리 펼치기 전에 챙기는 키티 문구·스티커 3종(문구세트 2종·봉봉 드롭 스티커·다이어리 스티커). 12/20 13:00(키티레드·키티브런치)·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "볼드 레드 포스터(⑤) — 시그니처 레드(#D90429) 바탕 · 초대형 화이트 산세리프 타이포 · 화이트 보더 실사(932×968) · 상단 TODAYKITTY SPECIAL / RED EDITION 헤어라인 · 하단 핑크 라인과 [키티신년] → DM 표기. 5컷(표지 + 상품 3 + '댓글 남기면 [키티신년]' 저장 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1220-1930-cozy": {
        "design_theme": "split_collage",
        "design_theme_label": "③ 스플릿 3분할 콜라주 (split_collage)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "아모스 산리오 글라스데코 헬로키티 — 쿠팡파트너스 제휴 링크 · 유리·거울에 붙여 꾸미는 겨울 글라스데코 · 12/17 회차 이후 재사용",
            "라이즈올5 헬로키티 데코 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 체크 패턴 위 키티 데코 스티커 · 12/17 회차 이후 재사용",
            "산리오 사각바디필로우 (버블드림) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 분홍 헬로키티 사각바디필로우 · 12/17 회차 이후 재사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음 · 사각바디필로우 사진에는 헬로키티의 친구 캐릭터가 함께 보임)",
        ],
        "source": "쿠팡·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 19:30 확인",
        "revision_note": "2026-12-20 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ③ 스플릿 3분할 콜라주). '키티집콕' 새 축 — 집에서 꾸미고 뒹굴거리는 겨울 집콕 키티 3종(글라스데코·데코 스티커·사각바디필로우). 12/20 13:00(키티레드·키티브런치)·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "스플릿 3분할 콜라주(③) — 직각 3컷 그리드 표지(상단 큰 칸 1 + 하단 2칸, 흰 여백) · 컷마다 직각 흰색 인덱스 태그(라운드 0) · 상품 컷은 큰 사진(968×884) + 3장 썸네일 줄 + 하단 제목·설명 · 마무리 '한 번에 정리한 3종' 목차와 댓글 [키티집콕] → DM 링크 유도. 5컷(표지 + 상품 3 + 정리). 확대는 사진 레이어에만, 텍스트 고정.",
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
