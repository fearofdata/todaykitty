#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 04:00 회차(하루 3토픽·토픽별 2편 = 6편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-20-04.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-20"

PIECE_ITEMS = {
    "pack-1220-04-gift": [
        ("cshop-stationery-letter-set-kitty", "헬로키티 편지지 세트 G · 손편지·카드 · 네이버(크리에이터샵)"),
        ("cp-kitty-heart-doll-gift-set", "하트 인형 선물세트 (25cm·선물봉투+보관함) · 쿠팡"),
        ("cshop-doll-sound-blush-kitty", "볼빨간 헬로키티 사운드 인형 · 네이버(크리에이터샵)"),
    ],
    "pack-1220-04-house": [
        ("cshop-mug-face-240-red", "헬로키티 얼굴머그컵 240ml (레드) · 네이버(크리에이터샵)"),
        ("cshop-towel-bath-60x120-kitty", "헬로키티 바스타월 60x120cm · 네이버(크리에이터샵)"),
        ("cp-kitty-hinoki-diffuser", "플르부아 헬로키티 히노끼 레더 디퓨저 200ml · 쿠팡"),
    ],
    "pack-1220-04-reading": [
        ("cshop-clip-book-kitty", "헬로키티 클립 북클립 · 네이버(크리에이터샵)"),
        ("cp-sanrio-knee-blanket", "헬로키티 무릎담요 (극세사) · 쿠팡"),
        ("cshop-mug-ceramic-kitty", "헬로키티 도자기 머그잔 · 네이버(크리에이터샵)"),
    ],
    "pack-1220-04-study": [
        ("cp-kitty-pen-holder", "헬로키티 꽂이함 펜홀더 (화이트) · 쿠팡"),
        ("cp-kitty-memo-holder", "키티 메모꽂이 데스크 소품 · 쿠팡"),
        ("cshop-stationery-supply-set-kitty", "헬로 키티 문구 학용품 선물 세트 (필통·볼펜·칫솔) · 네이버(크리에이터샵)"),
    ],
    "pack-1220-04-outing": [
        ("cp-kitty-wool-muffler", "헬로키티 울 양모 목도리 · 쿠팡"),
        ("cshop-tumbler-straw-700-kitty", "헬로키티 빨대 텀블러 700ml (컵브러시·DIY 스티커 포함) · 네이버(크리에이터샵)"),
        ("cshop-bag-mini-strap-ready", "헬로키티 미니 스트랩 레디백 · 네이버(크리에이터샵)"),
    ],
    "pack-1220-04-care": [
        ("cp-atess-hand-cream-3", "아텍스 헬로키티 핸드크림 3개 (체리블러쉬향 50ml) · 쿠팡"),
        ("cp-atess-sanrio-lipcare", "아텍스 립케어 헬로키티 (4.5g × 2개) · 쿠팡"),
        ("cp-kitty-hand-towel-4", "헬로키티 핸드타월 4장 세트 · 쿠팡"),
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
    "pack-1220-04-gift": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(이전 회차에서 확인한 제휴 링크 그대로)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 편지지 세트 G — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 손편지·카드용 편지지 세트",
            "산리오 하트 인형 선물세트 (헬로키티) — 쿠팡파트너스 제휴 링크 · 25cm·선물봉투+액세서리 보관함 포함",
            "산리오 볼빨간 헬로키티 사운드 인형 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 멜로디 사운드 인형",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 04:00 확인",
        "revision_note": "2026-12-20 04:00 회차 신규 제작. '연말 선물' 토픽 첫 편 — 편지지 세트·하트 인형 선물세트·볼빨간 사운드 인형. 새 키워드 키티선물로 묶었으며 12/18~12/19 릴스 팩과 구성·키워드·훅이 겹치지 않는다. 같은 토픽 다음 편(키티집들이)과 상품 겹침 없음.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '연말 선물' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티선물] 유도.",
    },
    "pack-1220-04-house": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(이전 회차에서 확인한 제휴 링크 그대로)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 얼굴머그컵 240ml (레드) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 240ml 머그컵",
            "헬로키티 바스타월 60x120cm — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 목욕 수건 60x120cm",
            "플르부아 헬로키티 히노끼 레더 디퓨저 200ml — 쿠팡파트너스 제휴 링크 · 공식 판매처 표기 · 200ml",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 04:00 확인",
        "revision_note": "2026-12-20 04:00 회차 신규 제작. '연말 선물' 토픽 둘째 편 — 집들이 선물로 묶은 얼굴머그컵·바스타월·히노끼 디퓨저. 새 키워드 키티집들이. 같은 토픽 앞 편(키티선물)과 상품 겹침 없음.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 '집들이 선물' 칩과 '네이버·쿠팡 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티집들이] 유도.",
    },
    "pack-1220-04-reading": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(이전 회차에서 확인한 제휴 링크 그대로)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 클립 북클립 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 클립 집게 북클립",
            "산리오 헬로키티 무릎담요 — 쿠팡파트너스 제휴 링크 · 극세사 블랭킷 무릎담요(사무실·캠핑용 표기)",
            "헬로키티 도자기 머그잔 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 세라믹 머그잔",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 04:00 확인",
        "revision_note": "2026-12-20 04:00 회차 신규 제작. '겨울 책상·공부방' 토픽 첫 편 — 겨울 독서용 북클립·무릎담요·도자기 머그잔. 새 키워드 키티독서. 같은 토픽 다음 편(키티공부방)과 상품 겹침 없음.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정. 첫 화면 '겨울밤 독서' 칩과 '네이버·쿠팡 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티독서] 유도.",
    },
    "pack-1220-04-study": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(이전 회차에서 확인한 제휴 링크 그대로)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 꽂이함 펜홀더 — 쿠팡파트너스 제휴 링크 · 화이트 다용도 꽂이형(브러쉬홀더 겸용 표기)",
            "키티 메모꽂이 데스크 소품 — 쿠팡파트너스 제휴 링크 · 하트 모양 집게 메모꽂이",
            "헬로 키티 문구 학용품 선물 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 필통·볼펜·칫솔 구성",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(메모꽂이 사진의 흰 토끼 인형은 소품이며 산리오 캐릭터가 아님)",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 04:00 확인",
        "revision_note": "2026-12-20 04:00 회차 신규 제작. '겨울 책상·공부방' 토픽 둘째 편 — 펜홀더·메모꽂이·학용품 선물 세트. 새 키워드 키티공부방. 같은 토픽 앞 편(키티독서)과 상품 겹침 없음.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 '공부방 문구' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티공부방] 유도.",
    },
    "pack-1220-04-outing": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(이전 회차에서 확인한 제휴 링크 그대로)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 울 양모 목도리 — 쿠팡파트너스 제휴 링크 · 울 양모 목도리",
            "헬로키티 빨대 텀블러 700ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 12.19 신규 등록 · 컵브러시·DIY 스티커 포함 표기 · 700ml 빨대형 보온 텀블러",
            "헬로키티 미니 스트랩 레디백 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 기내용 미니 레디백",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 04:00 확인",
        "revision_note": "2026-12-20 04:00 회차 신규 제작. '겨울 외출·보온' 토픽 첫 편 — 울 양모 목도리·빨대 텀블러 700ml(12.19 등록 후 첫 사용)·미니 스트랩 레디백. 새 키워드 키티외출. 같은 토픽 다음 편(키티보습)과 상품 겹침 없음.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정. 첫 화면 '겨울 외출' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티외출] 유도.",
    },
    "pack-1220-04-care": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(이전 회차에서 확인한 제휴 링크 그대로)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "아텍스 헬로키티 핸드크림 3개 — 쿠팡파트너스 제휴 링크 · 체리블러쉬향 50ml × 3개",
            "아텍스 산리오캐릭터즈 립케어 헬로키티 — 쿠팡파트너스 제휴 링크 · 4.5g × 2개",
            "헬로키티 핸드타월 4장 세트 — 쿠팡파트너스 제휴 링크 · 극세사 핸드타월 4장 세트",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 04:00 확인",
        "revision_note": "2026-12-20 04:00 회차 신규 제작. '겨울 외출·보온' 토픽 둘째 편 — 핸드크림·립케어·핸드타월을 '손·입 보습'으로 묶은 새 키워드 키티보습. 12/19 07:30 키티겨울 편(목도리·핸드크림·립케어)과 구성이 다르며 같은 토픽 앞 편(키티외출)과 상품 겹침 없음.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 '핸드·립 케어' 칩과 '쿠팡 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티보습] 유도.",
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
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": cuts,
            "video": "%s.mp4 · 1080x1920 · 30fps · 12.0초(2.4초 × %d컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                     % (pid, cuts, pid),
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_template"],
            "price_note": "2026-12-18 원칙에 따라 가격 미기재 — 판매처에서 확인",
            "products": prods,
            "verified_facts": extra["verified_facts"],
            "source": extra["source"],
            "revision_note": extra["revision_note"],
            "production_note": extra["production_note"],
        }
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
