#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 19:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-24-1930.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-24"

PIECE_ITEMS = {
    "pack-1224-1930-magazine": [
        ("kyobo-osyare-techo-kitty-tote-bag", "大人のおしゃれ手帖 增刊 2026.11 (헬로키티 토트백&파우치) · 교보문고"),
        ("kyobo-inred-kitty-pouch", "인레드 IN RED 2026.12 (헬로키티 똑딱이 파우치) · 교보문고"),
        ("kyobo-kitty-friend-sticker-minibook", "헬로키티 프렌드 스티커미니북 · 교보문고"),
    ],
    "pack-1224-1930-living": [
        ("gmarket-kitty-quilt-mini-blanket", "헬로키티 양면 누비 미니 퀼트이불 (여름담요·낮잠이불) · G마켓"),
        ("cshop-towel-bath-60x120-kitty", "헬로키티 바스타월 60x120cm · 크리에이터샵"),
        ("cshop-umbrella-clear-kids-kitty", "헬로키티 어린이 투명 우산 · 크리에이터샵"),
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
    "pack-1224-1930-magazine": {
        "design_theme": "journal_press",
        "design_theme_label": "⑩ 저널 헤드라인 (journal_press)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "大人のおしゃれ手帖 增刊 2026.11 (헬로키티 토트백&파우치) — 교보문고 제휴 링크 · 초록색 헬로키티 토트백과 빨간 캔 모양 파우치가 함께 들어 있는 일본 잡지 부록 · 토트백 'HELLO KITTY'·사과 그림·'GIVE YOUR HEART A SMILE' 문구 · '© 2026 SANRIO CO., LTD. APPROVAL NO. L672595' 표기 · 실물 사진(1000×1000) · 12.13 확인",
            "인레드 IN RED 2026.12 (헬로키티 똑딱이 파우치) — 교보문고 제휴 링크 · 체크무늬 헬로키티 똑딱이 파우치가 부록인 IN RED 12월호 · 파우치에 'SPICK & SPAN' 로고와 헬로키티 얼굴 · 실물 사진(950×1200) · 12.13 확인",
            "헬로키티 프렌드 스티커미니북 — 교보문고 제휴 링크 · 표지에 '스티커 219개'라고 적힌 120쪽 미니북 · 실물 사진(1000×1105) · 12.13 확인",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(스티커미니북의 작은 곰돌이는 헬로키티의 친구 캐릭터) · 'SPICK & SPAN'·'© 2026 SANRIO'는 상품 자체 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음 · IN RED 표지는 잡지 표지 모델 사진",
            "제외 후보 — 코렐 헬로키티 애플가든 삼절접시 22cm(오늘의집 403·13:00 판매정지 확인으로 제외) · 헬로키티 에어로 스파크티 3개(이번 회차 미사용)",
        ],
        "source": "교보문고 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 19:30 확인",
        "revision_note": "2026-12-24 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑩ 저널 헤드라인). 교보문고 키티 잡지부록 3종으로 '키티잡지부록' 새 축. 직전 13:00 회차 마지막 편 테마 ① 매거진 에디토리얼(editorial_white) 연속 사용과 13:00의 ⑧ 소프트 아이보리 에디트(soft_ivory)를 피했다. 12-24 01:00·04:00·07:30·13:00 사용 상품·키워드(키티패션·키티사각파우치·키티문구선물·키티데스크소품·키티대용량파우치·키티이중파우치·키티블라인드·키티그립톡·키티폰소품·키티아침루틴·키티봉봉스티커·키티홈웨어)와 겹치지 않는다.",
        "production_note": "저널 헤드라인(⑩) — 오프화이트(#FAF9F6) 바탕 · 굵은 상하 더블 라인 · 신문 헤드라인형 명사 제목 · 실사 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티잡지부록] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만. 흰 배경 상품 사진에서도 읽히도록 ⑦ 2단 매거진 스프레드(상단 실사 위 흰색 헤더)에서 이 테마로 교체했다.",
    },
    "pack-1224-1930-living": {
        "design_theme": "bold_red_poster",
        "design_theme_label": "⑤ 볼드 레드 포스터 (bold_red_poster)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 양면 누비 미니 퀼트이불 (여름담요·낮잠이불) — G마켓 제휴 링크 · 핑크와 레드 두 가지 양면 누비 퀼트 매트 · 포장 표기 'HELLO KITTY'·'キルトマット' · 실물 사진(600×600) · 12.13 확인",
            "헬로키티 바스타월 60x120cm — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴이 크게 들어간 약 60×120cm 바스타월 · 포장 표기 'BATH TOWEL'·'サイズ:約60×120cm'·'吸水速乾' · 실물 사진(600×600) · 12.12 등록",
            "헬로키티 어린이 투명 우산 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티와 곰돌이 친구가 그려진 투명 우산 · 노란 손잡이 · 실물 사진(600×600) · 12.17 확인",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(우산의 곰돌이는 헬로키티의 친구 캐릭터) · 'HELLO KITTY'·'キルトマット'·'BATH TOWEL'은 상품 자체 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 코렐 헬로키티 애플가든 삼절접시 22cm(오늘의집 403·13:00 판매정지 확인으로 제외) · 헬로키티 에어로 스파크티 3개(이번 회차 미사용)",
        ],
        "source": "G마켓·네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 19:30 확인",
        "revision_note": "2026-12-24 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑤ 볼드 레드 포스터). 헬로키티 생활용품 3종(퀼트이불·바스타월·어린이 투명 우산)으로 '키티생활용품' 새 축. 직전 13:00 회차 마지막 편 테마 ① 매거진 에디토리얼(editorial_white) 연속 사용을 피했다. 12-24 01:00·04:00·07:30·13:00 사용 상품·키워드와 겹치지 않는다.",
        "production_note": "볼드 레드 포스터(⑤) — 시그니처 레드(#D90429) 바탕 · 초대형 화이트 타이포 · 화이트 보더 실사. 5컷(표지 + 상품 3 + 댓글 [키티생활용품] 유도 목차 + DM 안내). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
