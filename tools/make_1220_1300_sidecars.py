#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 13:00 회차(디자인 테마 로테이션 첫 회차 · 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-20-1300.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-20"

PIECE_ITEMS = {
    "pack-1220-1300-red": [
        ("cp-cpple-bath-slipper", "씨플 헬로키티 욕실화 슬리퍼 · 쿠팡"),
        ("cshop-pouch-pvc-large-kitty", "헬로키티 PVC 대용량 파우치 · 네이버(크리에이터샵)"),
        ("cshop-case-card-magsafe-kitty", "빼꼼 키티 맥세이프 카드지갑 케이스 · 네이버(크리에이터샵)"),
    ],
    "pack-1220-1300-brunch": [
        ("ohou-kitty-vintage-brunch-set", "보퀴진 헬로키티 빈티지 브런치 1인세트 · 오늘의집"),
        ("cp-dainiz-cereal-bowl", "데이니즈 산리오캐릭터즈 시리얼볼 (헬로키티) · 쿠팡"),
        ("cp-kitty-flower-vase-figure", "티류으스 키티 화병 피규어 오브제 · 쿠팡"),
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
    "pack-1220-1300-red": {
        "design_theme": "question_hook",
        "design_theme_label": "질문·공감 훅형 (③)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "씨플 헬로키티 욕실화 슬리퍼 — 쿠팡파트너스 제휴 링크 · 헬로키티 얼굴이 달린 빨간 털 슬리퍼 · 미끄럼방지 실내화 · 12/16 회차 이후 재사용",
            "헬로키티 PVC 대용량 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 프린트 빨간 PVC 대용량 화장품 파우치 · 12/17 회차 이후 재사용",
            "빼꼼 키티 맥세이프 카드지갑 케이스 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 빨간 맥세이프 카드지갑 케이스 · 아이폰 17·16·15 기종 선택 · 이번 회차 첫 사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음 · 카드지갑 케이스 사진에는 헬로키티의 곰 친구 타이니첨이 함께 보임)",
        ],
        "source": "쿠팡·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 13:00 확인",
        "revision_note": "2026-12-20 13:00 회차 신규 제작 · 디자인 테마 로테이션 첫 회차(테마 ③ 질문·공감 훅형). '키티레드' 새 축 — 빨간색으로 모은 키티 소품 3종(욕실화·PVC 대용량 파우치·맥세이프 카드지갑 케이스). 12/20 07:30(키티물통·키티화장대)·04:00 6편·01:00 2편 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "question_hook(③ 질문·공감 훅형) — 0~1.5초 '키티는 핑크만 있는 줄 알았지?' 공감 한 줄을 흐린 실물 배경 위에 얹고(정형화된 표지 없음), 1.5초부터 바로 실물 사진 컷 3개(스튜디오 카드 + 굵은 한 줄 카피 + 댓글 키워드 안내)로 전환. 로고·문구는 고정, 확대는 사진 레이어에만. 마지막 2.4초는 댓글 [키티레드] → DM 링크 유도.",
    },
    "pack-1220-1300-brunch": {
        "design_theme": "white_editorial",
        "design_theme_label": "화이트 매거진·에디토리얼형 (④)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "보퀴진 헬로키티 빈티지 브런치 1인세트 — 오늘의집 제휴 직링크 · 머그 1P + 플레이트 1P · 빈티지 체크 패키지 · 12/16 회차 이후 재사용",
            "데이니즈 산리오캐릭터즈 시리얼볼 (헬로키티) — 쿠팡파트너스 제휴 링크 · 우유와 시리얼을 담는 헬로키티 시리얼볼 · 헬로키티 옵션 · 12/16 회차 이후 재사용",
            "티류으스 키티 화병 피규어 오브제 — 쿠팡파트너스 제휴 링크 · 꽃을 꽂아 두는 키티 피규어 화병 · 12/17 회차 이후 재사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(브런치 1인세트 사진에는 헬로키티의 곰 친구 타이니첨이 함께 보임 · 다른 산리오 캐릭터 없음)",
        ],
        "source": "오늘의집·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 13:00 확인",
        "revision_note": "2026-12-20 13:00 회차 신규 제작 · 디자인 테마 로테이션 첫 회차(테마 ④ 화이트 매거진·에디토리얼형). '키티브런치' 새 축 — 겨울 아침 식탁 위 키티 3종(빈티지 브런치 1인세트·시리얼볼·화병 오브제). 12/20 07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "white_editorial(④ 화이트 매거진·에디토리얼형) — 순수 화이트 배경, 명조(Noto Serif CJK KR) 명사형 타이틀 '키티 브런치 테이블', 라틴 kicker·큰 번호(01~03)·얇은 괘선·넉넉한 여백의 매거진 지면. 표지(히어로 컷) + 상품 지면 3쪽 + '저장해 두고 천천히 골라 봐' 총정리 마무리(댓글 [키티브런치] → DM 링크). 텍스트·로고는 고정, 확대는 사진 레이어에만. 화이트 배경이라 컷 전환은 플래시 없이 하드컷.",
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
        video_desc = ("%s.mp4 · 1080x1920 · 30fps · 총 %.1f초 · H.264 + 무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                      % (pid, sum(durations) if durations else 0.0, pid))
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
