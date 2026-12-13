#!/usr/bin/env python3
"""무료 배포용 PDF 가이드 생성 — '12월~2027 키티 발매·팝업 캘린더 & 위시리스트'

- 원천: data.json (SSOT). 가격·판매처·기간은 data.json 값을 그대로 쓰고 새로 지어내지 않는다.
- 산출: files/todaykitty-guide-2026-2027.pdf (A4 3쪽) + 미리보기 PNG
- 렌더: Playwright(Chromium) HTML → PDF. 한글 폰트 Pretendard(웹폰트 파일 로컬 사용, 없으면 CDN).

사용법: python3 tools/build_free_guide_pdf.py [--png-dir DIR]
"""
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data.json"
OUT_PDF = ROOT / "files" / "todaykitty-guide-2026-2027.pdf"
HTML_OUT = Path(os.environ.get("TMPDIR", "/tmp")) / "kitty-free-guide-render.html"  # 저장소에 남기지 않는 렌더용 HTML
FONT_DIR = Path(os.environ.get("KITTY_FONT_DIR", "/workspace/assets/fonts/pretendard"))
# Chromium 실행에 필요한 시스템 라이브러리가 기본 경로에 없을 때 쓰는 대체 경로
LIB_DIRS = [
    os.environ.get("KITTY_CHROMIUM_LIBS", ""),
    "/workspace/tmp_work/_render/libroot/usr/lib/x86_64-linux-gnu",
    "/workspace/.tmp/libs/usr/lib/x86_64-linux-gnu",
]

SITE = "https://todaykitty.kr"
PDF_URL = f"{SITE}/files/todaykitty-guide-2026-2027.pdf"

# ─────────────────────────────── 원천 데이터 ───────────────────────────────
data = json.loads(DATA.read_text(encoding="utf-8"))
ITEMS = {it["id"]: it for it in data["items"]}
TODAY = date.fromisoformat(data["updated"])  # 기준일은 data.json updated를 따른다
TODAY_LABEL = f"{TODAY.year}.{TODAY.month}.{TODAY.day}"


def pick(item_id):
    it = ITEMS[item_id]
    return {
        "id": item_id,
        "title": it["title"],
        "price": it.get("price") or "",
        "store": it.get("store") or "",
        "date_label": it.get("date_label") or "",
        "sale_note": it.get("sale_note") or "",
        "sale_method": it.get("sale_method") or "",
        "stock": it.get("stock_guide") or {},
        "specs": dict(it.get("specs") or []),
        "dday": it.get("dday") or {},
    }


def dday(target: str) -> int:
    y, m, d = (int(x) for x in target.split("-"))
    return (date(y, m, d) - TODAY).days


def lm(iso):  # 2026-12-18 -> 12.18
    y, m, d = iso.split("-")
    return f"{int(m)}.{int(d)}"


WEEKDAY = ["월", "화", "수", "목", "금", "토", "일"]

# 12월 남은 일정 (D-day 표) — data.json 항목에서 뽑아 쓴다
DDAY_ROWS = [
    dict(item=pick("global-9090girl-kitty-2nd"), date="2026-12-18", when="온라인 12.18 21:00 · 매장 12.19",
         place="YZ STORE · 9090 매장", note="2,300~15,900엔 · 일본 현지 판매(국내 발매 미공지)"),
    dict(item=pick("seven-diary"), date="2026-12-23", when="2차 재입고 · 입고 시각 미공지",
         place="세븐일레븐 전국 매장", note="9,900원 · 1차 6만 개 완판"),
    dict(item=pick("popup-sanrio-question-shop"), date="2026-12-27", when="마지막 날 · 10:30~20:30",
         place="용산 아이파크몰 6F 리빙파크", note="주말·공휴일 네이버 사전예약"),
    dict(item=pick("popup-verish-hello-kitty"), date="2026-12-31", when="마지막 날 · 매일 11:00~22:00",
         place="베리시 성수 플래그십 서연무장", note="예약 없이 현장 방문"),
    dict(item=pick("sb-dante-tumbler"), date="2026-12-31", when="판매 종료 · 1인 1개",
         place="스타벅스 앱·전국 매장", note="53,000원 · 11.19~12.31 프로모션"),
    dict(item=pick("global-ojaga-leather"), date="2027-02-01", when="2027년 2월 순차 발송",
         place="히키다시 스토어(예약)", note="4,950엔~ · 12.10 예약 시작"),
]

# 12월 달력 칩 (2026-12)
# 지난 일정(회색 칩) — 12월 초에 이미 열린 발매·팝업
PAST_CHIPS = {
    "2026-12-01": ["베리시 팝업 시작"],
    "2026-12-02": ["스타벅스 2차 MD"],
    "2026-12-08": ["CASETiFY Y2K"],
    "2026-12-09": ["세븐일레븐 4종"],
    "2026-12-10": ["mezzo piano 2차"],
    "2026-12-11": ["Urban Soph."],
    "2026-12-12": ["아베일 신작"],
}

CAL_CHIPS = {
    "2026-12-18": ["9090 2차", "21:00 온라인"],
    "2026-12-19": ["9090 매장"],
    "2026-12-23": ["다이어리 2차"],
    "2026-12-27": ["물음표 상점 종료"],
    "2026-12-31": ["베리시 팝업 종료", "스타벅스 종료"],
}

# 위시리스트: (구간, item_id, 메모)
WISH = [
    ("1만 원 이하", "seven-diary", "12.23 2차 재입고 · 점포별 배정"),
    ("1만 원 이하", "daiso-pocket-keyholder", "품번 363033048~50"),
    ("1만 원 이하", "daiso-kitty-face-pouch", "품번 1035681"),
    ("1만 원 이하", "gs25-tmoney-sanrio-card", "점포별 입고 상이"),
    ("1만 원 이하", "oy-pleuvoir-sanitizer", "헬로키티 패키지"),
    ("1만 원 이하", "oy-kai-nail-clipper", "소형"),
    ("1만~3만 원", "seven-keyring-set", "산타·눈사람 2종"),
    ("1만~3만 원", "seven-tiramisu", "냉장 디저트 · 당일 입고"),
    ("1만~3만 원", "cm29-kentroyal-toothpaste", "단독 · 배송 4,000원"),
    ("1만~3만 원", "oy-daleaf-fixer-hello-kitty", "올리브영 한정판"),
    ("1만~3만 원", "oy-esnature-toner", "12.31까지 기획전"),
    ("3만 원 이상", "sb-dante-tumbler", "12.31 종료 · 1인 1개"),
    ("3만 원 이상", "seven-wreath-set", "리스+인형+스낵"),
    ("3만 원 이상", "seven-tree-cushion", "40cm 안팎"),
    ("3만 원 이상", "verish-hk-bralette", "핑크·그레이"),
    ("3만 원 이상", "verish-hk-pajama-set", "차콜·핑크 · 팝업 우선"),
]

STORE_CARDS = [
    ("올리브영", "oy-esnature-toner", [
        "앱에서 상품명 검색 → 상품 페이지 '매장 재고'에서 가까운 매장 확인",
        "'오늘드림' 가능 매장이면 당일 수령",
        "기획 구성이 품절되면 단품만 남으니 구성품을 먼저 확인",
    ]),
    ("GS25", "gs25-tmoney-sanrio-card", [
        "우리동네GS 앱에서 '산리오 카드' 검색 → 점포별 재고·입고일 확인",
        "방문 전 매장에 수량 문의",
        "교통카드는 충전 전 상태로 판매, 점포 입고 수량이 적음",
    ]),
    ("스타벅스", "sb-dante-tumbler", [
        "앱 → 온라인 스토어 → 텀블러 카테고리에서 품목 검색",
        "'MD 미판매 매장' 목록을 먼저 확인",
        "매장별 재고는 공개되지 않아 오픈 시간에 맞춰 방문 (1인 1개)",
    ]),
    ("29CM", "cm29-kentroyal-toothpaste", [
        "앱에서 상품명·상품번호 검색, 옵션별 가격이 다르니 옵션 먼저 선택",
        "리미티드 오더라 기간이 끝나면 판매 종료",
        "배송비 4,000원 · 15,000원 이상 무료",
    ]),
    ("KREAM · 베리시 자사몰", "verish-hk-bralette", [
        "품절 표시 상품은 재입고 알림을 걸어 두고 팝업 재고를 함께 확인",
        "4만 원 이상 배송비 무료, 그 아래는 3,000원",
        "실물·사이즈는 성수 팝업에서 확인하는 편이 빠름",
    ]),
    ("베리시 성수 팝업", "popup-verish-hello-kitty", [
        "서연무장점 단독 · 매일 11:00~22:00 · 예약 없이 현장 방문",
        "6만 원 이상 구매 시 프리미엄 패키징 + 럭키 운세 카드",
        "KREAM에서 품절된 파우치·파자마·타월 로브는 매장 재고를 직접 확인",
    ]),
]

# ─────────────────────────────── HTML 조각 ───────────────────────────────
BOW = """<svg class="bow" viewBox="0 0 48 32" fill="none" aria-hidden="true">
<path d="M24 16c-4-5-9-8-13-8-4 0-6 3-6 8s2 8 6 8c4 0 9-3 13-8Z" stroke="currentColor" stroke-width="1.6"/>
<path d="M24 16c4-5 9-8 13-8 4 0 6 3 6 8s-2 8-6 8c-4 0-9-3-13-8Z" stroke="currentColor" stroke-width="1.6"/>
<circle cx="24" cy="16" r="3.2" stroke="currentColor" stroke-width="1.6"/>
<path d="M21.5 19.5 17 30M26.5 19.5 31 30" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
</svg>"""


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def font_face():
    faces = []
    if FONT_DIR.exists():
        for name, weight in [("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700)]:
            f = FONT_DIR / f"Pretendard-{name}.woff2"
            if f.exists():
                faces.append(
                    f'@font-face{{font-family:Pretendard;font-weight:{weight};font-style:normal;'
                    f'src:url("file://{f}") format("woff2");font-display:block}}'
                )
    link = "" if faces else (
        '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">'
    )
    return link, "\n".join(faces)


def head():
    link, faces = font_face()
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>12월~2027 키티 발매·팝업 캘린더 &amp; 위시리스트 — 오늘의키티</title>
{link}
<style>
{faces}
:root{{--ink:#16151A;--ink2:#33323B;--sub:#6C6A77;--muted:#9B99A5;--line:#EFEFF2;--line2:#E3E3E9;
--rose:#E6004C;--soft:#FFF2F6;--roseline:#FFD3E1;--cream:#FFF7FA}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#fff;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font-family:"Pretendard",-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;
letter-spacing:-0.01em;line-height:1.5;text-rendering:geometricPrecision}}
@page{{size:A4;margin:0}}
.page{{width:210mm;height:297mm;padding:12mm 15mm 10mm;position:relative;overflow:hidden;
display:flex;flex-direction:column;page-break-after:always;background:#fff}}
.page:last-child{{page-break-after:auto}}
p,td,th,li,div{{word-break:keep-all}}

.top{{display:flex;align-items:flex-end;justify-content:space-between;padding-bottom:2.8mm;
border-bottom:.45mm solid var(--ink)}}
.brand{{font-size:15px;font-weight:700;letter-spacing:-.03em}}
.brand small{{font-size:8.5px;font-weight:500;color:var(--muted);letter-spacing:.14em;margin-left:2.4mm}}
.topmeta{{font-size:8.5px;color:var(--sub);letter-spacing:.02em;text-align:right;line-height:1.45}}
.eyebrow{{margin-top:6.4mm;font-size:9px;font-weight:600;color:var(--rose);letter-spacing:.13em}}
h1{{margin-top:2.2mm;font-size:26px;line-height:1.22;font-weight:700;letter-spacing:-.035em}}
.deck{{margin-top:2.6mm;font-size:11px;line-height:1.58;color:var(--sub);max-width:158mm}}
.deck b{{color:var(--ink2);font-weight:600}}
.rule{{height:.3mm;background:var(--line);margin-top:4.8mm}}

.sec{{display:flex;align-items:baseline;justify-content:space-between;margin:5.2mm 0 2.2mm}}
.sec h2{{font-size:11.5px;font-weight:700;letter-spacing:-.02em}}
.sec h2 i{{font-style:normal;color:var(--rose);margin-right:1.6mm}}
.sec span{{font-size:8.5px;color:var(--muted)}}

/* 달력 */
.cal{{border-top:.35mm solid var(--line2);border-left:.35mm solid var(--line2)}}
.cal-head,.cal-row{{display:grid;grid-template-columns:repeat(7,1fr)}}
.cal-head div{{font-size:8px;color:var(--sub);font-weight:600;text-align:center;padding:1.6mm 0;
background:#FAFAFB;border-right:.35mm solid var(--line2);border-bottom:.35mm solid var(--line2);letter-spacing:.04em}}
.cal-head div:last-child,.cal-cell:last-child{{border-right:.35mm solid var(--line2)}}
.cal-cell{{min-height:14.6mm;border-right:.35mm solid var(--line2);border-bottom:.35mm solid var(--line2);
padding:1.2mm 1.5mm;position:relative}}
.cal-cell .n{{font-size:9px;font-weight:600;color:var(--ink2)}}
.cal-cell.sun .n{{color:#D2325A}}
.cal-cell.off .n{{color:var(--muted);font-weight:400}}
.cal-cell.today{{background:var(--cream);box-shadow:inset 0 0 0 .5mm var(--roseline)}}
.cal-cell.today .n{{color:var(--rose)}}
.chip{{display:block;margin-top:.8mm;font-size:6.9px;line-height:1.25;font-weight:600;color:#A8003A;
background:var(--soft);border-radius:.8mm;padding:.55mm 1mm;letter-spacing:-.02em}}
.chip.gray{{color:var(--sub);background:#F4F4F6;font-weight:500}}
.chip .d{{color:var(--rose)}}

/* D-day 표 */
table{{width:100%;border-collapse:collapse;table-layout:fixed}}
.dd th{{font-size:8px;color:var(--sub);font-weight:600;text-align:left;padding:1.3mm 1.5mm;
border-bottom:.4mm solid var(--ink);letter-spacing:.02em}}
.dd td{{font-size:9px;padding:2mm 1.5mm;border-bottom:.3mm solid var(--line);vertical-align:top}}
.dd td.date{{font-weight:700;white-space:nowrap}}
.dd td.date span{{display:block;font-size:7.5px;font-weight:500;color:var(--muted)}}
.dd td.dday{{white-space:nowrap;font-weight:700;color:var(--rose);font-size:9px}}
.dd td.dday.later{{color:var(--sub)}}
.dd td.title{{font-weight:600;letter-spacing:-.02em}}
.dd td.title em{{display:block;font-style:normal;font-weight:400;color:var(--sub);font-size:8.4px;margin-top:.2mm}}
.dd td.meta{{font-size:8.4px;color:var(--ink2);line-height:1.45}}
.dd td.meta span{{display:block;color:var(--sub);font-size:8px}}

/* 2027 박스 */
.box2027{{margin-top:3.8mm;border:.35mm solid var(--roseline);background:var(--cream);
border-radius:1.6mm;padding:3.6mm 3.8mm;display:flex;gap:4mm;align-items:flex-start}}
.box2027 .k{{font-size:8px;font-weight:700;color:var(--rose);letter-spacing:.1em;white-space:nowrap;padding-top:.6mm}}
.box2027 .v{{font-size:9.4px;line-height:1.55;color:var(--ink2)}}
.box2027 .v b{{font-weight:700;color:var(--ink)}}
.box2027 .v span{{display:block;font-size:8.4px;color:var(--sub);margin-top:.8mm}}

/* 위시리스트 */
.wish th{{font-size:8px;font-weight:600;color:var(--sub);padding:1.5mm 1.6mm;text-align:left;
border-bottom:.4mm solid var(--ink)}}
.wish th.r,.wish td.r{{text-align:right}}
.wish tr.grp td{{background:#FAFAFB;font-size:7.9px;font-weight:700;color:var(--ink2);padding:1.25mm 1.5mm;
border-bottom:.3mm solid var(--line2);letter-spacing:.01em}}
.wish tr.grp td b{{color:var(--rose);font-weight:700;margin-left:1.4mm}}
.wish td{{font-size:9px;padding:1.24mm 1.5mm;border-bottom:.3mm solid var(--line);vertical-align:middle}}
.wish td.ck{{width:7mm}}
.ckb{{width:3.4mm;height:3.4mm;border:.35mm solid var(--line2);border-radius:.6mm;display:block}}
.wish td.name{{font-weight:600;letter-spacing:-.02em}}
.wish td.price{{font-weight:700;white-space:nowrap}}
.wish td.where{{font-size:8.2px;color:var(--sub);line-height:1.45}}
.wish td.where b{{color:var(--ink2);font-weight:600;font-size:8.6px;margin-right:1mm}}

/* 예산 플래너 */
.budget{{margin-top:4mm;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}}
.bcell{{border:.35mm solid var(--line2);border-radius:1.6mm;padding:2.7mm 3.2mm 3mm}}
.bcell .lb{{font-size:8px;color:var(--sub);font-weight:600}}
.bcell .line{{margin-top:3.4mm;border-bottom:.35mm dotted var(--line2);height:5.6mm;font-size:10px;
font-weight:600;color:var(--ink2);display:flex;align-items:flex-end;padding-bottom:.8mm}}
.bcell .line i{{font-style:normal;font-size:8.4px;color:var(--muted);font-weight:500;margin-left:1mm}}
.bnote{{margin-top:2.2mm;font-size:8.3px;color:var(--sub);line-height:1.5}}
.bnote b{{color:var(--ink2);font-weight:600}}

/* 팁 */
.tips{{margin-top:3.6mm;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}}
.tip{{border-top:.6mm solid var(--ink);padding-top:2.4mm}}
.tip .h{{font-size:9.6px;font-weight:700;letter-spacing:-.02em;display:flex;align-items:center;gap:1.4mm}}
.tip .h svg{{width:8mm;height:5.4mm;color:var(--rose)}}
.tip p{{margin-top:1.6mm;font-size:8.1px;line-height:1.5;color:var(--sub)}}
.tip p b{{color:var(--ink2);font-weight:600}}

/* 판매처 카드 */
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:3.2mm 4mm;margin-top:1mm}}
.card{{border:.35mm solid var(--line);border-radius:1.6mm;padding:4.4mm 4mm 4.6mm}}
.card .h{{display:flex;align-items:baseline;justify-content:space-between;padding-bottom:1.8mm;
border-bottom:.3mm solid var(--line)}}
.card .h b{{font-size:10px;font-weight:700;letter-spacing:-.02em}}
.card .h span{{font-size:7.6px;color:var(--muted)}}
.card ul{{margin-top:2.6mm;list-style:none}}
.card ul li:last-child{{margin-bottom:0}}
.card li{{font-size:8.4px;line-height:1.6;color:var(--sub);padding-left:3.2mm;position:relative;margin-bottom:2.1mm}}
.card li:before{{content:"";position:absolute;left:0;top:1.35mm;width:1.4mm;height:1.4mm;
border-radius:50%;background:var(--roseline)}}

/* 마감 */
.deadline{{margin-top:0;border-top:.6mm solid var(--ink);padding-top:2.6mm}}
.deadline .row{{display:flex;gap:3mm;align-items:baseline;padding:3.2mm 0;border-bottom:.3mm solid var(--line)}}
.deadline .d{{font-size:9px;font-weight:700;color:var(--rose);white-space:nowrap;width:24mm;letter-spacing:-.01em}}
.deadline .t{{font-size:9.2px;color:var(--ink2);font-weight:600}}
.deadline .s{{font-size:8.2px;color:var(--sub);margin-left:auto;text-align:right}}

/* CTA */
.cta{{margin-top:auto;border-radius:2mm;background:var(--soft);padding:5mm 5.2mm;display:grid;
grid-template-columns:1.15fr 1fr;gap:5mm}}
.cta h3{{font-size:12.5px;font-weight:700;letter-spacing:-.03em;line-height:1.35}}
.cta h3 span{{color:var(--rose)}}
.cta p{{font-size:8.6px;color:var(--sub);line-height:1.55;margin-top:1.8mm}}
.cta .links{{font-size:8.2px;line-height:2.0;color:var(--ink2)}}
.cta .links div{{display:grid;grid-template-columns:14mm 1fr;gap:1.4mm;white-space:nowrap}}
.cta .links em{{font-style:normal;color:var(--sub);font-weight:600}}
.cta .links u{{text-decoration:none;white-space:nowrap}}
.cta .links span{{color:var(--rose);font-weight:600}}

.foot{{margin-top:auto;padding-top:2.4mm;display:flex;justify-content:space-between;align-items:center;
border-top:.3mm solid var(--line2);padding-top:2.4mm;font-size:7.6px;color:var(--muted)}}
.foot b{{color:var(--ink2);font-weight:600}}
.disc{{font-size:7.4px;color:var(--muted);line-height:1.5;margin-top:2mm}}
</style></head><body>"""


def top(page_no, total):
    return f"""<div class="top">
<div class="brand">오늘의키티<small>TODAY KITTY</small></div>
<div class="topmeta">무료 가이드 PDF · {TODAY_LABEL} 확인 기준<br>가격·기간은 판매처 공지가 우선</div>
</div>"""


def foot(page_no, total):
    return f"""<div class="foot"><div><b>오늘의키티</b> · todaykitty.kr · @todaykitty.kr</div>
<div>{page_no} / {total}</div></div>"""


def page1(total):
    # 2026년 12월 달력
    first_wd = WEEKDAY[date(2026, 12, 1).weekday()]
    lead = WEEKDAY.index(first_wd)  # 월요일 시작
    cells = []
    for i in range(35):
        day = i - lead + 1
        if day < 1 or day > 31:
            cells.append('<div class="cal-cell off"></div>')
            continue
        iso = f"2026-12-{day:02d}"
        cls = "cal-cell"
        if i % 7 == 6:
            cls += " sun"
        if day < TODAY.day:
            cls += " off"
        if day == TODAY.day:
            cls += " today"
        chips = ""
        if day >= TODAY.day:
            for c in CAL_CHIPS.get(iso, []):
                chips += f'<span class="chip">{esc(c)}</span>'
        if day < TODAY.day:
            for c in PAST_CHIPS.get(iso, []):
                chips += f'<span class="chip gray">{esc(c)}</span>'
        if day == TODAY.day:
            chips = '<span class="chip">오늘 · 기준일</span>' + chips
        cells.append(f'<div class="{cls}"><span class="n">{day}</span>{chips}</div>')
    rows = ""
    for r in range(5):
        rows += '<div class="cal-row">' + "".join(cells[r * 7:(r + 1) * 7]) + "</div>"

    dday_rows = ""
    remaining = [r for r in DDAY_ROWS if dday(r["date"]) >= 0]
    for row in remaining:
        d = dday(row["date"])
        y, m, dd = row["date"].split("-")
        dlabel = f"D-{d}" if d >= 0 else f"D+{abs(d)}"
        wd = WEEKDAY[date(int(y), int(m), int(dd)).weekday()]
        later = " later" if d > 30 else ""
        it = row["item"]
        dday_rows += f"""<tr>
<td class="date">{('2027.' + str(int(m)) + '.' + str(int(dd))) if y == '2027' else (str(int(m)) + '.' + str(int(dd)))} ({wd})</td>
<td class="dday{later}">{dlabel}</td>
<td class="title">{esc(it['title'])}<em>{esc(row['when'])}</em></td>
<td class="meta">{esc(row['place'])}<span>{esc(row['note'])}</span></td>
</tr>"""

    return f"""<section class="page">
{top(1, total)}
<div class="eyebrow">GUIDE 11 · 12월 키티 캘린더</div>
<h1>12월~2027 키티<br>발매·팝업 캘린더</h1>
<p class="deck">{TODAY.month}월 {TODAY.day}일 기준으로 <b>아직 남은 일정만</b> 모았습니다. 발매일·오픈 시각·장소·판매처를 그대로 적었으니
달력에 동그라미 치고, 매장 가기 전에 이 장만 다시 꺼내 보세요. 2027년 일정은 날짜가 공지된 건부터 올립니다.</p>
<div class="rule"></div>

<div class="sec"><h2><i>01</i>2026년 12월 달력</h2><span>가는 글씨 = 지난 날짜 · 테두리 칸 = 오늘({TODAY.month}.{TODAY.day})</span></div>
<div class="cal">
<div class="cal-head">{''.join(f'<div>{w}</div>' for w in WEEKDAY)}</div>
{rows}
</div>

<div class="sec"><h2><i>02</i>남은 일정 · D-day</h2><span>D-day는 {TODAY_LABEL} 기준</span></div>
<table class="dd">
<thead><tr><th style="width:22mm">날짜</th><th style="width:14mm">D-day</th><th style="width:62mm">일정</th><th>장소 · 가격</th></tr></thead>
<tbody>{dday_rows}</tbody>
</table>

<div class="box2027">
<div class="k">2027</div>
<div class="v"><b>지금까지 공지된 2027년 일정은 {len([r for r in remaining if r["date"].startswith("2027")])}건</b> — OJAGA DESIGN X 헬로키티 레더 24종이 2027년 2월 순차 발송됩니다.
12월 10일부터 히키다시 스토어에서 예약을 받고 있고, 가격은 4,950엔부터입니다.
<span>새 일정은 todaykitty.kr 캘린더에 먼저 올리고, 이 PDF도 같은 주소에서 최신판으로 다시 받을 수 있습니다.</span></div>
</div>
{foot(1, total)}
</section>"""


def page2(total):
    rows = ""
    prev = None
    groups = {}
    for g, _id, _memo in WISH:
        groups.setdefault(g, []).append((_id, _memo))
    for g, ents in groups.items():
        rows += f'<tr class="grp"><td colspan="4">{esc(g)}<b>{len(ents)}종</b></td></tr>'
        for iid, memo in ents:
            it = pick(iid)
            rows += f"""<tr><td class="ck"><span class="ckb"></span></td>
<td class="name">{esc(it['title'])}</td>
<td class="price">{esc(it['price'])}</td>
<td class="where"><b>{esc(it['store'])}</b>{esc(memo)}</td></tr>"""

    return f"""<section class="page">
{top(2, total)}
<div class="eyebrow">GUIDE 11 · 위시리스트 &amp; 예산</div>
<h1>키티 굿즈 위시리스트<br>&amp; 예산 체크리스트</h1>
<p class="deck">12월에 실제로 살 수 있는 키티 중 <b>가격과 판매처가 확인된 {len(WISH)}종</b>입니다. 살 것만 체크하고,
아래 예산 칸에 합계를 적어 두면 매장에서 충동구매가 줄어듭니다. 가격은 {TODAY_LABEL} 확인 기준입니다.</p>
<div class="rule"></div>

<div class="sec"><h2><i>01</i>살 것만 체크</h2><span>가격은 판매처 표시가 기준</span></div>
<table class="wish">
<thead><tr><th class="ck" style="width:7mm"></th><th>품목</th><th style="width:27mm;text-align:right">가격</th><th style="width:56mm">판매처 · 메모</th></tr></thead>
<tbody>{rows}</tbody>
</table>

<div class="sec"><h2><i>02</i>이번 달 예산</h2><span>표의 가격을 더해 적어 두세요</span></div>
<div class="budget">
<div class="bcell"><div class="lb">이번 달 쓸 수 있는 금액</div><div class="line">원</div></div>
<div class="bcell"><div class="lb">체크한 품목 합계</div><div class="line">원</div></div>
<div class="bcell"><div class="lb">남는 금액</div><div class="line">원 <i>= 예산 − 합계</i></div></div>
</div>
<p class="bnote"><b>배송비를 빼먹지 마세요.</b> 29CM는 4,000원(15,000원 이상 무료), KREAM은 3,000원(4만 원 이상 무료)입니다.
스타벅스 텀블러는 1인 1개, 세븐일레븐 다이어리 2차는 점포별 배정이라 수량이 적습니다.</p>

<div class="sec"><h2><i>03</i>재고 체크 팁</h2><span>헛걸음 줄이는 3가지</span></div>
<div class="tips">
<div class="tip"><div class="h">{BOW}다이소</div>
<p>다이소몰에서 <b>품번</b>으로 검색하세요. 포켓 키홀더는 363033048 레드 · 363033049 블랙 · 363033050 핑크.
1,500원짜리는 온라인 배송비가 더 크니 <b>매장 방문</b>이 낫습니다.</p></div>
<div class="tip"><div class="h">{BOW}세븐일레븐</div>
<p>세븐일레븐 앱 → <b>재고찾기</b> → '헬로키티' 검색으로 주변 점포를 확인하세요. 앱 재고는 실제 입고보다
<b>최대 2일 늦게</b> 반영돼서, 앱에 없어도 매장에 있는 경우가 있습니다.</p></div>
<div class="tip"><div class="h">{BOW}팝업</div>
<p>물음표 상점은 <b>금·토·일·공휴일만 네이버 사전예약</b>, 평일은 09:30부터 현장 접수(10:30 이전 테이스트파크 6F 통로)입니다.
베리시 팝업은 예약 없이 11:00~22:00 현장 방문입니다.</p></div>
</div>
{foot(2, total)}
</section>"""


STORE_TAGS = {
    "올리브영": "매장 재고 확인",
    "GS25": "점포별 입고",
    "스타벅스": "1인 1개",
    "29CM": "리미티드 오더",
    "KREAM · 베리시 자사몰": "재입고 알림",
    "베리시 성수 팝업": "현장 방문 · 11~22시",
}


def page3(total):
    cards = ""
    for store, iid, bullets in STORE_CARDS:
        lis = "".join(f"<li>{esc(b)}</li>" for b in bullets)
        tag = STORE_TAGS.get(store, "")
        cards += f"""<div class="card"><div class="h"><b>{esc(store)}</b><span>{esc(tag)}</span></div><ul>{lis}</ul></div>"""

    return f"""<section class="page">
{top(3, total)}
<div class="eyebrow">GUIDE 11 · 구매 동선</div>
<h1>판매처별 재고 확인<br>&amp; 구매 동선</h1>
<p class="deck">같은 키티라도 어디서 사느냐에 따라 확인할 것이 다릅니다. 아래 내용은 오늘의키티에 등록된 판매처 안내를
그대로 옮긴 것입니다. <b>매장별 재고는 공개되지 않으니 앱 확인 → 전화 → 방문</b> 순서가 가장 빠릅니다.</p>
<div class="rule"></div>

<div class="sec"><h2><i>01</i>판매처 6곳</h2><span>앱 재고 확인 방법 · 배송비 · 제한</span></div>
<div class="cards">{cards}</div>

<div class="sec"><h2><i>02</i>이번 달 마감</h2><span>지나면 다음 차수를 기다려야 하는 일정</span></div>
<div class="deadline">
<div class="row"><div class="d">12.27 (일)</div><div class="t">산리오캐릭터즈 물음표 상점 마지막 날</div>
<div class="s">용산 아이파크몰 6F · 주말은 사전예약</div></div>
<div class="row"><div class="d">12.31 (목)</div><div class="t">베리시 X 헬로키티 성수 팝업 종료</div>
<div class="s">11:00~22:00 · 예약 없이 현장</div></div>
<div class="row"><div class="d">12.31 (목)</div><div class="t">스타벅스 단테 텀블러 · 올리브영 에스네이처 기획전 종료</div>
<div class="s">텀블러 1인 1개 · 기획전 구성품 확인</div></div>
</div>

<div class="cta">
<div>
<h3>12월 남은 일정과 신상은<br><span>todaykitty.kr</span>에서 매일 업데이트합니다</h3>
<p>이 PDF는 {TODAY.month}월 {TODAY.day}일 기준입니다. 팝업·재입고·품절처럼 바뀌는 소식은 사이트 캘린더가 항상 최신이고,
이 파일도 같은 주소에서 다시 받을 수 있습니다. 친구에게는 이 파일 그대로 보내주세요.</p>
</div>
<div class="links">
<div><em>캘린더</em><u>todaykitty.kr/calendar.html</u></div>
<div><em>신상 목록</em><u>todaykitty.kr</u></div>
<div><em>무료 PDF</em><u>todaykitty.kr/files/</u></div>
<div><em></em><u>todaykitty-guide-2026-2027.pdf</u></div>
<div><em>인스타</em><span>@todaykitty.kr</span></div>
</div>
</div>
<p class="disc">가격·재고·행사 기간은 2026.12.13 확인 기준이며 판매처 사정에 따라 달라질 수 있습니다.
이 파일은 오늘의키티가 직접 만든 정보 정리물로, 산리오 공식 캐릭터 이미지는 사용하지 않았습니다.</p>
{foot(3, total)}
</section>"""


def build():
    total = 3
    html = head() + page1(total) + page2(total) + page3(total) + "</body></html>"
    HTML_OUT.write_text(html, encoding="utf-8")
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)

    png_dir = None
    if "--png-dir" in sys.argv:
        png_dir = Path(sys.argv[sys.argv.index("--png-dir") + 1])
        png_dir.mkdir(parents=True, exist_ok=True)

    from playwright.sync_api import sync_playwright

    env = dict(os.environ)
    for d in LIB_DIRS:
        if d and Path(d, "libnspr4.so").exists():
            env["LD_LIBRARY_PATH"] = d + (":" + env["LD_LIBRARY_PATH"] if env.get("LD_LIBRARY_PATH") else "")
            break

    with sync_playwright() as p:
        browser = p.chromium.launch(env=env)
        page = browser.new_page(viewport={"width": 900, "height": 1300}, device_scale_factor=2)
        page.goto(HTML_OUT.as_uri())
        page.wait_for_timeout(400)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        # 넘침 검사
        overflow = page.evaluate(
            """() => [...document.querySelectorAll('.page')].map((el,i)=>({i:i+1,
                 h:el.scrollHeight, c:el.clientHeight}))"""
        )
        page.pdf(path=str(OUT_PDF), format="A4", print_background=True, prefer_css_page_size=True,
                 margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        if png_dir:
            for i, el in enumerate(page.query_selector_all(".page"), start=1):
                el.screenshot(path=str(png_dir / f"kitty-guide-p{i}.png"))
        browser.close()

    size_kb = OUT_PDF.stat().st_size / 1024
    print(f"PDF: {OUT_PDF} ({size_kb:.0f} KB)")
    print("page boxes:", overflow)
    return overflow


if __name__ == "__main__":
    build()
