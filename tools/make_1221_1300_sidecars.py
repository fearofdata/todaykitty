#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 13:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-21-1300.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-21"

PIECE_ITEMS = {
    "pack-1221-1300-xmas": [
        ("seven-tree-cushion", "헬로키티 트리쿠션세트 · 세븐일레븐 판매 · 쿠팡 대체 링크"),
        ("seven-wreath-set", "헬로키티 리스인형세트 · 세븐일레븐 판매 · 쿠팡 대체 링크"),
        ("cp-kitty-christmas-ornament", "헬로키티 크리스마스 인형 장식품 가방걸이 · 쿠팡파트너스"),
    ],
    "pack-1221-1300-homewear": [
        ("cshop-pajama-long-white-kitty", "화이트 헬로키티 긴팔 잠옷 세트 · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-socks-orange-kitty-riseall", "라이즈올5 헬로키티 여성 양말 (오렌지) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-socks-cotton-midtube-kitty", "헬로키티 코튼 미드 튜브 양말 · 네이버 쇼핑커넥트(크리에이터샵)"),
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
    "pack-1221-1300-xmas": {
        "design_theme": "archive_film",
        "design_theme_label": "④ 아카이브 필름 (archive_film)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 트리쿠션세트 — 쿠팡파트너스 제휴 링크(세븐일레븐 전국 매장 판매) · 빨간 리본을 단 초록 트리 모양 헬로키티 쿠션 · 높이 40cm 안팎 · 12.09 출시 크리스마스 기획 굿즈 · 12/18 04:00 회차 이후 재사용",
            "헬로키티 리스인형세트 — 쿠팡파트너스 제휴 링크(세븐일레븐 전국 매장 판매) · 초록 리스 + 자석 탈부착 헬로키티 인형 + 스낵 구성 · 12.09 출시 · 12/18 04:00 회차 이후 재사용",
            "헬로키티 크리스마스 인형 장식품 가방걸이 — 쿠팡파트너스 제휴 링크 · 산타 모자와 망토를 입은 헬로키티 인형 오너먼트 · 트리 장식·가방걸이 겸용 · 12/16 07:00·12/18 04:00 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음 · 오너먼트 사진 배경의 눈사람은 산리오 캐릭터가 아닌 소품)",
            "검토 후 이번 회차 제외: 스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트(크리에이터샵 신규) — 세로형 박스 사진이라 아카이브 필름 사진 틀(872×880)에서 상단 HELLO KITTY × STARBUCKS 로고가 잘려 다음 회차 후보로 보류",
        ],
        "source": "세븐일레븐·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 13:00 확인",
        "revision_note": "2026-12-21 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ④ 아카이브 필름). '키티크리스마스' 새 축 — 크리스마스 홈데코 3종(헬로키티 트리쿠션세트·헬로키티 리스인형세트·헬로키티 크리스마스 인형 장식품 가방걸이). 12/21 07:30(키티달력·키티쿠션)·04:00 6편·01:00(키티프리미엄·키티실용템)·12/20 22:00(키티소지품·키티살림)·19:30(키티신년·키티집콕)·13:00(키티레드·키티브런치) 등 기존 키워드·구성과 겹치지 않는다.",
        "production_note": "아카이브 필름(④) — 크림 종이(#F4F1EA) 바탕 · 화이트 인화 사진 프레임(872×880) · 감성 세리프 제목 + 모노 캡션 · 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 필름 스트립 + 댓글 [키티크리스마스] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-1300-homewear": {
        "design_theme": "editorial_white",
        "design_theme_label": "① 매거진 에디토리얼 (editorial_white)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "화이트 헬로키티 긴팔 잠옷 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트 바탕에 헬로키티 패턴이 가득한 긴팔 잠옷 상하 세트 · 2026-12-21 10:40 크리에이터샵 공개 목록에서 확인 · 이번 회차 첫 사용",
            "라이즈올5 헬로키티 여성 양말 (오렌지) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 프린트가 들어간 오렌지 컬러 여성 양말 · 2026-12-21 10:40 확인 · 이번 회차 첫 사용",
            "헬로키티 코튼 미드 튜브 양말 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴이 들어간 코튼 미드 튜브 양말(그레이·블랙·화이트) · 2026-12-21 10:30 신규 등록 · 이번 회차 첫 사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음 · 잠옷과 오렌지 양말에 함께 그려진 작은 곰은 헬로키티 친구 타이니첨)",
        ],
        "source": "크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 13:00 확인",
        "revision_note": "2026-12-21 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ① 매거진 에디토리얼). '키티잠옷' 새 축 — 키티 겨울 홈웨어 3종(화이트 헬로키티 긴팔 잠옷 세트·라이즈올5 헬로키티 여성 양말 오렌지·헬로키티 코튼 미드 튜브 양말). 12/21 07:30(키티달력·키티쿠션)·04:00 6편·01:00(키티프리미엄·키티실용템)·12/20 22:00(키티소지품·키티살림)·19:30(키티신년·키티집콕)·13:00(키티레드·키티브런치) 등 기존 키워드·구성과 겹치지 않는다.",
        "production_note": "매거진 에디토리얼(①) — 화이트(#FFFFFF) 바탕 · 얇은 헤어라인 · 세리프 대형 제목 + 큰 무테두리 실사(표지 952×1030 · 상품 952×1100) · 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' + 댓글 [키티잠옷] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
