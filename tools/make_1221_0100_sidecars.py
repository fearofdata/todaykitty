#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 01:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-21-0100.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-21"

PIECE_ITEMS = {
    "pack-1221-0100-premium": [
        ("ohou-kitty-blue-duvet-cover", "하트앤솔 헬로키티 블루 면100 이불커버 세트 · 오늘의집"),
        ("cshop-9090gal-kitty-keychain", "9090girl × HELLO KITTY Gal Kitty 키링 · 크리에이터샵"),
        ("cshop-9090-kitty-tote-bag", "9090 헬로키티 토트 백 · 크리에이터샵"),
    ],
    "pack-1221-0100-useitem": [
        ("cshop-mugbottle-puppyballoon", "산리오 퍼피벌룬 스텐 머그보틀 · 크리에이터샵"),
        ("cshop-wallet-card-hearttogether-kitty", "산리오 하트투게더 키티 카드지갑 · 크리에이터샵"),
        ("cshop-pouch-star-pattern-kitty", "헬로키티 별패턴 파우치 · 크리에이터샵"),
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
    "pack-1221-0100-premium": {
        "design_theme": "mono_black",
        "design_theme_label": "⑥ 모노 블랙 럭셔리 (mono_black)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "하트앤솔 헬로키티 블루 면100 이불커버 세트 — 오늘의집 제휴 직링크 · 블루 핀스트라이프 면100 이불커버 세트 · 12/18 회차 이후 재사용",
            "9090girl × HELLO KITTY Gal Kitty 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 검은 드레스와 핑크 리본을 단 갸루 키티 인형 키링 · 무료배송 · 첫 릴스 사용",
            "9090 헬로키티 토트 백 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 브라운 바탕에 키티 얼굴과 리본을 얹은 9090girl 콜라보 토트 백 · 무료배송 · 12/19 19:30 회차 이후 재사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음)",
        ],
        "source": "오늘의집·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 01:00 확인",
        "revision_note": "2026-12-21 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑥ 모노 블랙 럭셔리). '키티프리미엄' 새 축 — 고가·프리미엄 3종(하트앤솔 이불커버 세트·9090girl Gal Kitty 키링·9090 토트 백). 12/20 22:00(키티소지품·키티살림)·19:30(키티신년·키티집콕)·13:00(키티레드·키티브런치)·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "모노 블랙 럭셔리(⑥) — 매트 블랙(#111111) 바탕 · 얇은 실버/화이트 라인 · 갤러리 컷 실사(표지·상품 컷 흰 여백 프레임) · 산세리프 화이트 타이포. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' + 댓글 [키티프리미엄] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-0100-useitem": {
        "design_theme": "archive_film",
        "design_theme_label": "④ 아카이브 필름 (archive_film)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 퍼피벌룬 스텐 머그보틀 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 빨간 뚜껑과 키티 일러스트가 들어간 스텐 머그보틀 · 첫 릴스 사용",
            "산리오 하트투게더 키티 카드지갑 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 바탕에 하트와 키티가 그려진 카드지갑형 휴대폰 케이스 · 첫 릴스 사용",
            "헬로키티 별패턴 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 별과 사과, 키티가 그려진 화이트 별패턴 파우치 · 첫 릴스 사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음)",
        ],
        "source": "크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 01:00 확인",
        "revision_note": "2026-12-21 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ④ 아카이브 필름). '키티실용템' 새 축 — 겨울 가방에 넣고 다니는 실용템 3종(퍼피벌룬 스텐 머그보틀·하트투게더 카드지갑·별패턴 파우치). 세 상품 모두 첫 릴스 사용. 12/20 22:00·19:30·13:00·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "아카이브 필름(④) — 크림 종이(#F4F1EA) 바탕 · 화이트 인화 사진 프레임 + 모노 캡션 · 감성 세리프 타이포. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 3컷 롤 + 댓글 [키티실용템] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
