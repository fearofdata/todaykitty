#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 13:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-23-1300.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-23"

PIECE_ITEMS = {
    "pack-1223-1300-new": [
        ("cshop-pouch-quilt-check-kitty", "헬로키티 퀼팅 체크 화장품 파우치 · 크리에이터샵"),
        ("cshop-tee-spao-longsleeve-kitty", "스파오 헬로키티 코튼스판 라운드넥 긴팔티 · 크리에이터샵"),
        ("cshop-shower-filter-vitamin-kitty", "바른생활수 비타민 샤워필터 헬로키티 (1+1) · 크리에이터샵"),
    ],
    "pack-1223-1300-cafe": [
        ("ohou-kitty-bread-plate-mug", "보프렌즈 헬로키티 식빵 플레이트 앤 머그세트 · 오늘의집"),
        ("cshop-mug-face-240-red", "헬로키티 얼굴머그컵 240ml (레드) · 크리에이터샵"),
        ("cshop-mug-melamine-nordic-270", "헬로키티 북유럽 멜라민 머그컵 270ml · 크리에이터샵"),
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
    "pack-1223-1300-new": {
        "design_theme": "journal_press",
        "design_theme_label": "⑩ 저널 헤드라인 (journal_press)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 퀼팅 체크 화장품 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 체크 퀼팅 대용량 화장품·여행 파우치(패치·손잡이 포함) · 실물 사진(1000×1000) · 12.23 10:20 크리에이터샵 신규 등록 · 첫 사용",
            "스파오 헬로키티 코튼스판 라운드넥 긴팔티 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트 · 품번 SPLAG49U09 · 실물 사진(1000×1000) · 12.23 10:20 크리에이터샵 신규 등록 · 첫 사용",
            "바른생활수 비타민 샤워필터 헬로키티 (1+1) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 염소·녹물 제거 비타민 샤워필터 1+1 기획 · 실물 사진(1000×1000) · 12.23 10:20 크리에이터샵 신규 등록 · 첫 사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 파우치 패치의 작은 곰인형은 헬로키티가 안고 있는 테디베어 일러스트(산리오 타 캐릭터 아님) · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 13:00 확인",
        "revision_note": "2026-12-23 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑩ 저널 헤드라인). 12.23 크리에이터샵 신규 등록 3종으로 '키티신상' 새 축. 직전 07:30 회차(테마 ③ 스플릿 3분할 콜라주 · 키티미니백)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "저널 헤드라인(⑩) — 오프화이트(#FAF9F6) 바탕 · 굵은 상하 더블 라인 · 신문 헤드라인형 명사 제목 · 실사 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티신상] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1223-1300-cafe": {
        "design_theme": "bold_red_poster",
        "design_theme_label": "⑤ 볼드 레드 포스터 (bold_red_poster)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "보프렌즈 헬로키티 식빵 플레이트 앤 머그세트 — 오늘의집 제휴 직링크 · 식빵 모양 접시(160×195×22mm) + 머그 270ml 2피스 · 식기세척기·전자레인지·오븐 사용 가능 · 오늘의집 단독 · 실물 사진(800×800) · 12/19 07:30(키티주방)·12/21 04:00(키티한상) 이후 재사용",
            "헬로키티 얼굴머그컵 240ml (레드) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 레드 머그컵 240ml · 실물 사진(600×600) · 12/21 04:00(키티한상) 이후 재사용",
            "헬로키티 북유럽 멜라민 머그컵 270ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 멜라민 소재 270ml 머그컵 · 실물 사진(600×600) · 12/18 13:00(키티머그) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 'Sanrio' 표기는 공식 라이선스 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 코렐 헬로키티 애플가든 삼절접시(2026.12.16 22:05 확인 시 일시 판매정지 상태) · 헬로키티 4겹 핑크리본 화장지(사진에 '아이티씨 직영' 판매처 표기) · 유니클로 헬로키티 반팔 티셔츠(다캐릭터 혼입)",
        ],
        "source": "오늘의집·네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-23 13:00 확인",
        "revision_note": "2026-12-23 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑤ 볼드 레드 포스터). 집에서 즐기는 식기 3종을 '키티카페' 새 축으로 묶음. 직전 07:30 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "볼드 레드 포스터(⑤) — 시그니처 레드(#D90429) 바탕 · 초대형 화이트 타이포 · 화이트 보더 실사 프레임. 5컷(표지 + 상품 3 + '댓글 남기면 [키티카페]' 목차 + 댓글 [키티카페] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
