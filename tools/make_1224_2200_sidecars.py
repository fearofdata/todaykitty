#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 22:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-24-2200.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-24"

PIECE_ITEMS = {
    "pack-1224-2200-tumbler": [
        ("cshop-bottle-steel-pink-flower-kitty", "헬로키티 스텐 보온 물병 (핑크 플라워) · 크리에이터샵"),
        ("cshop-tumbler-steel-350-kitty", "헬로키티 이중 스텐 텀블러 350ml · 크리에이터샵"),
        ("cshop-tumbler-ceramic-700-kitty", "헬로키티 대용량 세라믹 코팅 텀블러 700ml (빨대형·화이트) · 크리에이터샵"),
    ],
    "pack-1224-2200-pouch": [
        ("cshop-pouch-multi-daithouse-kitty", "다잇하우스 헬로키티 멀티 파우치 · 크리에이터샵"),
        ("cshop-pouch-foam-handle-kitty", "헬로키티 폼 핸들 파우치 · 크리에이터샵"),
        ("cshop-pouch-bokjori-mini-red", "헬로키티 복조리 복주머니 미니파우치 3종세트 · 크리에이터샵"),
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
AFFILIATE_OVERRIDE = {}

META_EXTRA = {
    "pack-1224-2200-tumbler": {
        "design_theme": "archive_film",
        "design_theme_label": "④ 아카이브 필름 (archive_film)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 스텐 보온 물병 (핑크 플라워) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 플라워 프린트에 헬로키티와 곰돌이 친구가 그려진 스텐 보온 물병 · 'Hello Kitty' 표기 · 실물 사진(1440×1440) · 12.21 등록",
            "헬로키티 이중 스텐 텀블러 350ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 캡에 하트 장식이 달린 350ml 이중 스텐 텀블러 · 핑크 별 패턴 · 실물 사진(800×800) · 12.12 등록",
            "헬로키티 대용량 세라믹 코팅 텀블러 700ml (빨대형·화이트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 세라믹 내부 코팅에 빨대가 달린 700ml 대용량 텀블러 · 화이트에 핑크 리본 손잡이 · 실물 사진(1200×1200) · 12.22 등록",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(보온 물병의 곰돌이는 헬로키티의 친구 캐릭터) · 'Hello Kitty'·'HELLO KITTY'는 상품 자체 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 얼굴패치 파우치·헬로키티 실버 리본 퀼팅 파우치(사진 우상단 'Sanrio' 로고 오버레이로 제외) · 코렐 헬로키티 애플가든 삼절접시 22cm(오늘의집 403·판매정지) · 헬로키티 원터치 텀블러 360ml(이번 회차 미사용)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 22:00 확인",
        "revision_note": "2026-12-24 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ④ 아카이브 필름). 크리에이터샵 헬로키티 보온병·텀블러 3종으로 '키티보온병' 새 축. 직전 19:30 회차 마지막 편 테마 ⑤ 볼드 레드 포스터(bold_red_poster) 연속 사용을 피했다. 12-24 01:00·04:00·07:30·13:00·19:30 사용 상품·키워드(키티패션·키티사각파우치·키티문구선물·키티데스크소품·키티대용량파우치·키티이중파우치·키티블라인드·키티그립톡·키티폰소품·키티아침루틴·키티봉봉스티커·키티홈웨어·키티잡지부록·키티생활용품)와 겹치지 않는다.",
        "production_note": "아카이브 필름(④) — 크림 종이(#F4F1EA) 바탕 · 화이트 인화 사진 프레임 · 감성 세리프 제목 · 실사 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티보온병] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1224-2200-pouch": {
        "design_theme": "split_collage",
        "design_theme_label": "③ 스플릿 3분할 콜라주 (split_collage)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "다잇하우스 헬로키티 멀티 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 패턴이 가득한 대용량 여행용 멀티 파우치 · 레드·블랙 2가지 · 'HELLO KITTY' 라벨 · 실물 사진(1254×1254) · 12.15 등록 · 판매 스마트스토어 다잇하우스",
            "헬로키티 폼 핸들 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 'HELLO KITTY' 폼 손잡이가 달린 헬로키티 대용량 화장품 파우치 · 화이트·블루 2가지 · 실물 사진(1355×1355) · 12.15 등록",
            "헬로키티 복조리 복주머니 미니파우치 3종세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 복조리 패턴 스트링 미니파우치 3종세트(레드) · 실물 사진(800×800) · 12.19 등록",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 'HELLO KITTY'는 상품 자체 표기 · 폼 핸들 파우치 배경의 화장품·책은 촬영 소품 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 얼굴패치 파우치·헬로키티 실버 리본 퀼팅 파우치(사진 우상단 'Sanrio' 로고 오버레이로 제외) · 코렐 헬로키티 애플가든 삼절접시 22cm(오늘의집 403·판매정지)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 22:00 확인",
        "revision_note": "2026-12-24 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ③ 스플릿 3분할 콜라주). 크리에이터샵 헬로키티 파우치 3종으로 '키티여행파우치' 새 축. 직전 19:30 회차 마지막 편 테마 ⑤ 볼드 레드 포스터(bold_red_poster) 연속 사용을 피했다. 12-24 01:00·04:00·07:30·13:00·19:30 사용 상품·키워드 14개와 겹치지 않는다.",
        "production_note": "스플릿 3분할 콜라주(③) — 직각 3컷 그리드 · 미니멀 직각 인덱스 태그 · 화이트 바탕 · 검정 산세리프. 5컷(표지 3분할 + 상품 3 + '한 번에 정리한 3종' 목차 + 댓글 [키티여행파우치] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
