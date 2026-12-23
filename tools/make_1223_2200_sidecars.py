#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 22:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-23-2200.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-23"

PIECE_ITEMS = {
    "pack-1223-2200-bottle": [
        ("cshop-tumbler-one-touch-360", "헬로키티 원터치 텀블러 360ml · 크리에이터샵"),
        ("cshop-tumbler-ceramic-700-kitty", "헬로키티 대용량 세라믹 코팅 텀블러 700ml · 크리에이터샵"),
        ("cshop-bottle-steel-pink-flower-kitty", "헬로키티 스텐 보온 물병 (핑크 플라워) · 크리에이터샵"),
    ],
    "pack-1223-2200-calendar": [
        ("cshop-2027-calendar-wall-kitty", "산리오 헬로키티 2027년 벽걸이 달력 · 크리에이터샵"),
        ("cshop-2027-calendar-wall-gingham-kitty", "헬로키티 2027년 벽걸이 달력 (체크 패턴) · 크리에이터샵"),
        ("cshop-2027-diary-kitty", "2027년 키티 다이어리 (먼슬리) · 크리에이터샵"),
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
    "pack-1223-2200-bottle": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 원터치 텀블러 360ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 한 손으로 여는 원터치 360ml 스텐 텀블러(핑크·화이트·레드) · 실물 사진(1000×1000) · 12.17 등록 · 12.19 04:00(키티텀블러) 이후 재사용",
            "헬로키티 대용량 세라믹 코팅 텀블러 700ml (빨대형·화이트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 세라믹 내부 코팅 보온보냉 빨대 텀블러 700ml(화이트·핑크 리본 손잡이) · 실물 사진(1200×1200) · 12.22 10:20 등록 · 12.22 13:00(키티양치) 이후 재사용",
            "헬로키티 스텐 보온 물병 (핑크 플라워) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 플라워 프린트 핑크 스텐 보온 물병(유아·아동용) · 실물 사진(1440×1440) · 12.21 10:40 소급 등록 · 12.22 04:00(키티보온) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 원터치 텀블러 핑크·물병에 함께 그려진 작은 곰인형은 테디베어 일러스트(산리오 타 캐릭터 아님) · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 각인 텀블러 350ml(원터치 텀블러와 디자인·용도 중복) · 산리오 퍼피벌룬 스텐 머그보틀(다캐릭터) · 산리오 우주캡슐 텀블러 7종(다캐릭터) · 헬로키티 빨대 텀블러 700ml(사진에 판매처 표기)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 22:00 확인",
        "revision_note": "2026-12-23 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). 크리에이터샵 헬로키티 보틀·텀블러 3종으로 '키티보틀' 새 축. 직전 19:30 회차(⑧ 소프트 아이보리 에디트 · ④ 아카이브 필름)와 테마·상품·키워드가 겹치지 않는다. 오늘 01:00·04:00·07:30·13:00·19:30 사용 상품·키워드 미재사용.",
        "production_note": "카탈로그 인덱스(⑨) — 상단 스펙 인덱스 라인(ITEM / STORE / KEYWORD) · 큰 제품 컷 · 하단 요약. 5컷(표지 + 상품 3 + '저장용 목차' + 댓글 [키티보틀] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-2200-calendar": {
        "design_theme": "editorial_white",
        "design_theme_label": "① 매거진 에디토리얼 (editorial_white)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 2027년 벽걸이 달력 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 2027년 헬로키티 핑크 벽걸이 달력 · 실물 사진(1477×1477) · 12.21 10:30 등록 · 12.22 01:00(키티새해) 이후 재사용",
            "헬로키티 2027년 벽걸이 달력 (체크 패턴) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 2027년 헬로키티 체크 패턴 벽걸이 달력(신년 선물용) · 실물 사진(495×423) · 12.21 10:40 소급 등록 · 이번 회차 첫 사용",
            "2027년 키티 다이어리 (먼슬리) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 2027년 헬로키티 A6 먼슬리 다이어리(레드 체크 패턴) · 실물 사진(640×640) · 12.21 07:30(키티달력) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 함께 그려진 작은 곰돌이는 테디베어 일러스트(산리오 타 캐릭터 아님) · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 2027년 탁상 달력(447×407 저해상도·배경 책 표지 문구) · 산리오 2027년 탁상달력 시트 캘린더(스누피 혼입) · 산리오 2027 스케줄러 탁상달력(다캐릭터) · 모닝버드 2027 헬로키티 포켓 스케줄러(제휴 링크 없음)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 22:00 확인",
        "revision_note": "2026-12-23 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ① 매거진 에디토리얼). 크리에이터샵 2027 키티 달력·다이어리 3종으로 '키티2027' 새 축. 직전 19:30 회차(⑧ 소프트 아이보리 에디트 · ④ 아카이브 필름)와 테마·상품·키워드가 겹치지 않는다. 오늘 01:00·04:00·07:30·13:00·19:30 사용 상품·키워드 미재사용.",
        "production_note": "매거진 에디토리얼(①) — 화이트(#FFFFFF) 바탕 · 얇은 헤어라인 · 세리프 제목 · 큰 무테두리 실사. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티2027] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
