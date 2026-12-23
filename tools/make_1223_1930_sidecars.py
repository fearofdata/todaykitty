#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 19:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-23-1930.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-23"

PIECE_ITEMS = {
    "pack-1223-1930-dakku": [
        ("cshop-sticker-diary-deco-kitty", "헬로키티 다이어리 꾸미기 스티커 · 크리에이터샵"),
        ("cshop-sticker-deco-riseall", "라이즈올5 헬로키티 데코 스티커 · 크리에이터샵"),
        ("cshop-notebook-math-quarter-kitty", "헬로키티 4등분 수학 연습장 · 크리에이터샵"),
    ],
    "pack-1223-1930-wallet": [
        ("cshop-money-pouch-face-kitty", "헬로키티 얼굴 동전지갑 · 크리에이터샵"),
        ("cshop-wallet-roomtour-kitty-magsafe", "산리오 룸투어 키티 카드지갑 · 크리에이터샵"),
        ("cshop-wallet-card-hearttogether-kitty", "산리오 하트투게더 키티 카드지갑 · 크리에이터샵"),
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
    "pack-1223-1930-dakku": {
        "design_theme": "soft_ivory",
        "design_theme_label": "⑧ 소프트 아이보리 에디트 (soft_ivory)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 다이어리 꾸미기 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 체크 시트 2종에 담긴 헬로키티 다꾸 스티커(일본 정품 문구) · 실물 사진(1000×1000) · 12.22 19:30(키티스티커) 이후 재사용",
            "라이즈올5 헬로키티 데코 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 다이어리·폰·키캡용 데코 스티커 · 실물 사진(1000×1000) · 12.20 19:30(키티집콕)·12.22 19:30(키티스티커) 이후 재사용",
            "헬로키티 4등분 수학 연습장 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 4등분으로 나뉜 스프링 노트 연습장 · 실물 사진(1000×1000) · 12.21 22:00(키티방학) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 스티커 시트의 작은 곰인형은 테디베어 일러스트(산리오 타 캐릭터 아님) · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 미니 원형 씰 스티커(488×442 저해상도·'Green' 표기) · 헬로키티 꼬망 만년 스탬프('Green' 판매처 표기) · 키티 핑크 봉봉 드롭 스티커(콜라보 표기 확인 필요)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 19:30 확인",
        "revision_note": "2026-12-23 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑧ 소프트 아이보리 에디트). 크리에이터샵 헬로키티 다꾸·공책 3종으로 '키티다꾸템' 새 축. 직전 13:00 회차(⑩ 저널 헤드라인 · ⑤ 볼드 레드 포스터)와 테마·상품·키워드가 겹치지 않는다. 오늘 01:00·04:00·07:30·13:00 사용 상품·키워드 미재사용.",
        "production_note": "소프트 아이보리 에디트(⑧) — 연한 아이보리·블러쉬(#FDF7F8) 바탕 · 버건디/차콜 타이포 · 직각 사진 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티다꾸템] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-1930-wallet": {
        "design_theme": "archive_film",
        "design_theme_label": "④ 아카이브 필름 (archive_film)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 얼굴 동전지갑 (지퍼 미니 파우치) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 동전·이어폰·상비약을 담는 얼굴 모양 지퍼 미니 파우치 · 실물 사진(1000×1000) · 12.21 22:00(키티수납) 이후 재사용",
            "산리오 룸투어 키티 카드지갑 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 티타임 룸투어 디자인의 맥세이프 카드지갑 · 실물 사진(800×800) · 12.20 22:00(키티소지품) 이후 재사용",
            "산리오 하트투게더 키티 카드지갑 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 하트를 안은 헬로키티 디자인의 맥세이프 범퍼 카드지갑 · 실물 사진(800×800) · 12.21 01:00(키티실용템) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 동전지갑 레드 디자인의 짝꿍 캐릭터는 헬로키티의 파트너 디어대니얼(산리오 공식 라인) · 하트투게더의 작은 곰은 테디베어 일러스트 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 산리오 포켓지갑(다캐릭터) · 산리오 히팝 키티 카드지갑(쿠로미 혼입) · 산리오 키링 워터볼·보틀 워터볼 키링(다캐릭터) · 산리오 접이식 거울빗(다캐릭터)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 19:30 확인",
        "revision_note": "2026-12-23 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ④ 아카이브 필름). 크리에이터샵 헬로키티 미니 지갑 3종으로 '키티미니지갑' 새 축. 직전 13:00 회차(⑩ 저널 헤드라인 · ⑤ 볼드 레드 포스터)와 테마·상품·키워드가 겹치지 않는다. 오늘 01:00·04:00·07:30·13:00 사용 상품·키워드 미재사용.",
        "production_note": "아카이브 필름(④) — 크림 종이(#F4F1EA) 바탕 · 화이트 인화 사진 프레임 · 감성 세리프. 5컷(표지 + 상품 3 + 필름 스트립 '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티미니지갑] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
