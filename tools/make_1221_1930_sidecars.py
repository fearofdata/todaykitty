#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 19:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-21-1930.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-21"

PIECE_ITEMS = {
    "pack-1221-1930-holiday": [
        ("cshop-xmas-tree-starbucks-kitty", "스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트 · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-pouch-cosmetic-redkitty-large", "헬로키티 대용량 화장품 파우치 가방 (레드키티·여행용 핸드백) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-cap-baseball-kitty", "헬로키티 여성 야구모자 (넓은챙 캐주얼 캡) · 네이버 쇼핑커넥트(크리에이터샵)"),
    ],
    "pack-1221-1930-winterroom": [
        ("cshop-blanket-flannel-nap-kitty", "헬로키티 플란넬 낮잠 담요 150×110cm (MTK402) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-bottle-steel-pink-flower-kitty", "헬로키티 스텐 보온 물병 (핑크 플라워) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-mug-square-dot-kitty", "헬로키티 사각 머그잔 (핑크·퍼플 도트) · 네이버 쇼핑커넥트(크리에이터샵)"),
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
    "pack-1221-1930-holiday": {
        "design_theme": "fullbleed_lookbook",
        "design_theme_label": "② 풀블리드 룩북 (fullbleed_lookbook)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 스타벅스와 헬로키티의 크리스마스 협업 · 레드 박스에 트리와 컵 오너먼트 일러스트 · 세로형 박스 실물 사진(962×1282) · 2026-12-21 10:40 크리에이터샵 공개 목록에서 확인 · 이번 회차 첫 사용",
            "헬로키티 대용량 화장품 파우치 가방 (레드키티·여행용 핸드백) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트 바탕에 레드키티 패턴 · 레드 손잡이 · 여행·세면도구용 대용량 파우치 가방 · 세로 사진(1440×1920) · 2026-12-21 10:40 확인 · 이번 회차 첫 사용",
            "헬로키티 여성 야구모자 (넓은챙 캐주얼 캡) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트 크라운에 레드 챙 · 헬로키티 자수 · 넓은챙 캐주얼 캡 · 세로 사진(1440×1920) · 2026-12-21 10:30 크리에이터샵 신규 등록 · 이번 회차 첫 사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음 · 박스 일러스트의 헬로키티와 스타벅스 컵 오너먼트 외 타 캐릭터 없음 · 판매처 워터마크 없음)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 19:30 확인",
        "revision_note": "2026-12-21 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ② 풀블리드 룩북). '키티홀리데이' 새 축 — 키티 홀리데이 3종(스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트·헬로키티 대용량 화장품 파우치 가방 레드키티·헬로키티 여성 야구모자). 12/21 13:00(키티크리스마스·키티잠옷)·07:30(키티달력·키티쿠션)·04:00 6편·01:00(키티프리미엄·키티실용템)·12/20(키티신년·키티집콕·키티소지품·키티살림) 등 기존 키워드·구성과 겹치지 않는다.",
        "production_note": "풀블리드 룩북(②) — 100% 화면을 채운 실사(1080×1920) · 얇은 상하 스크림 · 화이트 산세리프 타이포 · 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' + 댓글 [키티홀리데이] 유도). 세로 사진 3종을 크롭 없이 꽉 채워 스타벅스 X 헬로키티 로고 잘림 0 확인. 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-1930-winterroom": {
        "design_theme": "journal_press",
        "design_theme_label": "⑩ 저널 헤드라인 (journal_press)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 플란넬 낮잠 담요 150×110cm (MTK402) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 플란넬 소재 150×110cm 낮잠·무릎 담요 · 사무실·소파·캠핑용 숄 블랭킷 · 초록 들판에 헬로키티가 그려진 패치워크 디자인 · 2026-12-21 10:30 크리에이터샵 신규 등록 · 이번 회차 첫 사용",
            "헬로키티 스텐 보온 물병 (핑크 플라워) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 플라워 패턴에 헬로키티 그림 · 스텐 보온 물병 · 2026-12-21 10:40 확인 · 이번 회차 첫 사용",
            "헬로키티 사각 머그잔 (핑크·퍼플 도트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 얼굴과 퍼플 도트로 나뉜 사각 머그잔 · 사무실 커피잔 · 2026-12-21 10:40 확인 · 이번 회차 첫 사용",
            "사진 캐릭터 확인 — 담요는 헬로키티 단일(인물 없음) · 물병은 헬로키티와 작은 곰(헬로키티 친구 타이니첨) · 머그잔은 헬로키티 단일. 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 19:30 확인",
        "revision_note": "2026-12-21 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑩ 저널 헤드라인). '키티겨울방' 새 축 — 키티 겨울방 3종(헬로키티 플란넬 낮잠 담요·헬로키티 스텐 보온 물병 핑크 플라워·헬로키티 사각 머그잔 핑크·퍼플 도트). 12/21 13:00(키티크리스마스·키티잠옷)·07:30(키티달력·키티쿠션)·04:00 6편·01:00(키티프리미엄·키티실용템)·12/20(키티신년·키티집콕·키티소지품·키티살림) 등 기존 키워드·구성과 겹치지 않는다.",
        "production_note": "저널 헤드라인(⑩) — 오프화이트(#FAF9F6) 바탕 · 굵은 상하 더블 라인 · 신문 헤드라인형 명사 제목 + 실사 컷 · 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 지면 목차 + 댓글 [키티겨울방] 유도). 상품 컷 제목-상품명 간격을 226 + size*1.32 로 넓혀 자막 겹침 0 확인. 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
