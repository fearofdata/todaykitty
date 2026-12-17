#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 04:00 회차(Muse 업무 A 통합 첫 실행) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-18-04.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-18"

PIECE_ITEMS = {
    "pack-muse-2026-12-18-keyboard": [
        ("cp-kitty-keyboard", "저소음 키보드 · 쿠팡"),
        ("cp-kitty-wireless-mouse", "무소음 무선 마우스 · 쿠팡"),
        ("cp-sanrio-retro-keyboard-mouse", "레트로 무선 키보드·마우스 세트 · 쿠팡"),
    ],
    "pack-muse-2026-12-18-desk": [
        ("cp-kitty-roomtour-deskmat", "룸투어 데스크 장패드 · 쿠팡"),
        ("cp-kitty-peekaboo-lamp", "빼꼼 탁상 무드등 · 쿠팡"),
        ("cp-kitty-digital-clock", "디지털 탁상시계 · 쿠팡"),
    ],
    "pack-muse-2026-12-18-blanket": [
        ("ohou-kitty-blanket-ribbon", "차렵이불 뉴리본 150×200cm · 오늘의집(나라홈데코)"),
        ("ohou-kitty-blue-duvet-cover", "블루 면100 이불커버 세트 · 오늘의집(하트앤솔)"),
        ("gmarket-kitty-quilt-mini-blanket", "양면 누비 미니 퀼트 · G마켓(리커버)"),
    ],
    "pack-muse-2026-12-18-cushion": [
        ("cp-kitty-chair-cushion", "일체형 의자쿠션 등받이 방석 · 쿠팡"),
        ("cp-siple-kitty-seat-cushion", "사무실 방석(허리 쿠션 일체형) · 쿠팡 · 판매자 변동 있음"),
        ("cp-sanrio-knee-blanket", "극세사 무릎담요 · 쿠팡"),
    ],
    "pack-muse-2026-12-18-wreath": [
        ("seven-wreath-set", "리스인형세트 · 세븐일레븐 매장 한정 · 쿠팡 대체 링크"),
        ("seven-tree-cushion", "트리쿠션세트 · 세븐일레븐 매장 한정 · 쿠팡 대체 링크"),
        ("cp-kitty-christmas-ornament", "크리스마스 인형 장식품(오너먼트) · 쿠팡"),
    ],
    "pack-muse-2026-12-18-party": [
        ("cp-kitty-balloon-party", "링커벌룬 파티세트 · 쿠팡"),
        ("cp-morian-sanrio-doll-bouquet", "인형 꽃다발 · 쿠팡 · 캐릭터 옵션"),
        ("cp-kitty-heart-doll-gift-set", "하트 인형 선물세트 25cm · 쿠팡"),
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
    "pack-muse-2026-12-18-keyboard": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 쿠팡 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 저소음 키보드 — 쿠팡 제휴 링크 · KTT 저소음 블루 축·USB 표기 확인",
            "헬로키티 페이스 무소음 무선 마우스 — 쿠팡 제휴 링크 · 블루투스 무선·무소음 표기 확인",
            "산리오 레트로 무선 키보드 마우스 세트 — 쿠팡 제휴 링크 · 블루 모델(SAN-RMK-C-BL) 확인",
            "키보드 상품명에 무선·유선이 함께 적혀 있어 캡션에서 '옵션에서 연결 방식 확인'을 안내",
        ],
        "source": "쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 04:00 링크 확인",
        "revision_note": "2026-12-18 04:00 회차 신규 제작. 최근 회차·01:00 회차 키워드(키티헤어·키티충전·놀이·여행·키링·홈카페·파우치·뷰티·지갑·피규어·필로우·다꾸·문구·콜라보·식기·폰꾸·방한·욕실·수납·다이어리·텀블러·인형)와 겹치지 않는 '키보드·마우스' 축.",
        "production_note": "표지(0초) 프레임을 먼저 완성하고 사진 레이어에만 캔 번스 — 자막·로고·하단 주소는 고정(--static-overlays). 첫 화면에 todaykitty.kr 배지(--hub-badge)와 '쿠팡 판매' 혜택 밴드, 마지막 컷은 채널 홍보 + 댓글 키워드 유도.",
    },
    "pack-muse-2026-12-18-desk": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 쿠팡 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 룸투어 데스크 장패드 — 쿠팡 제휴 링크 · 핑크 1개 구성",
            "헬로키티 빼꼼 탁상 무드등 — 쿠팡 제휴 링크 · 실리콘 터치·리모컨 표기 확인",
            "산리오 디지털 탁상시계(헬로키티) — 쿠팡 제휴 링크 · 무소음 디지털 표기 확인",
            "같은 날 '키티키보드' 편과 상품이 겹치지 않도록 입력 장치가 아닌 책상 위 소품으로 축을 나눔",
        ],
        "source": "쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 04:00 링크 확인",
        "revision_note": "2026-12-18 04:00 회차 신규 제작. 최근 회차의 책상 수납(펜홀더·서랍·머리끈함·메모꽂이)과 01:00 회차 충전(거치대·케이블)과 겹치지 않는 '책상 위 환경' 축.",
        "production_note": "dynamic_zoom — 후킹 컷은 사진 타일마다 줌인/줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 todaykitty.kr 배지 + '쿠팡 판매' 밴드, 마지막 컷 채널 홍보·댓글 유도.",
    },
    "pack-muse-2026-12-18-blanket": {
        "verified_facts": [
            "세 상품 모두 오늘의집·G마켓 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오캐릭터즈 헬로키티 차렵이불 뉴리본 — 오늘의집 제휴 링크 · 150×200cm(±3cm)·솜 600g 표기 확인",
            "하트앤솔 헬로키티 블루 면100 이불커버 세트 — 오늘의집 큐레이터 제휴 링크 · 면 100% 표기 확인",
            "헬로키티 양면 누비 미니 퀼트이불 — G마켓 제휴 링크 · 양면 누비·낮잠/소파 담요 표기 확인",
            "이불커버는 커버 단품이므로 캡션에서 '안에 넣을 솜 사이즈 확인'을 안내",
        ],
        "source": "오늘의집·G마켓 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 04:00 링크 확인",
        "revision_note": "2026-12-18 04:00 회차 신규 제작. 12-16 겨울방(차렵이불·식빵 플레이트·키캡 무드등) 이후 이불·커버·퀼트를 묶은 '겨울 침대' 축이며, 키티필로우·방한·욕실 키워드와 겹치지 않음.",
        "production_note": "dynamic_zoom — 표지 프레임 우선 완성, 사진 레이어에만 확대. 자막·로고·todaykitty.kr 배지 고정. 첫 화면 '오늘의집·G마켓 제휴 링크' 밴드, 마지막 컷 채널 홍보·댓글 유도.",
    },
    "pack-muse-2026-12-18-cushion": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 쿠팡 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 일체형 의자쿠션 등받이 방석 — 쿠팡 제휴 링크 · 등받이+방석 일체형 표기 확인",
            "씨플 헬로키티 사무실 방석 — 쿠팡 제휴 링크 · 허리 쿠션 일체형·무료배송·상품평 52개(2026-12-15 확인)",
            "씨플 방석은 같은 날에도 판매자가 바뀌어(스텔로라 26,900원 → 회리슈 28,900원) 금액 대신 '판매자·금액 확인' 안내만 넣음",
            "산리오 헬로키티 무릎담요 — 쿠팡 제휴 링크 · 극세사·사무실/캠핑용 표기 확인",
        ],
        "source": "쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 04:00 링크 확인",
        "revision_note": "2026-12-18 04:00 회차 신규 제작. 같은 날 '키티이불' 편과 달리 앉는 자리(의자·허리·무릎)로 축을 나눴고, 방한·욕실·수납 키워드와 겹치지 않는 '방석' 축.",
        "production_note": "classic — 표지 프레임을 완전히 그린 뒤 사진만 느리게 당김. 자막·로고·todaykitty.kr 배지 고정, 첫 화면 '쿠팡 판매' 밴드, 마지막 컷 채널 홍보·댓글 유도.",
    },
    "pack-muse-2026-12-18-wreath": {
        "verified_facts": [
            "세븐일레븐 크리스마스 기획 4종 중 리스인형세트·트리쿠션세트는 2026-12-09 공개된 전국 매장 한정 상품(점포별 입고 수량 상이)",
            "리스인형세트 구성 — 리스 + 헬로키티 인형(자석 탈부착) + 스낵",
            "트리쿠션세트 — 트리 모양 쿠션(빨간 리본 포함) · 높이 40cm 안팎",
            "헬로키티 크리스마스 인형 장식품 가방걸이 — 쿠팡 제휴 링크 · 트리 장식/가방걸이 겸용 표기 확인",
            "매장 한정 두 상품은 쿠팡 대체 상품 직링크를 함께 안내(오프라인 단독 유입 베이트로 두지 않음)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
        ],
        "source": "세븐일레븐 공개 보도·상품 정보와 쿠팡 상품 페이지에서 확보한 제휴 링크·실물 사진 · 2026-12-18 04:00 확인",
        "revision_note": "2026-12-18 04:00 회차 신규 제작. 12-16 크리스마스 인형 편(오너먼트·꽃다발·만두쿠션·하트 인형)과 달리 리스·트리쿠션을 앞세운 '현관·트리 장식' 축이며, 리스·트리쿠션은 이 채널에서 처음 다룸.",
        "production_note": "classic — 표지 프레임 우선 완성, 사진 레이어만 확대. 첫 화면 '세븐일레븐 매장 한정 · 쿠팡 대체 링크' 2줄 밴드 + todaykitty.kr 배지, 마지막 컷 채널 홍보·댓글 유도.",
    },
    "pack-muse-2026-12-18-party": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 쿠팡 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 풍선 링커벌룬 파티세트 — 쿠팡 제휴 링크 · 숫자 풍선은 없는 구성(이벤트홀릭)",
            "모리앤 산리오 인형 꽃다발(헬로키티) — 쿠팡 제휴 링크 · 인형 꽃다발 1개·캐릭터 옵션",
            "산리오 하트 인형 선물세트 — 쿠팡 제휴 링크 · 25cm 정품 중형 인형 + 선물봉투 + 보관함 구성",
            "같은 날 '키티리스' 편(장식)과 달리 파티·선물 축으로 나눠 상품이 겹치지 않게 함",
        ],
        "source": "쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 04:00 링크 확인",
        "revision_note": "2026-12-18 04:00 회차 신규 제작. 연말 모임·선물 교환 수요를 겨냥한 '파티·선물' 축이며, 콜라보·인형·키링 키워드와 겹치지 않는 '키티파티' 키워드를 씀.",
        "production_note": "dynamic_zoom — 표지 프레임 우선 완성 후 사진 레이어만 확대·패닝. 자막·로고·todaykitty.kr 배지 고정, 첫 화면 '쿠팡 판매' 밴드, 마지막 컷 채널 홍보·댓글 유도.",
    },
}


def main() -> int:
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    items = {i["id"]: i for i in json.loads(DATA.read_text(encoding="utf-8"))["items"]}
    OUT.mkdir(parents=True, exist_ok=True)

    for piece in pack["pieces"]:
        pid = piece["id"]
        (OUT / (pid + ".caption.txt")).write_text(piece["caption"] + "\n\n" +
                                                  piece["caption_hashtags"] + "\n", encoding="utf-8")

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
