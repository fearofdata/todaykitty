#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 01:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-22-0100.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-22"

PIECE_ITEMS = {
    "pack-1222-0100-cozy": [
        ("cshop-pillow-round-sanrio", "산리오 원형바디필로우 · 크리에이터샵"),
        ("cshop-keyring-bakery-sanrio", "산리오 베이커리 키링 인형 (빵 열쇠고리) · 크리에이터샵"),
        ("cshop-keyring-gold-heart-doll-sanrio", "산리오 골드 인형 키링 (골드 하트 키홀더) · 크리에이터샵"),
    ],
    "pack-1222-0100-dakku": [
        ("cshop-sticker-deco-set-sanrio", "산리오 다꾸 스티커 세트 · 크리에이터샵"),
        ("cshop-stamp-perpetual-kitty", "헬로키티 꼬망 만년 스탬프 · 크리에이터샵"),
        ("cshop-2027-calendar-wall-kitty", "산리오 헬로키티 2027년 벽걸이 달력 · 크리에이터샵"),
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
    "pack-1222-0100-cozy": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 원형바디필로우 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 바탕에 헬로키티 얼굴과 Hello Kitty 레터링이 들어간 원형 바디필로우 · 실물 사진(800×800) · 2026-12-12 크리에이터샵 등록 · 첫 릴스 사용",
            "산리오 베이커리 키링 인형 (빵 열쇠고리) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 빵집 컨셉의 헬로키티 얼굴 인형 키링 · 빵 모양 포장 패키지 · 실물 사진(1000×1000) · 2026-12-21 10:40 크리에이터샵 소급 등록 · 첫 릴스 사용",
            "산리오 골드 인형 키링 (골드 하트 키홀더) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 금색 하트 키홀더가 달린 헬로키티 인형 키링 · 실물 사진(860×860) · 2026-12-21 10:30 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(원형바디필로우는 핑크 키티 패턴, 베이커리 키링·골드 하트 키링은 헬로키티 인형) · 베이커리 키링 패키지 우상단 Sanrio 로고와 골드 하트 키링 사진 우상단 Sanrio 로고는 상품 사진에 포함된 상표 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 01:00 확인",
        "revision_note": "2026-12-22 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). '키티포근' 새 축 — 겨울밤에 안고 싶은 키티 포근 소품 3종(산리오 원형바디필로우·산리오 베이커리 키링 인형·산리오 골드 인형 키링). 세 상품 모두 첫 릴스 사용. 12/21 22:00(키티수납·키티방학)·19:30(키티홀리데이·키티겨울방)·13:00·07:30·04:00·01:00 및 12/18~12/20 키워드·구성과 겹치지 않는다.",
        "production_note": "카탈로그 인덱스(⑨) — 화이트 바탕 · 상단 스펙 인덱스 라인(ITEM/STORE/KEYWORD) + 큰 제품 컷 + 하단 요약 · 5컷(표지 + 상품 3 + '저장용 목차' + 댓글 [키티포근] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1222-0100-dakku": {
        "design_theme": "dual_spread",
        "design_theme_label": "⑦ 2단 매거진 스프레드 (dual_spread)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 다꾸 스티커 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 다이어리·소품이 가득한 다꾸 스티커 세트 · 실물 사진(800×800) · 2026-12-12 크리에이터샵 등록 · 첫 릴스 사용",
            "헬로키티 꼬망 만년 스탬프 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 칭찬 문구와 헬로키티 그림이 들어간 만년 스탬프(8가지 색) · 실물 사진(640×640) · 2026-12-21 10:30 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "산리오 헬로키티 2027년 벽걸이 달력 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 2027년 헬로키티 핑크 벽걸이 달력 · 실물 사진(1477×1477) · 2026-12-21 10:30 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "사진 캐릭터 확인 — 다꾸 스티커는 헬로키티 디자인만 모은 세트, 만년 스탬프는 헬로키티 도장만, 벽걸이 달력은 헬로키티와 헬로키티 친구 타이니첨(곰 인형) · 만년 스탬프 사진 우상단 제조사 로고는 상품 사진에 포함된 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 01:00 확인",
        "revision_note": "2026-12-22 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑦ 2단 매거진 스프레드). '키티새해' 새 축 — 2027 새해 다꾸·문구 3종(산리오 다꾸 스티커 세트·헬로키티 꼬망 만년 스탬프·산리오 헬로키티 2027년 벽걸이 달력). 세 상품 모두 첫 릴스 사용. 12/21 22:00(키티수납·키티방학)·19:30(키티홀리데이·키티겨울방)·13:00·07:30·04:00·01:00 및 12/18~12/20 키워드·구성과 겹치지 않는다.",
        "production_note": "2단 매거진 스프레드(⑦) — 상단 실사 55% + 하단 화이트 텍스트 블록(왼쪽 큰 넘버 01·02·03 + 오른쪽 명사형 설명) · 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' + 댓글 [키티새해] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
