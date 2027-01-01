#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2027-01-01 10:05 '타 채널 일일 소싱' — 신규 반영분.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 현대Hmall 산리오 헬로키티주얼리 잔여 후보(60종, 12-31 등록분·중복·다캐릭터 제외)는 price: "판매처 확인".
- 현대Hmall 프리미엄 콜라보 5종(크록스·컨버스·푸마·로이체·휠라)도 price: "판매처 확인".
- 일본 공식 발표(초합금 헬로키티 2.0)는 공식 표시가(엔화)만 옮긴다.

    python3 tools/apply_0101_sourcing.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2027-01-01"
IMG_VER = "2027010101"

SSG_BRAND_URL = "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"


def base(**kw):
    b = {
        "date": DATE,
        "affiliate_links": {},
        "direct_url": "https://todaykitty.kr/#" + kw["id"],
        "image": f"./assets/items/{kw['id']}.jpg?v={IMG_VER}",
    }
    b.update(kw)
    return b


# ================================================================ JEWELRY (60)
def jewelry(slitm, code, id_, title, kind, material, feature, dm, extra_tags):
    link = f"https://www.hmall.com/md/pda/itemPtc?slitmCd={slitm}"
    kind_root = kind.split()[0]
    mat_tag = "14K골드" if "14K" in material else "실버"
    tags = ["산리오", "헬로키티주얼리", kind_root, mat_tag] + extra_tags + ["프리미엄", "쥬얼리"]
    specs = [
        ["특징", feature],
        ["종류", kind],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", material],
        ["품번", code],
        ["제조국", "중국"],
        ["판매처", "현대Hmall·신세계몰"],
        ["가격", "판매처 확인"],
    ]
    return base(
        id=id_,
        date_label="상시 판매 · 1.1 확인",
        badge="프리미엄 쥬얼리",
        category="패션·언더웨어",
        title=title,
        subtitle=f"프리미엄 {material} {kind} · 현대Hmall·신세계몰",
        imageCredit="산리오 헬로키티주얼리 (쥬얼밸리) / 현대Hmall·신세계몰",
        store="현대Hmall·신세계몰 (온라인)",
        price="판매처 확인",
        icon="💍",
        link=link,
        link_label="현대Hmall 상품 페이지",
        tags=tags,
        sale_method="온라인 판매",
        sale_note=f"현대Hmall·신세계몰 온라인 판매 · 품번 {code}",
        channel_type="online",
        dday={"type": "always"},
        price_table=[],
        channels=[
            {"label": "현대Hmall 상품 페이지", "url": link},
            {"label": "신세계몰 헬로키티 브랜드관", "url": SSG_BRAND_URL},
        ],
        stock_guide={
            "app": "현대Hmall · 신세계몰",
            "steps": [
                f"판매처에서 '헬로키티주얼리' 또는 품번 {code}를 검색",
                feature,
                "상품 페이지에서 재고·가격·배송 일정 확인",
            ],
            "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
        },
        specs=specs,
        note=f"2027-01-01 현대Hmall 모바일 상품 페이지에서 확인했습니다. {title}입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        content_type="sale",
        role="revenue",
        season_themes=["연말 선물"],
        curation_themes=["패션·소품"],
        dm_keyword=dm,
    )


J = [
 # slitm, code, id, title, kind, material, feature, dm, extra_tags
 ("2250637617","HLGN260-1","kr-jewelry-14k-gold-kids-coin-necklace-3types-hlgn260-1-kitty","산리오 헬로키티주얼리 14K골드 키즈 코인 목걸이 3종 택1 HLGN260-1","목걸이 (키즈)","14K 골드","14K 골드 키즈 코인 목걸이 3종 택1","키티260코인목걸이",["키즈","코인"]),
 ("2250637623","HLGN263-P","kr-jewelry-14k-gold-double-round-necklace-hlgn263p-kitty","산리오 헬로키티주얼리 14K골드 더블라운드 목걸이 HLGN263-P","목걸이","14K 골드","14K 골드 더블라운드 목걸이","키티263목걸이",["더블라운드"]),
 ("2250637655","HLGN265-P","kr-jewelry-14k-gold-heart-kitty-necklace-hlgn265p-kitty","산리오 헬로키티주얼리 14K골드 하트키티 목걸이 HLGN265-P","목걸이","14K 골드","14K 골드 하트키티 목걸이","키티265목걸이",["하트","키티"]),
 ("2250637538","HLGN283-P","kr-jewelry-14k-gold-mini-ribbon-necklace-hlgn283p-kitty","산리오 헬로키티주얼리 14K골드 미니리본 목걸이 HLGN283-P","목걸이","14K 골드","14K 골드 미니리본 목걸이","키티283목걸이",["리본"]),
 ("2250637662","HLGE155","kr-jewelry-signature-14k-gold-ring-earrings-hlge155-kitty","산리오 헬로키티주얼리 시그니쳐 14K골드 원터치귀걸이 HLGE155","귀걸이 (원터치)","14K 골드","시그니쳐 14K 골드 원터치 귀걸이","키티155귀걸이",["시그니쳐","원터치귀걸이"]),
 ("2249965711","HLSN340KIDS","kr-jewelry-silver-ball-chain-kids-necklace-hlsn340kids-kitty","산리오 헬로키티주얼리 (각인상품) 실버 볼체인 미아방지 목걸이 HLSN340KIDS","목걸이 (미아방지)","실버","실버 볼체인 미아방지 목걸이 (각인상품)","키티340키즈목걸이",["미아방지","각인","볼체인"]),
 ("2249965195","HLSN356","kr-jewelry-lucky-silver-key-necklace-2types-hlsn356-kitty","산리오 헬로키티주얼리 럭키컬렉션 실버 행운 열쇠 목걸이 2종 택1 HLSN356","목걸이","실버","럭키컬렉션 실버 행운 열쇠 목걸이 2종 택1","키티356목걸이",["럭키","열쇠"]),
 ("2249966045","HLSN032","kr-jewelry-silver-fullstone-necklace-hlsn032-kitty","산리오 헬로키티주얼리 실버 풀스톤 목걸이 HLSN032","목걸이","실버","실버 풀스톤 목걸이","키티032목걸이",["풀스톤"]),
 ("2249966035","HLSN245","kr-jewelry-12zodiac-silver-kids-necklace-hlsn245-kitty","산리오 헬로키티주얼리 (각인상품) 12간지 실버 미아방지 목걸이 12종 택1 HLSN245","목걸이 (미아방지)","실버","12간지 실버 미아방지 목걸이 12종 택1 (각인상품)","키티245목걸이",["미아방지","각인","12간지"]),
 ("2249966049","HLSN385KIDS","kr-jewelry-moving-silver-kids-necklace-hlsn385kids-kitty","산리오 헬로키티주얼리 (각인상품) 무빙컬렉션 실버 미아방지 목걸이 HLSN385KIDS","목걸이 (미아방지)","실버","무빙컬렉션 실버 미아방지 목걸이 (각인상품)","키티385키즈목걸이",["미아방지","각인","무빙"]),
 ("2249965131","HLSN361","kr-jewelry-newheart-silver-heart-necklace-hlsn361-kitty","산리오 헬로키티주얼리 뉴하트컬렉션 실버 하트 목걸이 HLSN361","목걸이","실버","뉴하트컬렉션 실버 하트 목걸이","키티361목걸이",["뉴하트","하트"]),
 ("2249965990","HLSPN410","kr-jewelry-pearl-bead-necklace-hlspn410-kitty","산리오 헬로키티주얼리 진주비드 목걸이 HLSPN410","목걸이","실버 · 진주","진주비드 목걸이","키티410목걸이",["진주","비드"]),
 ("2249965785","HLSE330-W","kr-jewelry-nabi-silver-ring-earrings-white-hlse330w-kitty","산리오 헬로키티주얼리 나비컬렉션 실버 원터치 귀걸이 (화이트) HLSE330-W","귀걸이 (원터치)","실버","나비컬렉션 실버 원터치 귀걸이 (화이트)","키티330화이트귀걸이",["나비","화이트"]),
 ("2249965605","HLSN375Z","kr-jewelry-silver-string-necklace-black-hlsn375z-kitty","산리오 헬로키티주얼리 실버 스트링 목걸이 (블랙) HLSN375Z","목걸이","실버","실버 스트링 목걸이 (블랙)","키티375블랙목걸이",["스트링","블랙"]),
 ("2249965709","HLSN273-P","kr-jewelry-kids-necklace-925-silver-hlsn273p-kitty","산리오 헬로키티주얼리 키즈목걸이 (92.5silver) HLSN273-P","목걸이 (키즈)","실버 (92.5)","키즈목걸이 (92.5silver)","키티273목걸이",["키즈","925실버"]),
 ("2249965192","HLSN272-PW","kr-jewelry-kids-necklace-925-silver-hlsn272pw-kitty","산리오 헬로키티주얼리 키즈목걸이 (92.5silver) HLSN272-PW","목걸이 (키즈)","실버 (92.5)","키즈목걸이 (92.5silver)","키티272목걸이",["키즈","925실버"]),
 ("2249965752","HLSN375P","kr-jewelry-silver-string-necklace-pink-hlsn375p-kitty","산리오 헬로키티주얼리 실버 스트링 목걸이 (핑크) HLSN375P","목걸이","실버","실버 스트링 목걸이 (핑크)","키티375핑크목걸이",["스트링","핑크"]),
 ("2249965142","HLSN346W","kr-jewelry-summermarine-silver-necklace-hlsn346w-kitty","산리오 헬로키티주얼리 썸머마린컬렉션 실버 목걸이 HLSN346W","목걸이","실버","썸머마린컬렉션 실버 목걸이","키티346목걸이",["썸머마린"]),
 ("2249965180","HLSBF351W","kr-jewelry-summermarine-silver-anklet-hlsbf351w-kitty","산리오 헬로키티주얼리 썸머마린컬렉션 실버 발찌 HLSBF351W","발찌","실버","썸머마린컬렉션 실버 발찌","키티351발찌",["썸머마린","발찌"]),
 ("2249965903","HLSR361","kr-jewelry-newheart-silver-heart-ring-hlsr361-kitty","산리오 헬로키티주얼리 뉴하트컬렉션 실버 하트 반지 HLSR361","반지","실버","뉴하트컬렉션 실버 하트 반지","키티361반지",["뉴하트","하트","반지"]),
 ("2249965527","HLSN380","kr-jewelry-silver-yuhwa-necklace-hlsn380-kitty","산리오 헬로키티주얼리 실버 유화 목걸이 HLSN380","목걸이","실버","실버 유화 목걸이","키티380목걸이",["유화"]),
 ("2249965608","HLSN413PZ","kr-jewelry-gemstone-silver-onix-necklace-hlsn413pz-kitty","산리오 헬로키티주얼리 원석컬렉션 실버 오닉스 목걸이 HLSN413PZ","목걸이","실버 · 오닉스","원석컬렉션 실버 오닉스 목걸이","키티413오닉스목걸이",["원석","오닉스"]),
 ("2249965343","HLSN413PG","kr-jewelry-gemstone-silver-malachite-necklace-hlsn413pg-kitty","산리오 헬로키티주얼리 원석컬렉션 실버 말라카이트 목걸이 HLSN413PG","목걸이","실버 · 말라카이트","원석컬렉션 실버 말라카이트 목걸이","키티413말라카이트목걸이",["원석","말라카이트"]),
 ("2249965217","HLSE429","kr-jewelry-silver-yuhwa-ring-earrings-hlse429-kitty","산리오 헬로키티주얼리 실버 유화 원터치 귀걸이 HLSE429","귀걸이 (원터치)","실버","실버 유화 원터치 귀걸이","키티429귀걸이",["유화","원터치귀걸이"]),
 ("2249965972","HLSN413PR","kr-jewelry-gemstone-silver-carnelian-necklace-hlsn413pr-kitty","산리오 헬로키티주얼리 원석컬렉션 실버 커닐리언 목걸이 HLSN413PR","목걸이","실버 · 커넬리언","원석컬렉션 실버 커닐리언 목걸이","키티413커넬리언목걸이",["원석","커넬리언"]),
 ("2249965310","HLSE428P1","kr-jewelry-gemstone-silver-white-shell-ring-earrings-hlse428p1-kitty","산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 원터치 귀걸이 HLSE428P1","귀걸이 (원터치)","실버 · 화이트자개","원석컬렉션 실버 화이트자개 원터치 귀걸이","키티428자개귀걸이",["원석","화이트자개"]),
 ("2249965659","HLSE428P","kr-jewelry-gemstone-silver-white-shell-carnelian-earrings-hlse428p-kitty","산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 커넬리언 귀걸이 HLSE428P","귀걸이","실버 · 화이트자개 · 커넬리언","원석컬렉션 실버 화이트자개 커넬리언 귀걸이","키티428귀걸이",["원석","화이트자개","커넬리언"]),
 ("2249966037","HLSN272W1","kr-jewelry-moving-silver-kids-necklace-hlsn272w1-kitty","산리오 헬로키티주얼리 무빙컬렉션 실버 미아방지 목걸이 HLSN272W1","목걸이 (미아방지)","실버","무빙컬렉션 실버 미아방지 목걸이","키티272키즈목걸이",["미아방지","무빙"]),
 ("2249965655","HLSR379","kr-jewelry-silver-yuhwa-ring-hlsr379-kitty","산리오 헬로키티주얼리 실버 유화 반지 HLSR379","반지","실버","실버 유화 반지","키티379반지",["유화","반지"]),
 ("2249965778","HLSR380","kr-jewelry-silver-yuhwa-ring-hlsr380-kitty","산리오 헬로키티주얼리 실버 유화 반지 HLSR380","반지","실버","실버 유화 반지","키티380반지",["유화","반지"]),
 ("2249965237","HLSR381","kr-jewelry-silver-yuhwa-ring-hlsr381-kitty","산리오 헬로키티주얼리 실버 유화 반지 HLSR381","반지","실버","실버 유화 반지","키티381반지",["유화","반지"]),
 ("2249965570","HLSE360","kr-jewelry-newheart-silver-heart-earrings-hlse360-kitty","산리오 헬로키티주얼리 뉴하트컬렉션 실버 하트 귀걸이 HLSE360","귀걸이","실버","뉴하트컬렉션 실버 하트 귀걸이","키티360귀걸이",["뉴하트","하트"]),
 ("2249965205","HLSN303-P","kr-jewelry-flower-necklace-hlsn303p-kitty","산리오 헬로키티주얼리 플라워컬렉션 목걸이 HLSN303-P","목걸이","실버","플라워컬렉션 목걸이","키티303목걸이",["플라워"]),
 ("2249965695","HLSE294-P","kr-jewelry-heart-ring-earrings-hlse294p-kitty","산리오 헬로키티주얼리 하트컬렉션 원터치 링귀걸이 HLSE294-P","귀걸이 (원터치 링)","실버","하트컬렉션 원터치 링귀걸이","키티294귀걸이",["하트","링귀걸이"]),
 ("2249965145","HLSE325-W","kr-jewelry-wishfulmoon-star-earrings-hlse325w-kitty","산리오 헬로키티주얼리 위시풀문컬렉션 별 귀걸이 HLSE325-W","귀걸이","실버","위시풀문컬렉션 별 귀걸이","키티325귀걸이",["위시풀문","별"]),
 ("2249965719","HLSE292-P","kr-jewelry-heart-earrings-hlse292p-kitty","산리오 헬로키티주얼리 하트컬렉션 귀걸이 HLSE292-P","귀걸이","실버","하트컬렉션 귀걸이","키티292귀걸이",["하트"]),
 ("2249965989","HLSE323-P","kr-jewelry-wishfulmoon-fullmoon-earrings-hlse323p-kitty","산리오 헬로키티주얼리 위시풀문컬렉션 만월 소원 귀걸이 HLSE323-P","귀걸이","실버","위시풀문컬렉션 만월 소원 귀걸이","키티323귀걸이",["위시풀문","만월"]),
 ("2249965199","HLSE328P","kr-jewelry-ribbon-heart-silver-earrings-hlse328p-kitty","산리오 헬로키티주얼리 리본컬렉션 하트 실버 귀걸이 HLSE328P","귀걸이","실버","리본컬렉션 하트 실버 귀걸이","키티328귀걸이",["리본","하트"]),
 ("2249965763","HLSN306-P","kr-jewelry-flower-necklace-hlsn306p-kitty","산리오 헬로키티주얼리 플라워컬렉션 목걸이 HLSN306-P","목걸이","실버","플라워컬렉션 목걸이","키티306목걸이",["플라워"]),
 ("2249965773","HLSE307PG","kr-jewelry-flower-malachite-earrings-hlse307pg-kitty","산리오 헬로키티주얼리 플라워컬렉션 말라카이트 원석 귀걸이 HLSE307PG","귀걸이","실버 · 말라카이트","플라워컬렉션 말라카이트 원석 귀걸이","키티307말라카이트귀걸이",["플라워","말라카이트","원석"]),
 ("2249965243","HLSE352P","kr-jewelry-luckyclover-silver-earrings-hlse352p-kitty","산리오 헬로키티주얼리 럭키클로버컬렉션 실버 귀걸이 HLSE352P","귀걸이","실버","럭키클로버컬렉션 실버 귀걸이","키티352귀걸이",["럭키클로버"]),
 ("2249965123","HLSE315-P","kr-jewelry-pearl-ribbon-point-ring-silver-earrings-hlse315p-kitty","산리오 헬로키티주얼리 진주 리본 포인트 원터치 실버 귀걸이 HLSE315-P","귀걸이 (원터치)","실버 · 진주","진주 리본 포인트 원터치 실버 귀걸이","키티315귀걸이",["진주","리본","원터치귀걸이"]),
 ("2249965133","HLSN329P","kr-jewelry-ribbon-silver-necklace-hlsn329p-kitty","산리오 헬로키티주얼리 리본컬렉션 실버 목걸이 HLSN329P","목걸이","실버","리본컬렉션 실버 목걸이","키티329목걸이",["리본"]),
 ("2249965172","HLSE316-P","kr-jewelry-pearl-ribbon-point-cubic-ring-silver-earrings-hlse316p-kitty","산리오 헬로키티주얼리 진주 리본 포인트 큐빅 원터치 실버 귀걸이 HLSE316-P","귀걸이 (원터치)","실버 · 진주 · 큐빅","진주 리본 포인트 큐빅 원터치 실버 귀걸이","키티316귀걸이",["진주","리본","큐빅","원터치귀걸이"]),
 ("2249965802","HLSE293-P","kr-jewelry-heart-earrings-hlse293p-kitty","산리오 헬로키티주얼리 하트컬렉션 귀걸이 HLSE293-P","귀걸이","실버","하트컬렉션 귀걸이","키티293귀걸이",["하트"]),
 ("2249965712","HLSE324-P","kr-jewelry-wishfulmoon-crescent-earrings-hlse324p-kitty","산리오 헬로키티주얼리 위시풀문컬렉션 초승달 귀걸이 HLSE324-P","귀걸이","실버","위시풀문컬렉션 초승달 귀걸이","키티324귀걸이",["위시풀문","초승달"]),
 ("2249965182","HLSN352P","kr-jewelry-luckyclover-silver-necklace-hlsn352p-kitty","산리오 헬로키티주얼리 럭키클로버컬렉션 실버 목걸이 HLSN352P","목걸이","실버","럭키클로버컬렉션 실버 목걸이","키티352목걸이",["럭키클로버"]),
 ("2249965257","HLSN307PG","kr-jewelry-flower-malachite-necklace-hlsn307pg-kitty","산리오 헬로키티주얼리 플라워컬렉션 말라카이트 원석 목걸이 HLSN307PG","목걸이","실버 · 말라카이트","플라워컬렉션 말라카이트 원석 목걸이","키티307말라카이트목걸이",["플라워","말라카이트","원석"]),
 ("2249965126","HLSN325-W","kr-jewelry-wishfulmoon-star-necklace-hlsn325w-kitty","산리오 헬로키티주얼리 위시풀문컬렉션 별 목걸이 HLSN325-W","목걸이","실버","위시풀문컬렉션 별 목걸이","키티325목걸이",["위시풀문","별"]),
 ("2249965776","HLSN365","kr-jewelry-newheart-silver-heart-necklace-hlsn365-kitty","산리오 헬로키티주얼리 뉴하트컬렉션 실버 하트 목걸이 HLSN365","목걸이","실버","뉴하트컬렉션 실버 하트 목걸이","키티365목걸이",["뉴하트","하트"]),
 ("2249965911","HLSE327P","kr-jewelry-ribbon-silver-earrings-hlse327p-kitty","산리오 헬로키티주얼리 리본컬렉션 실버 귀걸이 HLSE327P","귀걸이","실버","리본컬렉션 실버 귀걸이","키티327귀걸이",["리본"]),
 ("2249965916","HLSN315-P","kr-jewelry-pearl-ribbon-point-silver-necklace-hlsn315p-kitty","산리오 헬로키티주얼리 진주 리본 포인트 실버 목걸이 HLSN315-P","목걸이","실버 · 진주","진주 리본 포인트 실버 목걸이","키티315목걸이",["진주","리본"]),
 ("2249965196","HLSN304-P","kr-jewelry-flower-necklace-hlsn304p-kitty","산리오 헬로키티주얼리 플라워컬렉션 목걸이 HLSN304-P","목걸이","실버","플라워컬렉션 목걸이","키티304목걸이",["플라워"]),
 ("2249965771","HLSN324-P","kr-jewelry-wishfulmoon-crescent-necklace-hlsn324p-kitty","산리오 헬로키티주얼리 위시풀문컬렉션 초승달 목걸이 HLSN324-P","목걸이","실버","위시풀문컬렉션 초승달 목걸이","키티324목걸이",["위시풀문","초승달"]),
 ("2249965751","HLSN327P","kr-jewelry-ribbon-silver-necklace-hlsn327p-kitty","산리오 헬로키티주얼리 리본컬렉션 실버 목걸이 HLSN327P","목걸이","실버","리본컬렉션 실버 목걸이","키티327목걸이",["리본"]),
 ("2249965766","HLSN307-P","kr-jewelry-flower-necklace-hlsn307p-kitty","산리오 헬로키티주얼리 플라워컬렉션 목걸이 HLSN307-P","목걸이","실버","플라워컬렉션 목걸이","키티307목걸이",["플라워"]),
 ("2249965661","HLSN293-P","kr-jewelry-heart-necklace-hlsn293p-kitty","산리오 헬로키티주얼리 하트컬렉션 목걸이 HLSN293-P","목걸이","실버","하트컬렉션 목걸이","키티293목걸이",["하트"]),
 ("2249965120","HLSN179-P","kr-jewelry-signature-silver-necklace-pink-hlsn179p-kitty","산리오 헬로키티주얼리 시그니처 목걸이 (핑크) HLSN179-P","목걸이","실버","시그니처 목걸이 (핑크)","키티179목걸이",["시그니처","핑크"]),
 ("2249966038","HLSN164-W-1","kr-jewelry-signature-silver-necklace-m-hlsn164w1-kitty","산리오 헬로키티주얼리 시그니처 실버 목걸이 (M사이즈) HLSN164-W-1","목걸이 (M사이즈)","실버","시그니처 실버 목걸이 (M사이즈)","키티164목걸이",["시그니처"]),
 ("2249965891","HLSN294-W","kr-jewelry-heart-silver-necklace-white-hlsn294w-kitty","산리오 헬로키티주얼리 하트컬렉션 실버 목걸이 (화이트) HLSN294-W","목걸이","실버","하트컬렉션 실버 목걸이 (화이트)","키티294화이트목걸이",["하트","화이트"]),
]

JEWELRY = [jewelry(*row) for row in J]

# ================================================================ PREMIUM COLLAB (5) + NEWS (1)
def collab(id_, title, subtitle, slitm, kind, brand, dm, tags, icon, category="패션·언더웨어", model="", extra_specs=None):
    link = f"https://www.hmall.com/md/pda/itemPtc?slitmCd={slitm}"
    specs = [
        ["종류", kind],
        ["브랜드", brand],
    ]
    if model:
        specs.append(["모델", model])
    specs += [
        ["판매처", "현대Hmall"],
        ["가격", "판매처 확인"],
    ]
    if extra_specs:
        specs = extra_specs + specs
    return base(
        id=id_,
        date_label="상시 판매 · 1.1 확인",
        badge="프리미엄 콜라보",
        category=category,
        title=title,
        subtitle=subtitle,
        imageCredit=f"{brand} / 현대Hmall",
        store="현대Hmall (온라인)",
        price="판매처 확인",
        icon=icon,
        link=link,
        link_label="현대Hmall 상품 페이지",
        tags=tags,
        sale_method="온라인 판매",
        sale_note="현대Hmall 온라인 판매 · 옵션·재고·배송은 판매처 확인",
        channel_type="online",
        dday={"type": "always"},
        price_table=[],
        channels=[{"label": "현대Hmall 상품 페이지", "url": link}],
        stock_guide={
            "app": "현대Hmall",
            "steps": [
                f"현대Hmall에서 '{title}' 또는 모델명을 검색",
                subtitle,
                "상품 페이지에서 옵션·재고·가격 확인",
            ],
            "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
        },
        specs=specs,
        note=f"2027-01-01 현대Hmall 모바일 상품 페이지에서 확인했습니다. {title}입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        content_type="sale",
        role="revenue",
        season_themes=["신년"],
        curation_themes=["패션·소품"],
        dm_keyword=dm,
    )


COLLAB = [
    collab(
        "kr-crocs-hello-kitty-friends-classic-clog",
        "크록스 × 헬로키티 앤 프렌즈 레이스 클래식 클로그",
        "프리미엄 콜라보 클로그 · 헬로키티 앤 프렌즈 레이스 · 현대Hmall",
        "2258802652", "클로그 (샌들)", "크록스 × 헬로키티 앤 프렌즈",
        "키티크록스",
        ["크록스", "헬로키티", "클로그", "샌들", "레이스", "콜라보", "프리미엄", "신발"],
        "👟", extra_specs=[["특징", "헬로키티 앤 프렌즈 레이스 클래식 클로그"]],
    ),
    collab(
        "kr-converse-hello-kitty-cardigan",
        "컨버스 × 헬로키티 가디건",
        "프리미엄 콜라보 가디건 · 현대Hmall",
        "2259038333", "가디건", "컨버스 × 헬로키티",
        "키티컨버스가디건",
        ["컨버스", "헬로키티", "가디건", "니트", "콜라보", "프리미엄", "의류"],
        "🧥",
    ),
    collab(
        "kr-puma-hello-kitty-mini-hobo-bag",
        "PUMA × HELLO KITTY 미니 호보백",
        "프리미엄 콜라보 미니 호보백 · 현대Hmall",
        "2255594621", "가방 (미니 호보백)", "PUMA × HELLO KITTY",
        "키티호보백",
        ["푸마", "PUMA", "헬로키티", "호보백", "가방", "콜라보", "프리미엄"],
        "👜",
    ),
    collab(
        "kr-roice-hello-kitty-mechanical-keyboard",
        "로이체 산리오 헬로키티 저소음 기계식 키보드 SAN-MEK-E-HK",
        "헬로키티 디자인 저소음 기계식 키보드 · 모델 SAN-MEK-E-HK · 현대Hmall",
        "2258754251", "키보드 (기계식)", "로이체 × 산리오 헬로키티",
        "키티로이체키보드",
        ["로이체", "헬로키티", "키보드", "기계식키보드", "데스크", "테크", "프리미엄"],
        "⌨️", category="굿즈", model="SAN-MEK-E-HK", extra_specs=[["특징", "저소음 기계식 키보드"]],
    ),
    collab(
        "kr-fila-kids-hello-kitty-backpack-set",
        "휠라 키즈 헬로키티 책가방 세트 (FK3BEG1S03X_PIK)",
        "헬로키티 핑크 책가방 세트 · 모델 FK3BEG1S03X_PIK · 현대Hmall",
        "2254782180", "책가방 세트", "휠라 키즈 × 헬로키티",
        "키티책가방",
        ["휠라", "휠라키즈", "헬로키티", "책가방", "가방", "키즈", "프리미엄"],
        "🎒", model="FK3BEG1S03X_PIK",
    ),
]

TAMASHII = base(
    id="jp-tamashii-chogokin-hello-kitty-2-2027",
    date_label="2027.1.30 발매 · D-29",
    badge="일본 현지",
    category="글로벌",
    title="TAMASHII NATIONS 초합금 헬로키티 2.0 (다이캐스트 피규어 · 전고 약 110mm)",
    subtitle="2027.1.30 발매 · 11,000엔(세금 포함) · 빛나고 소리 나는 초합금 헬로키티 2.0 · 전고 약 110mm",
    imageCredit="© 2027 SANRIO CO., LTD. / BANDAI SPIRITS",
    store="TAMASHII NATIONS (반다이 스피리츠) · 일본 일반 점포",
    price="11,000엔 (세금 포함)",
    icon="🤖",
    link="https://tamashiiweb.com/item/15918/",
    link_label="魂ウェブ(TAMASHII NATIONS) 상품 페이지",
    tags=["일본", "헬로키티", "초합금", "TAMASHII NATIONS", "반다이스피리츠", "피규어", "다이캐스트", "프리미엄"],
    sale_method="온·오프라인",
    sale_note="2027-01-30 발매 · 일본 일반 점포 판매 · 예약 2026-08-03부터 · 대상 연령 15세 이상",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-30", "label": "발매"},
    price_table=[
        {"name": "超合金 ハローキティ 2.0", "released": "2027.1.30", "price": "11,000엔", "channel": "TAMASHII NATIONS"},
    ],
    channels=[
        {"label": "魂ウェブ 상품 페이지", "url": "https://tamashiiweb.com/item/15918/"},
        {"label": "TAMASHII NATIONS STORE TOKYO", "url": "https://tamashiiweb.com/store/tokyo/items/detail/15918.html"},
    ],
    stock_guide={
        "app": "TAMASHII NATIONS (魂ウェブ)",
        "steps": [
            "2027-01-30 발매 · 예약은 2026-08-03부터 시작",
            "전고 약 110mm · ABS&다이캐스트 제조 · 전용 대좌 포함",
            "일본 일반 점포 및 TAMASHII NATIONS STORE에서 판매",
        ],
        "tip": "가격은 메이커 희망소매가(세금 포함 엔화)입니다.",
    },
    specs=[
        ["발매", "2027-01-30"],
        ["브랜드", "超合金 / BANDAI SPIRITS (TAMASHII NATIONS)"],
        ["크기", "전고 약 110mm"],
        ["소재", "ABS · 다이캐스트"],
        ["구성", "본체 · 전용 대좌"],
        ["가격", "11,000엔 (세금 포함)"],
        ["대상 연령", "15세 이상"],
    ],
    note="2027-01-01 魂ウェブ(TAMASHII NATIONS 공식) 상품 페이지에서 확인했습니다. 반다이 스피리츠의 초합금 헬로키티 2.0으로, 2027-01-30 발매 예정입니다. 가격은 메이커 희망소매가(11,000엔 세금 포함)입니다.",
    content_type="global",
    role="revenue",
    season_themes=["신년", "연말 선물"],
    curation_themes=["선물·파티"],
    dm_keyword="키티초합금",
)

NEW_ITEMS = JEWELRY + COLLAB + [TAMASHII]


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}
    kws = {it.get("dm_keyword") for it in items if it.get("dm_keyword")}
    seen_kw = set()

    for new in NEW_ITEMS:
        if new["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % new["id"])
        kw = new.get("dm_keyword")
        if kw in kws or kw in seen_kw:
            raise SystemExit("[x] 이미 있는 dm_keyword: %s" % kw)
        img = ROOT / new["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        ids.add(new["id"])
        seen_kw.add(kw)
        kws.add(kw)

    for new in reversed(NEW_ITEMS):
        items.insert(0, new)

    data["updated"] = DATE
    data["notice"] = "가격·재고·행사 기간은 2027-01-01 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
