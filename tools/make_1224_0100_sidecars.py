#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 01:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-24-0100.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-24"

PIECE_ITEMS = {
    "pack-1224-0100-fashion": [
        ("cshop-cap-baseball-kitty", "헬로키티 여성 야구모자 · 크리에이터샵"),
        ("cshop-socks-cotton-midtube-kitty", "헬로키티 코튼 미드 튜브 양말 · 크리에이터샵"),
        ("cshop-slipper-pwx-jenny-kitty", "PWX 헬로키티 제니 슬리퍼 · 크리에이터샵"),
    ],
    "pack-1224-0100-pouch": [
        ("cshop-pouch-square-pattern-kitty", "헬로키티 패턴 사각 파우치 · 크리에이터샵"),
        ("cshop-pouch-square-simple-2color", "헬로키티 심플 사각 파우치 2컬러 · 크리에이터샵"),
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
    "pack-1224-0100-fashion": {
        "design_theme": "dual_spread",
        "design_theme_label": "⑦ 2단 매거진 스프레드 (dual_spread)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 여성 야구모자 (넓은챙 캐주얼 캡) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트 크라운·레드 챙에 헬로키티 자수가 들어간 넓은챙 야구모자 · 실물 사진(1440×1920) · 12.21 10:30 등록 · 이번 회차 첫 사용",
            "헬로키티 코튼 미드 튜브 양말 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴이 들어간 코튼 미드 튜브 양말(그레이·블랙·화이트) · 실물 사진(800×800) · 12.21 10:30 등록 · 이번 회차 첫 사용 · 양말에 새겨진 'IN:TOUR'는 상품 자체의 브랜드 문구(판매처 워터마크 아님)",
            "PWX 헬로키티 제니 슬리퍼 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 삼선 스트라이프에 헬로키티 얼굴을 얹은 슬라이드 슬리퍼(블랙·핑크·화이트) · 실물 사진(800×800) · 12.12 등록 · 이번 회차 첫 사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 양말 사진의 작은 곰돌이는 테디베어 일러스트(산리오 타 캐릭터 아님) · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 산리오 볼빨간 헬로키티 사운드 인형(패키지에 다캐릭터 혼입) · 산리오 골드 인형 키링(사진 우상단 'Sanrio' 로고 오버레이) · 헬로키티 미니 파우치 키링(600×600 저해상도) · 씨플 헬로키티 욕실화·사무실 방석(쿠팡 492×492·640×640 저해상도)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 01:00 확인",
        "revision_note": "2026-12-24 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑦ 2단 매거진 스프레드). 크리에이터샵 헬로키티 겨울 패션 소품 3종으로 '키티패션' 새 축. 직전 22:00 회차 마지막 편 테마 ① 매거진 에디토리얼(editorial_white) 연속 사용을 피했다. 12-23 사용 상품·키워드(키티연말선물·키티겨울파우치·키티겨울침구·키티침실쿠션·키티아침식탁·키티도시락통·키티인형참·키티럭셔리·키티무드등·키티미니백·키티신상·키티카페·키티다꾸템·키티미니지갑·키티보틀·키티2027)와 겹치지 않는다.",
        "production_note": "2단 매거진 스프레드(⑦) — 상단 실사 55% + 하단 화이트 텍스트 블록(큰 넘버 01 + 명사형 설명) · 세리프 제목. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티패션] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1224-0100-pouch": {
        "design_theme": "bold_red_poster",
        "design_theme_label": "⑤ 볼드 레드 포스터 (bold_red_poster)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 패턴 사각 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴과 리본이 빼곡한 패턴 사각 파우치(레드·블랙) · 실물 사진(1254×1254) · 12.15 등록 · 이번 회차 첫 사용",
            "헬로키티 심플 사각 파우치 2컬러 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 앞면에 작은 헬로키티 자수가 들어간 심플 사각 파우치(레드·블랙) · 실물 사진(1254×1254) · 12.15 등록 · 이번 회차 첫 사용",
            "헬로키티 별패턴 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 별과 사과 패턴 사이로 헬로키티가 그려진 레드 손잡이 파우치 · 실물 사진(1920×1920) · 12.15 등록 · 이번 회차 첫 사용 · 배경의 소품은 상품이 아님",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 메쉬 미니 파우치(사진 우상단 'Sanrio' 로고 오버레이) · 헬로키티 골드참 파우치(사진 우상단 'Sanrio' 로고 오버레이) · 일본식 레오파드핑크 파우치(다캐릭터 혼입) · 산리오 소프트 핸드타올 5P(여러 캐릭터 타월 구성)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 01:00 확인",
        "revision_note": "2026-12-24 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑤ 볼드 레드 포스터). 크리에이터샵 헬로키티 사각 파우치 3종으로 '키티사각파우치' 새 축. 직전 22:00 회차 마지막 편 테마 ① 매거진 에디토리얼(editorial_white) 연속 사용을 피했다. 12-23 사용 상품·키워드(키티연말선물·키티겨울파우치·키티겨울침구·키티침실쿠션·키티아침식탁·키티도시락통·키티인형참·키티럭셔리·키티무드등·키티미니백·키티신상·키티카페·키티다꾸템·키티미니지갑·키티보틀·키티2027)와 겹치지 않는다.",
        "production_note": "볼드 레드 포스터(⑤) — 시그니처 레드(#D90429) 바탕 · 초대형 화이트 타이포 · 화이트 보더 실사. 5컷(표지 + 상품 3 + '댓글 남기면 [키티사각파우치]' 포스터 + TODAYKITTY.KR 워드마크). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
