#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 22:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-21-2200.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-21"

PIECE_ITEMS = {
    "pack-1221-2200-sunap": [
        ("cshop-pouch-cosmetic-large-purple", "헬로키티 대용량 화장품파우치 (퍼플) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-pouch-mesh-mini-kitty", "헬로키티 메쉬 미니 파우치 · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-money-pouch-face-kitty", "헬로키티 얼굴 동전지갑 (지퍼 미니 파우치) · 네이버 쇼핑커넥트(크리에이터샵)"),
    ],
    "pack-1221-2200-banghak": [
        ("cshop-notebook-math-quarter-kitty", "헬로키티 4등분 수학 연습장 · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-tumbler-engraved-350-kitty", "헬로키티 각인 텀블러 350ml (원터치 스텐 빨대텀블러 핑크) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-keyring-doll-leopard-rihap", "리햅 호피코트 태닝 키티 인형 키링 · 네이버 쇼핑커넥트(크리에이터샵)"),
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
    "pack-1221-2200-sunap": {
        "design_theme": "bold_red_poster",
        "design_theme_label": "⑤ 볼드 레드 포스터 (bold_red_poster)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 대용량 화장품파우치 (퍼플) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 손잡이가 달린 사각 대용량 화장품 파우치 · 퍼플 바탕에 헬로키티 패턴 · 사각 메이크업박스형 · 정사각 실물 사진(1080×1080) · 2026-12-15 크리에이터샵 신규 등록 · 12-19 01:00 팩 이후 새 테마 로테이션 첫 사용",
            "헬로키티 메쉬 미니 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 속이 보이는 메쉬 소재 · 스트랩이 달린 미니 파우치 · 4가지 디자인(딸기·체크·블랙·아이스크림) 실물 사진(1000×1000) · 2026-12-15 크리에이터샵 신규 등록 · 새 테마 로테이션 첫 사용",
            "헬로키티 얼굴 동전지갑 (지퍼 미니 파우치) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 지퍼 동전지갑 · 동전·이어폰·상비약 수납 · 레드 파우치와 화이트 얼굴 지갑 실물 사진(1000×1000) · 2026-12-17 13:00 크리에이터샵 신규 등록 · 새 테마 로테이션 첫 사용",
            "사진 캐릭터 확인 — 퍼플 파우치·메쉬 미니 파우치 4종 모두 헬로키티 단일(블랙 메쉬의 왕관 키티 포함) · 얼굴 동전지갑 레드 파우치의 작은 친구는 헬로키티의 친구 디어 대니얼, 화이트 지갑은 헬로키티 얼굴 단독 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음(메쉬 파우치 사진 우상단 Sanrio 브랜드 로고는 상품 사진에 포함된 상표 표기)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 22:00 확인",
        "revision_note": "2026-12-21 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑤ 볼드 레드 포스터). '키티수납' 새 축 — 키티 수납 3종(헬로키티 대용량 화장품파우치 퍼플·헬로키티 메쉬 미니 파우치·헬로키티 얼굴 동전지갑). 12/21 19:30(키티홀리데이·키티겨울방) 사용 상품 조합·키워드를 재사용하지 않으며 기존 DM 키워드와 겹치지 않는다.",
        "production_note": "볼드 레드 포스터(⑤) — 시그니처 레드(#D90429) 바탕 · 초대형 화이트 타이포 · 화이트 보더 실사 · 5컷(표지 + 상품 3 + '댓글 남기면 [키티수납]' 포스터 마무리). 표지 부제를 폭 안에 맞춰 줄임(… 잘림 0). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-2200-banghak": {
        "design_theme": "soft_ivory",
        "design_theme_label": "⑧ 소프트 아이보리 에디트 (soft_ivory)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 4등분 수학 연습장 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 표지의 스프링형 4등분 수학 연습장 · 노란 배경에 연습장과 키티 펜 실물 사진(1000×1000) · 2026-12-21 10:40 크리에이터샵 소급 등록 · 이번 회차 첫 사용",
            "헬로키티 각인 텀블러 350ml (원터치 스텐 빨대텀블러 핑크) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 각인이 들어간 원터치 스텐 텀블러 350ml · 핑크 · 원터치 뚜껑 인셋 컷 포함 실물 사진(1000×1000) · 2026-12-21 10:40 크리에이터샵 소급 등록 · 이번 회차 첫 사용",
            "리햅 호피코트 태닝 키티 인형 키링 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 호피 코트를 입고 태닝한 키티 인형 키링 · 가방고리 스트랩 · 세로 실물 사진(3000×4000) · 2026-12-21 10:40 크리에이터샵 소급 등록 · 이번 회차 첫 사용",
            "사진 캐릭터 확인 — 연습장·키티 펜은 헬로키티 단일 · 텀블러의 작은 곰은 헬로키티 친구 타이니첨 · 호피코트 키티는 헬로키티 단독. 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 22:00 확인",
        "revision_note": "2026-12-21 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑧ 소프트 아이보리 에디트). '키티방학' 새 축 — 키티 방학 준비 3종(헬로키티 4등분 수학 연습장·헬로키티 각인 텀블러 350ml·리햅 호피코트 태닝 키티 인형 키링). 12/21 19:30(키티홀리데이·키티겨울방) 사용 상품 조합·키워드를 재사용하지 않으며 기존 DM 키워드와 겹치지 않는다.",
        "production_note": "소프트 아이보리 에디트(⑧) — 연한 아이보리/블러쉬 단색(#FDF7F8) · 버건디·차콜 세리프 타이포 · 직각 사진 컷 · 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티방학] 유도). 세로형 호피코트 키티 사진(3000×4000)은 중앙 크롭으로 인형 온전히 유지. 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
