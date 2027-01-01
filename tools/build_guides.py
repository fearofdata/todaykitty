#!/usr/bin/env python3
"""오늘의키티 독립 가이드 페이지를 만든다 — guides/*.html 7편 + privacy.html.

에드센스·검색 유입용 독립 URL. 모달(index.html)과 같은 data.json 실측값을 쓰고,
숫자·가격·일정은 문장에 복사하지 않고 data.json 에서 읽어 채운다.

    python3 tools/build_guides.py            # guides/ 7편 + privacy.html 생성
    python3 tools/build_guides.py --check    # 파일을 쓰지 않고 본문 글자수만 검사
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_nav import header_html, style_block  # noqa: E402  전 페이지 공통 상단 헤더

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "data.json"
OUT = HERE / "guides"
BASE = "https://todaykitty.kr/"
UPD = "2026-12-12"

data = json.loads(DATA.read_text(encoding="utf-8"))
BY = {it["id"]: it for it in data["items"]}


def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def spec(it, key, default=""):
    for k, v in it.get("specs") or []:
        if k == key:
            return str(v)
    return default


def price(it):
    return it.get("price") or "가격 미확인"


def price_int(it):
    d = re.sub(r"[^0-9]", "", it.get("price") or "")
    return int(d) if d else 0


def img(it):
    p = (it.get("image") or "").split("?")[0]
    if not p:
        return ""
    return "../" + p.lstrip("./")


def credit(it):
    return it.get("imageCredit") or it.get("store") or "판매처 제공"


def is_aff(it):
    return bool(aff_key(it))


# 제휴 프로그램 우선순위 — 상품에 직링크가 있는 첫 벤더를 쓴다(2026-12-13 오늘의집·링크프라이스 추가)
def aff_key(it):
    aff = it.get("affiliate_links") or {}
    for k in ("naver", "coupang", "ohou", "klook", "kyobo", "gmarket"):
        if aff.get(k):
            return k
    for k, v in aff.items():
        if v:
            return k
    return ""


def buy_url(it):
    k = aff_key(it)
    if k:
        return (it.get("affiliate_links") or {})[k]
    ch = it.get("channels") or []
    if ch:
        return ch[0].get("url") or it.get("link") or "#"
    return it.get("link") or "#"


def buy_label(it):
    if is_aff(it):
        return "판매처에서 보기 · 제휴"
    store = it.get("store") or "판매처"
    return store + "에서 보기"


def rel_attr(it):
    return 'rel="noopener sponsored nofollow"' if is_aff(it) else 'rel="noopener"'


# GA4 측정 ID · 전 페이지 동일 스니펫 (index.html 과 같은 값)
GA_TAG = """<!-- Google tag (gtag.js) · GA4 오늘의키티 -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Q8MB34WJS9"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-Q8MB34WJS9');
</script>"""
TRACK_JS = '<script src="../kitty-track.js?v=20261215guides"></script>'

# 제휴 키 → 화면에 보이는 판매처 이름 (data-vendor-label)
VENDOR_LABELS = {
    "coupang": "쿠팡(파트너스)", "naver": "네이버 브랜드커넥트", "ohou": "오늘의집",
    "klook": "클룩(Klook)", "kyobo": "교보문고", "gmarket": "G마켓",
    "musinsa": "무신사", "kream": "크림(KREAM)", "29cm": "29CM", "ably": "에이블리",
}


def track_attrs(it):
    """클릭 트래킹 속성 — kitty-track.js 가 이 속성과 <body data-guide-title> 을 읽는다."""
    aff = aff_key(it)
    parts = []
    if aff:
        parts.append('data-vendor="%s"' % esc(aff))
        parts.append('data-vendor-label="%s"' % esc(VENDOR_LABELS.get(aff, aff)))
    parts += [
        'data-track="1"',
        'data-kind="%s"' % ("affiliate" if aff else "channel"),
        'data-link-kind="%s"' % ("direct_affiliate" if aff else "channel_direct"),
        'data-item="%s"' % esc(it.get("id", "")),
        'data-item-title="%s"' % esc(it.get("title", "")),
    ]
    return " ".join(parts)


def discount(it):
    """정가·할인 줄 — specs '가격'·'판매가'의 괄호 안에서 '할인'이 들어간 조각만 뽑는다."""
    for key in ("가격", "판매가"):
        m = re.search(r"\(([^()]*할인[^()]*)\)", spec(it, key))
        if m:
            return m.group(1)
    return ""


def ship(it):
    return spec(it, "배송비")


def table(headers, rows, cls="gtbl"):
    out = ['<div class="tbl-wrap"><table class="%s"><thead><tr>' % cls]
    out += ["<th>%s</th>" % esc(h) for h in headers]
    out.append("</tr></thead><tbody>")
    for r in rows:
        out.append("<tr>" + "".join(c if isinstance(c, str) and c.startswith("<td") else "<td>%s</td>" % esc(c) for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def td(text, cls=""):
    return '<td class="%s">%s</td>' % (cls, esc(text)) if cls else "<td>%s</td>" % esc(text)


def tdhtml(html_text, cls=""):
    return '<td%s>%s</td>' % (' class="%s"' % cls if cls else "", html_text)


def pick_card(it, note="", tag=""):
    if not it:
        return ""
    pic = img(it)
    ph = ('<div class="pick-ph"><img src="%s" alt="%s 실물 사진" loading="lazy" decoding="async"></div>'
          % (esc(pic), esc(it["title"]))) if pic else '<div class="pick-ph"></div>'
    disc = discount(it)
    return (
        '<div class="pick">' + ph + '<div class="pick-b">'
        + ('<span class="tag">%s</span>' % esc(tag) if tag else "")
        + "<h3>%s</h3>" % esc(it["title"])
        + '<p class="pr">%s%s</p>' % (esc(price(it)), ("<small>%s</small>" % esc(disc)) if disc else "")
        + '<p class="note">%s</p>' % esc(note or it.get("subtitle") or "")
        + '<a class="cta" href="%s" target="_blank" %s>%s <span aria-hidden="true">→</span></a>'
        % (esc(buy_url(it)), rel_attr(it) + " " + track_attrs(it), esc(buy_label(it)))
        + "</div></div>"
    )


def picks(ids_with_notes):
    cards = "".join(pick_card(BY.get(i), note, tag) for i, note, tag in ids_with_notes)
    return '<div class="picks">%s</div>' % cards


def steps(items):
    return '<ol class="steps">' + "".join("<li>%s</li>" % s for s in items) + "</ol>"


def callout(text):
    return '<p class="callout">%s</p>' % text


def note_box(text):
    return '<p class="note-box">%s</p>' % text


# ---------------------------------------------------------------- 쿠팡파트너스 묶음 (2026-12-16)
# 모든 가이드에 쿠팡파트너스 직링크 상품을 붙인다. 값은 data.json 에 있는 것만 쓰고, 새로 만들지 않는다.
def cp_ids(ids):
    return [i for i in ids if i in BY]


# 표의 '특징' 칸 — 상품명에 없는 쓰임만 짧게. data.json specs·상품명에 있는 말만 적는다.
CP_ROLE = {
    "cp-sanrio-cable-protector": "케이블 선 보호캡",
    "cp-motemote-sanrio-note-b5": "B5 노트",
    "cp-kitty-squishy": "말랑이 스퀴시 (빅사이즈)",
    "cp-kitty-glassdeco-winter": "글라스데코 세트 4색",
    "cp-lucatan-figure-keyring": "피규어 키링",
    "cp-sanrio-2027-desktop-calendar": "2027 스케줄러 탁상달력",
    "cp-sanrio-flat-pouch": "플랫 파우치",
    "cp-kitty-pen-holder": "다용도 꽂이함 펜홀더",
    "cp-sanrio-mini-2drawer": "2단 서랍 · 상단 칸막이",
    "cp-duroma-keycap-keyring": "LED 키캡키링 키티 2구",
    "cp-kitty-phone-stand": "미끄럼틀 폰 거치대",
    "cp-dainiz-cereal-bowl": "시리얼볼 1개",
    "cp-kitty-moodlight-tv": "TV 오브제 무드등",
    "cp-atess-hand-cream-3": "핸드크림 50ml 3개",
    "cp-atess-sanrio-lipcare": "립케어 4.5g 2개",
    "cp-sanrio-hair-brush": "입체 헤어브러쉬",
    "cp-kitty-hand-towel-4": "극세사 핸드타월 4장",
    "cp-kitty-travel-cup": "여행용 양치컵",
    "cp-kitty-lid-mug": "뚜껑 세라믹 머그 (레드)",
    "cp-sanrio-knee-blanket": "극세사 무릎담요",
    "cp-kitty-canvas-tote": "캔버스 토트백",
    "cp-kitty-ribbon-hairpin": "리본 머리핀",
    "cp-kitty-wool-muffler": "울 양모 목도리",
    "cp-sanrio-fur-slipper": "털 슬리퍼 (발핫팩 포함)",
    "cp-cpple-bath-slipper": "욕실화·거실화",
    "cp-sanrio-magsafe-case": "맥세이프 마그네틱 케이스",
    "cp-tyreus-kitty-glass-film": "지문방지 강화유리 필름",
    "cp-kitty-watch-dock": "애플워치 충전 거치대",
    "cp-kitty-watch-strap": "실리콘 밴드 + TPU 케이스",
    "cp-sanrio-magsafe-powerbank": "맥세이프 보조배터리 5000mAh",
    "cp-sanrio-diary-mirror-comb": "거울 + 빗 + 메모·배지",
    "cp-otamatone-kitty": "오타마톤 키링 장난감",
    "cp-sanrio-retro-keyboard-mouse": "무선 키보드 + 마우스",
    "cp-sanrio-palmrest-keyboard-mouse": "팜레스트 무선 콤보",
    "cp-kitty-storage-box": "대형 수납정리함",
    "cp-acm-kitty-rug": "미끄럼방지 러그 겸 발매트",
    "cp-rokiki-kitty-rug": "침대 가장자리 카펫",
    "cp-kitty-mandu-cushion": "만두 쿠션 베개",
    "cp-kitty-chair-cushion": "등받이+방석 일체형",
    "cp-siple-kitty-seat-cushion": "허리 쿠션 일체형 방석",
    "cp-kitty-body-pillow-blue": "바디필로우 (블루)",
    "cp-angel-kitty-mug-280": "다이컷 머그 280ml",
    "cp-kitty-hinoki-diffuser": "히노끼 향 디퓨저 200ml",
    "cp-kitty-balloon-party": "링커벌룬 세트 (숫자풍선 없음)",
    "cp-kitty-christmas-ornament": "크리스마스 인형 장식·가방걸이",
    "cp-kitty-straw-tumbler-500": "빨대 보온보냉 500ml",
    "cp-sanrio-tumbler-700": "텀블러 700ml",
    "cp-morian-sanrio-doll-bouquet": "인형 꽃다발 1개",
    "cp-kitty-heart-doll-gift-set": "선물봉투+악세사리보관함",
    "cp-kitty-hairtie-organizer": "머리끈·악세사리 정리함 2개",
    "cp-kitty-digital-clock": "무소음 디지털 탁상시계",
    "cp-kitty-peekaboo-lamp": "실리콘 무드등·터치·리모컨",
    "cp-kitty-keyboard": "유선 USB·저소음",
    "cp-kitty-wireless-mouse": "블루투스 무소음",
    "cp-kitty-roomtour-deskmat": "800×300 기본 장패드",
    "cp-kitty-pixel-deskmat": "픽셀 도트 패턴",
    "cp-sanrio-wireless-charge-pad": "패드 위에서 무선충전",
    "cp-kitty-flower-vase-figure": "화병 피규어 오브제",
    "cp-kitty-memo-holder": "메모·카드 꽂이",
}


def cp_role(it):
    r = CP_ROLE.get(it.get("id"))
    if r:
        return r
    for k in ("형태", "구성", "특징", "색상"):
        v = spec(it, k)
        if v:
            return v[:26]
    return "-"


def cp_table(ids, extra=None):
    rows = []
    for i in cp_ids(ids):
        it = BY[i]
        name = ('<a class="cpk" href="%s" target="_blank" %s>%s</a>'
                % (esc(buy_url(it)), rel_attr(it) + " " + track_attrs(it), esc(it["title"])))
        rows.append([
            tdhtml(name, "nm"),
            td(price(it), "pr"),
            td(discount(it) or "-", "mu"),
            td((extra or {}).get(i) or cp_role(it), "mu"),
        ])
    return table(["상품", "가격", "정가·할인", "특징"], rows)


def cp_picks(trio, tag="쿠팡 제휴"):
    return picks([(i, note, tag) for i, note in trio])


def cp_range(ids):
    ps = [price_int(BY[i]) for i in cp_ids(ids)
          if re.fullmatch(r"[\d,]+원", (BY[i].get("price") or "").strip())]
    return (min(ps), max(ps)) if ps else (0, 0)


def won(n):
    return "{:,}원".format(n)


def cp_block(title, intro, trio, ids=None, extra=None, foot=""):
    """쿠팡 묶음 한 칸 — 대표 3픽 카드 + (품목이 더 있으면) 전 품목 가격표."""
    ids = cp_ids(ids if ids is not None else [i for i, _ in trio])
    h = "<h2>%s</h2>" % title
    h += "<p>%s</p>" % intro
    h += cp_picks(trio)
    if len(ids) > len(trio):
        h += cp_table(ids, extra)
    if foot:
        h += note_box(foot)
    return h


# ---------------------------------------------------------------- 공통 틀
def logo(prefix):
    """헤더 로고 — 리본 + A안 젤리체 '오늘의키티' 가로형 로고(인스타와 같은 모양)."""
    return ('<img class="lg" src="%sassets/logo/todaykitty-logo-horizontal.png" alt="오늘의키티"'
            ' width="113" height="28" decoding="async">' % prefix)

CSS = """
:root{--bg:#fff;--ink:#16151A;--ink2:#33323B;--sub:#6C6A77;--muted:#9B99A5;--line:#EFEFF2;--line2:#E3E3E9;
--rose:#E6004C;--soft:#FFF2F6;--roseline:#FFD3E1;--cream:#FFF7FA;--butter:#FFF6DC}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);line-height:1.7;letter-spacing:-.005em;
font-family:"Pretendard","Pretendard Variable",-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
::selection{background:#FFE2EC;color:#A8003A}
header.site{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.95);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.bar{max-width:900px;margin:0 auto;padding:11px 20px;display:flex;align-items:center;gap:14px}
.logo{display:flex;align-items:center;gap:8px;flex:none}
.logo .lg{height:28px;width:auto;display:block;flex:none}
nav.top{margin-left:auto;display:flex;align-items:center;gap:15px;font-size:12.5px;color:var(--sub);flex-wrap:wrap}
nav.top a:hover{color:var(--ink)}
nav.top a.pv{color:var(--rose);font-weight:700}
/* 큐레이션 진입 버튼 — 메인 헤더와 같은 진한 로즈 솔리드 (2026-12-12) */
nav.top a.cur{display:inline-flex;align-items:center;padding:6px 12px;border-radius:999px;background:var(--rose);border:1px solid var(--rose);color:#fff;font-weight:800;font-size:12px;letter-spacing:-.02em}
nav.top a.cur:hover{background:#C90043;border-color:#C90043;color:#fff}
/* 좁은 화면: 로고 아래 한 줄로 메뉴를 정리해 큐레이션 버튼이 줄바꿈으로 깨지지 않게 (2026-12-12) */
@media (max-width:640px){
.bar{flex-wrap:wrap;row-gap:6px;padding:9px 18px}
nav.top{flex-basis:100%;justify-content:flex-end;flex-wrap:nowrap;gap:12px;overflow-x:auto;scrollbar-width:none;-ms-overflow-style:none}
nav.top::-webkit-scrollbar{display:none}
nav.top a{white-space:nowrap}
nav.top a.cur{padding:5px 11px;font-size:11.5px}
}
main{max-width:820px;margin:0 auto;padding:0 20px 70px}
.crumb{font-size:11.5px;color:var(--muted);padding:16px 0 0}
.crumb a:hover{color:var(--ink)}
.kicker{margin:20px 0 9px;font-size:11px;font-weight:800;letter-spacing:.14em;color:var(--rose)}
h1{font-size:clamp(24px,4.4vw,36px);line-height:1.26;font-weight:900;letter-spacing:-.04em;margin:0 0 13px;word-break:keep-all}
.lead{font-size:15px;color:var(--sub);line-height:1.8;margin:0 0 12px;word-break:keep-all}
.meta{font-size:11.5px;color:var(--muted);margin:0 0 20px;display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.meta .dot{width:3px;height:3px;border-radius:50%;background:var(--line2)}
.hero{margin:0;border-radius:16px;overflow:hidden;border:1px solid var(--line);background:var(--soft);line-height:0}
.hero img{width:100%;display:block;aspect-ratio:16/9;object-fit:cover}
figcaption{font-size:10.5px;color:var(--muted);margin:6px 0 24px;line-height:1.5}
h2{font-size:18.5px;font-weight:900;letter-spacing:-.03em;margin:36px 0 11px;padding-top:20px;border-top:1px solid var(--line);word-break:keep-all}
h2.first{border-top:0;padding-top:0;margin-top:26px}
h3{font-size:15px;font-weight:800;margin:20px 0 7px;letter-spacing:-.02em}
p{margin:0 0 12px;font-size:14.5px;color:var(--ink2);word-break:keep-all}
ul,ol{margin:0 0 14px;padding-left:20px;font-size:14px;color:var(--ink2)}
li{margin:0 0 6px;line-height:1.7;word-break:keep-all}
b,strong{color:var(--ink)}
.tbl-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:6px 0 16px}
.gtbl{width:100%;border-collapse:collapse;font-size:13px}
.gtbl th,.gtbl td{border-bottom:1px solid var(--line);padding:10px;text-align:left;vertical-align:top;line-height:1.55;word-break:keep-all}
.gtbl thead th{font-size:10.5px;font-weight:800;color:var(--muted);letter-spacing:.02em;border-bottom:1px solid var(--line2);white-space:nowrap}
.gtbl td.pr{color:var(--rose);font-weight:800;white-space:nowrap;font-variant-numeric:tabular-nums}
.gtbl td.nm{font-weight:700;word-break:keep-all}
.gtbl td.nm a.cpk{border-bottom:1px solid #FFD3E1}
.gtbl td.nm a.cpk:hover{border-bottom-color:#E6004C;color:#C90043}
.gtbl td.mu{color:var(--sub);font-size:12px}
.gtbl tbody tr:hover{background:#FFFAFB}
@media(max-width:640px){.gtbl{font-size:12px}.gtbl th,.gtbl td{padding:8px 6px}.gtbl thead th{font-size:10px}}
.picks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:14px 0 8px}
@media(max-width:760px){.picks{grid-template-columns:1fr}}
.pick{border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column;background:#fff}
.pick-ph{aspect-ratio:1/1;background:var(--soft);line-height:0}
.pick-ph img{width:100%;height:100%;object-fit:cover;display:block}
.pick-b{padding:12px 13px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.pick-b h3{margin:0;font-size:13.5px;line-height:1.42}
.pick-b .pr{margin:0;color:var(--rose);font-weight:800;font-size:13px;display:flex;align-items:baseline;gap:5px;flex-wrap:wrap}
.pick-b .pr small{color:var(--muted);font-weight:600;font-size:10.5px}
.pick-b .note{margin:0;font-size:11.5px;color:var(--sub);line-height:1.55;flex:1;word-break:keep-all}
.cta{display:inline-flex;align-items:center;justify-content:center;gap:5px;white-space:nowrap;margin-top:4px;background:var(--rose);color:#fff;
border-radius:8px;padding:9px 10px;font-size:11.5px;font-weight:800}
.cta:hover{background:#C90043}
.callout{background:var(--butter);border-radius:10px;padding:13px 15px;font-size:13px;line-height:1.72;margin:14px 0;color:#5C4A12;word-break:keep-all}
.callout b{color:#6E520E}
.note-box{background:var(--cream);border:1px solid var(--roseline);border-radius:10px;padding:13px 15px;font-size:12px;color:var(--sub);margin:18px 0;line-height:1.7}
.steps{counter-reset:s;list-style:none;padding:0;margin:14px 0}
.steps li{counter-increment:s;position:relative;padding-left:30px;margin-bottom:10px;font-size:13.5px}
.steps li::before{content:counter(s);position:absolute;left:0;top:1px;width:20px;height:20px;border-radius:50%;
background:var(--soft);color:var(--rose);font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center;border:1px solid var(--roseline)}
.tag{display:inline-block;font-size:10px;font-weight:800;color:#C81450;background:#FFF0F5;border:1px solid #F7C6D7;border-radius:5px;padding:1px 6px;align-self:flex-start}
.cta-box{margin:34px 0 0;padding:20px 18px;border-radius:16px;background:linear-gradient(180deg,#FFF0F5,#FFE2EC);border:1px solid #F7C6D7;text-align:center}
.cta-box b{display:block;font-size:14.5px;margin-bottom:5px;letter-spacing:-.03em}
.cta-box p{font-size:12px;color:#8A4A5E;margin:0 0 12px}
.cta-box a{display:inline-flex;align-items:center;gap:6px;background:var(--rose);color:#fff;border-radius:9px;padding:11px 16px;font-size:12.5px;font-weight:800}
.related{margin-top:38px;padding-top:20px;border-top:1px solid var(--line)}
.related h2{margin:0 0 10px;padding:0;border:0;font-size:14.5px}
.related ul{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
@media(max-width:640px){.related ul{grid-template-columns:1fr}}
.related a{display:block;border:1px solid var(--line);border-radius:10px;padding:11px 13px;font-size:12.5px;font-weight:700;
line-height:1.45;color:var(--ink2);word-break:keep-all}
.related a:hover{border-color:#FFB3CC;background:#FFFAFB}
.related a span{display:block;font-size:10px;color:var(--rose);font-weight:800;margin-bottom:2px;letter-spacing:.05em}
footer.site{border-top:1px solid var(--line);background:#FAFAFB;margin-top:44px}
footer .foot{max-width:820px;margin:0 auto;padding:26px 20px 40px;font-size:11.5px;color:var(--muted);line-height:1.8}
footer .foot p{margin:0 0 8px;font-size:11.5px;color:var(--muted)}
footer .foot b,footer .foot strong{color:var(--ink2)}
footer .foot a{text-decoration:underline;text-decoration-color:var(--line2);color:var(--ink2)}
"""

# 노출 순서 규칙: 최신 편이 맨 앞(08 → 01). 새 가이드는 이 목록 맨 위에, 번호는 다음 차례(09)로 붙인다.
# index.html 의 .guide-grid 카드 순서도 같은 최신순으로 맞춘다.
GUIDES = [
    ("home-party-tableware", "13", "연말 홈파티 식기", "연말 홈파티 상차림 키티 식기·머그·소품 21종"),
    ("holiday-gift", "12", "연말 선물·파티", "크리스마스·연말 파티와 선물 키티 14종"),
    ("winter-room", "11", "겨울방 홈데코", "키티 겨울방 꾸미기 담요·러그·무드등 16종"),
    ("puroland-trip", "10", "퓨로랜드·굿즈북", "산리오 퓨로랜드 여행과 키티 굿즈북"),
    ("home-living", "09", "홈리빙·방꾸미기", "헬로키티 홈리빙·방꾸미기 7종"),
    ("desk", "08", "데스크테리어", "헬로키티 데스크테리어 셋업"),
    ("beauty", "07", "올리브영·뷰티", "올리브영·뷰티 키티 콜라보 모음"),
    ("japan-dec", "06", "일본 12월 발매", "일본 12월 키티 신상·메조피아노 정리"),
    ("magsafe", "05", "맥세이프 비교", "아이폰·맥세이프 키티 그립톡·카드지갑 비교"),
    ("gift-budget", "04", "2만 원 이하 선물", "1~2만 원대 키티 선물 베스트"),
    ("popup", "03", "팝업 체크리스트", "성수·용산 키티 팝업 방문 체크리스트"),
    ("stock", "02", "품절템 공략", "세븐일레븐·다이소·스타벅스 품절템 실전 공략"),
    ("verish", "01", "품목 비교표", "베리시 X 헬로키티 전 품목 비교"),
]


def related_block(slug):
    rows = []
    for s, num, kick, title in GUIDES:
        if s == slug:
            continue
        rows.append('<li><a href="./%s.html"><span>GUIDE %s · %s</span>%s</a></li>' % (s, num, esc(kick), esc(title)))
    return ('<section class="related"><h2>다른 가이드</h2><ul>' + "".join(rows[:4]) + "</ul></section>")


def render_page(slug, num, kick, h1, seo_title, desc, lead, hero, body, hero_credit, upd=None, extra=""):
    upd = upd or UPD
    upd_dot = upd.replace("-", ".")
    url = BASE + "guides/" + slug + ".html"
    hero_abs = BASE + hero[3:] if hero.startswith("../") else BASE + hero.lstrip("./")
    art = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": h1,
        "description": desc,
        "image": [hero_abs],
        "datePublished": upd,
        "dateModified": upd,
        "inLanguage": "ko-KR",
        "author": {"@type": "Organization", "name": "오늘의키티", "url": BASE},
        "publisher": {
            "@type": "Organization",
            "name": "오늘의키티",
            "logo": {"@type": "ImageObject", "url": BASE + "assets/logo/todaykitty-ig-profile.png"},
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "isPartOf": {"@type": "WebSite", "name": "오늘의키티", "url": BASE},
    }
    crumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "오늘의키티", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "큐레이션", "item": BASE + "#guide"},
            {"@type": "ListItem", "position": 3, "name": h1, "item": url},
        ],
    }
    ld = ('<script type="application/ld+json">%s</script>\n<script type="application/ld+json">%s</script>'
          % (json.dumps(art, ensure_ascii=False), json.dumps(crumb, ensure_ascii=False)))
    hero_html = ""
    if hero:
        hero_html = ('<figure style="margin:0"><div class="hero"><img src="%s" alt="%s" decoding="async"></div>'
                     '<figcaption>대표 사진 · %s (%s 확인)</figcaption></figure>'
                     % (esc(hero), esc(h1), esc(hero_credit), upd_dot))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{GA_TAG}
<title>{esc(seo_title)} · 오늘의키티</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(seo_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="오늘의키티">
<meta property="og:locale" content="ko_KR">
<meta property="og:image" content="{hero_abs}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(seo_title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{hero_abs}">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="../favicon.ico">
<link rel="icon" type="image/png" sizes="192x192" href="../assets/logo/favicon-192.png">
<link rel="apple-touch-icon" href="../assets/logo/apple-touch-icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{CSS}</style>
{style_block()}
{ld}
</head>
<body data-kitty-page data-guide="{slug}" data-guide-title="{esc(h1)}">
{header_html("../", curation=True)}<main>
  <nav class="crumb" aria-label="현재 위치"><a href="../index.html">홈</a> › <a href="../index.html#guide">큐레이션</a> › <span>{esc(kick)}</span></nav>
  <article>
    <p class="kicker">GUIDE {num} · {esc(kick)}</p>
    <h1>{esc(h1)}</h1>
    <p class="lead">{lead}</p>
    <p class="meta"><span>{upd_dot} 확인 기준{extra}</span><span class="dot"></span><span>오늘의키티 편집부</span><span class="dot"></span><span>가격·일정은 판매처 공지가 우선</span></p>
    {hero_html}
    {body}
    <div class="cta-box">
      <b>가격표·재고 확인 링크까지 한 번에</b>
      <p>오늘의키티 허브에서 12월 키티 신상 전체 목록과 캘린더를 볼 수 있습니다.</p>
      <a href="../index.html#grid">전체 신상 목록 보기 <span aria-hidden="true">→</span></a>
    </div>
    {related_block(slug)}
  </article>
</main>
<footer class="site">
  <div class="foot">
    <p><b>오늘의키티</b> · 헬로키티·산리오 신상 매거진 (개인 운영)</p>
    <p>© 2026 오늘의키티. 산리오·각 브랜드와 공식 제휴 관계가 아닙니다. 가격·재고·행사는 확인 시점 기준이며 판매처 안내가 우선입니다.</p>
    <p>대가성 고지 · <b>제휴</b> 표기가 있는 링크는 쿠팡파트너스·네이버 쇼핑커넥트 등 제휴 프로그램 활동의 일환으로, 구매가 이루어지면 일정액의 수수료를 받을 수 있습니다. 구매 가격에는 영향이 없습니다.</p>
    <p>이미지 출처 · 코리아세븐·이마트24·스타벅스 코리아·올리브영·다이소몰·서주·산리오코리아·산리오 재팬·베리시·KREAM·무신사·컬리·29CM·에이블리·CASETiFY·Urban Sophistication·OJAGA DESIGN·유니클로·쿠팡·오늘의집·G마켓·교보문고·네이버 크리에이터샵. 각 브랜드의 저작물이며 상품 소개 목적으로만 사용합니다.</p>
    <p>문의 <a href="mailto:todaykitty.kr@gmail.com">todaykitty.kr@gmail.com</a> · 인스타그램 <a href="https://www.instagram.com/todaykitty.kr/" target="_blank" rel="noopener">@todaykitty.kr</a> · <a href="../privacy.html">개인정보처리방침</a></p>
  </div>
</footer>
{TRACK_JS}
</body>
</html>
"""


# ---------------------------------------------------------------- 01 베리시
def page_verish():
    ids = [i for i in BY if i.startswith("verish-hk-") and i != "verish-hk-gift"]
    ids.sort(key=lambda i: price_int(BY[i]))
    lo, hi = price_int(BY[ids[0]]), price_int(BY[ids[-1]])
    pop = BY["popup-verish-hello-kitty"]
    gift = BY["verish-hk-gift"]
    rows = []
    for i in ids:
        it = BY[i]
        rows.append([
            td(it["title"].replace("베리시 X 헬로키티 ", ""), "nm"),
            td(price(it), "pr"),
            td(spec(it, "컬러") or (spec(it, "구성")[:40] if spec(it, "구성") else "-"), "mu"),
            td(spec(it, "재고") or "-", "mu"),
        ])
    body = ""
    body += "<h2 class=\"first\">한눈에 — %d개 품목, %s부터 %s까지</h2>" % (len(ids), "{:,}원".format(lo), "{:,}원".format(hi))
    body += ("<p>베리시 X 헬로키티 콜라보는 언더웨어·슬립·라운지웨어·파자마·타월 로브·파우치까지 <b>%d개 품목</b>. "
             "가격은 KREAM 정가 기준이고, 표는 정가가 낮은 순으로 놓았습니다. 같은 품목도 색상에 따라 재고가 갈리니, 색을 고를 때 재고 열을 함께 보세요.</p>") % len(ids)
    body += table(["품목", "정가", "색상·구성", "12.12 재고"], rows)
    body += note_box("표의 재고는 2026.12.12 KREAM 표시 기준. 일시품절 품목은 성수 팝업 매장 재고를 직접 확인하는 편이 빠릅니다.")

    body += "<h2>판매처 — KREAM · 베리시 자사몰 · 성수 팝업</h2>"
    body += ("<p>2026년 11월 27일 KREAM 선발매를 시작으로, 12월 1일부터는 베리시 자사몰과 성수 플래그십 팝업에서도 판매합니다. "
             "선발매 기간(11.27~12.01)에 붙었던 전 품목 10% 할인은 끝났고, 지금은 정가 그대로. "
             "KREAM 배송비는 4만 원 이상이면 무료입니다.</p>")
    body += callout("<b>사은품은 이미 끝났습니다</b> — KREAM 선발매 사은품(로브 인형·이어폰 세트 중 랜덤)은 %s까지만 제공됐습니다. "
                    "지금은 성수 팝업에서 6만 원 이상 구매하면 프리미엄 패키징과 럭키 운세 카드를 챙겨 줍니다." % esc(spec(gift, "기간")))

    body += "<h2>성수 베리시 플래그십 팝업</h2>"
    body += table(["항목", "내용"], [
        ["기간", spec(pop, "기간")],
        ["장소", spec(pop, "장소")],
        ["운영 시간", spec(pop, "운영 시간")],
        ["입장", spec(pop, "입장")],
        ["혜택", spec(pop, "혜택")],
    ])
    body += ("<p>성수역에서 가까운 서연무장 1·2층, 예약 없이 바로 들어갑니다. "
             "옷은 입어 보고 사는 쪽이 확실하니 사이즈가 고민된다면 팝업부터 다녀오세요. "
             "같은 콜라보라도 명동·신제주 매장은 구매 혜택만 운영합니다.</p>")

    body += "<h2>에디터 3픽</h2>"
    body += picks([
        ("verish-hk-boyshort", "핑크·그레이 2색 · 라인업에서 가장 낮은 가격대", "부담 없는 입문"),
        ("verish-hk-bralette", "핑크·그레이 동일가 · 성수 팝업에서 실물 확인 가능", "베스트 브라렛"),
        ("verish-hk-slip", "그레이 단일 색 · 12.12 KREAM 판매 중", "연말 홈웨어"),
    ])

    body += cp_block(
        "홈웨어에 더하는 겨울 소품 3종",
        "베리시 파자마·슬립은 발이 드러나는 홈웨어라 겨울에는 실내화를 같이 찾게 됩니다. 같은 콜라보는 아니지만 집에서 입는 옷과 같이 쓰기 좋은 쿠팡 상품 3종입니다. "
        "쿠팡 링크를 거쳐 구매해도 결제 금액은 쿠팡 표시가와 같고, 구매가 이루어지면 오늘의키티가 수수료를 받습니다.",
        [
            ("cp-sanrio-fur-slipper", "정가 39,500원 → 19,720원 (50% 할인) · 발핫팩 포함 털 슬리퍼"),
            ("cp-cpple-bath-slipper", "18,880원 · 미끄럼방지 욕실화·거실화"),
            ("cp-kitty-wool-muffler", "정가 22,000원 → 19,900원 (9% 할인) · 울 양모 목도리"),
        ])

    body += "<h2>구매 전 체크 3가지</h2>"
    body += steps([
        "정가로 비교하세요. 선발매 10% 할인은 끝났고, 지금 결제 금액은 표의 정가 그대로입니다.",
        "재고를 먼저 확인합니다. 브리프·라운지웨어·코튼 파자마·타월 로브·파우치는 12.12 기준 KREAM에서 일시품절.",
        "코튼 파자마 세트는 리뷰에 “S도 크다”는 평이 있어 사이즈표를 확인하고, 가능하면 팝업에서 입어 보세요.",
    ])
    body += note_box("가격은 KREAM 정가, 2026.12.12 확인값입니다. 재고·혜택은 판매처 사정에 따라 달라질 수 있으니 결제 직전에 한 번 더 보세요.")
    return dict(
        slug="verish", num="01", kick="품목 비교표",
        h1="베리시 X 헬로키티 전 품목 비교 — %d개 정가와 성수 팝업 정보" % len(ids),
        seo_title="베리시 X 헬로키티 전 품목 비교 (14개 정가·재고·팝업)",
        desc="베리시 X 헬로키티 콜라보 %d개 품목 정가를 낮은 순으로 비교하고, 성수 플래그십 팝업 기간·운영 시간·혜택과 KREAM 재고를 2026년 12월 12일 기준으로 정리했습니다." % len(ids),
        lead=("브라렛·보이쇼츠부터 코튼 파자마 세트·타월 로브까지, 2026년 11월 27일 KREAM 선발매로 나온 베리시 X 헬로키티 콜라보 %d개 품목의 정가를 낮은 순으로 정리했습니다. "
              "성수 플래그십 팝업에서 직접 입어 보고 살 수 있는 기간과 혜택은 뒤에서 따로 다룹니다.") % len(ids),
        hero=img(BY["verish-hk-bralette"]), hero_credit=credit(BY["verish-hk-bralette"]), body=body)


# ---------------------------------------------------------------- 02 품절템
def page_stock():
    seven = ["seven-wreath-set", "seven-tree-cushion", "seven-keyring-set", "seven-diary"]
    daiso = ["daiso-pocket-keyholder", "daiso-kitty-clear-pouch", "daiso-kitty-face-pouch", "daiso-kitty-heart-round-pouch"]
    sb = BY["fandom-starbucks-openrun-guide"]
    diary = BY["seven-diary"]
    rows = []
    for i in seven:
        it = BY[i]
        rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(it.get("date_label") or "", "mu"), td(it.get("sale_note") or "", "mu")])
    d_rows = []
    for i in daiso:
        it = BY[i]
        d_rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(spec(it, "품번") or "-", "mu")])
    body = ""
    body += "<h2 class=\"first\">세븐일레븐 크리스마스 4종</h2>"
    body += ("<p>12월 9일 출시한 세븐일레븐 크리스마스 기획 굿즈 4종. 전국 매장에서 팔지만 점포별 입고 수량이 적고, "
             "앱 재고는 실제 입고보다 최대 2일 늦게 잡힙니다.</p>")
    body += table(["상품", "가격", "출시", "판매 방식"], rows)
    body += "<h3>앱 재고찾기 3단계</h3>"
    body += steps([
        "세븐일레븐 앱 → 메뉴에서 <b>재고찾기</b> → 상품명을 검색해 주변 점포별 재고를 봅니다.",
        "앱에 없어도 매장에 있는 경우가 있으니, 표시된 점포 3곳을 추려 전화로 남은 수량을 확인하세요.",
        "키링 2종처럼 같은 점포에 다 들어오지 않는 상품은 두 곳 이상 확인하세요.",
    ])
    body += callout("<b>다이어리 2차는 12월 23일 재입고</b> — 1차 6만 개가 일주일 만에 완판. 세븐일레븐 공식 인스타그램(@7elevenkorea)이 12월 11일 재입고를 공지했고 "
                    "2차 수량과 점포별 배정은 아직 공지되지 않았으니 세븐일레븐 앱 재고찾기와 매장 전화로 남은 수량을 확인하세요.")

    body += callout("<b>크리스마스 케이크는 조기 완판</b> — 12월 17일 머니투데이 보도에 따르면 세븐일레븐은 홀케이크 2종(길리안 헤이즐넛초코·딥초코, 3,000개 한정) "
                    "사전판매가 완판됐고, 헬로키티 하트 티라미수 등 컵케이크를 포함한 사전판매 케이크 매출은 전년 대비 13배로 늘었습니다.")

    body += "<h2>다이소 4종 — 품번으로 찾기</h2>"
    body += ("<p>다이소는 품번으로 검색해야 정확합니다. 1,000~3,000원 상품이라 온라인 주문은 배송비가 상품값보다 클 수 있으니 "
             "매장에 직접 가는 편이 낫습니다. 매장별 입고는 제각각.</p>")
    body += table(["상품", "가격", "품번"], d_rows)
    body += callout("<b>포켓 키홀더는 색마다 품번이 다릅니다</b> — 핑크 363033050 · 블랙 363033049 · 레드 363033048. 세트가 아니라 각 1,500원입니다.")

    body += "<h2>스타벅스 리유저블컵 — 증정 종료, 리셀만</h2>"
    body += ("<p>그란데로 주문하면 주던 헬로키티 리유저블컵은 1차(11.30~12.03)와 2차(12.07~12.10) 증정이 모두 끝났습니다. "
             "1차는 시작 10분 만에 전국 물량이 소진, 중고 거래는 12,000~26,000원대입니다.</p>")
    body += table(["항목", "내용"], [[k, sb["specs"][i][1]] for i, k in enumerate([r[0] for r in sb["specs"]])])
    body += ("<p>정가가 없는 증정품이라 시세 변동이 큽니다. 1·2차 컵과 뚜껑은 서로 맞지 않고, 전자레인지·식기세척기·냉동실 사용도 안 됩니다. "
             "다음 차수가 열리면 스타벅스 앱 공지로만 알려 줍니다.</p>")

    body += cp_block(
        "완판됐을 때 — 쿠팡 대체 3종",
        "세븐일레븐 다이어리는 2차 입고를 기다려야 하고, 크리스마스 인형은 점포별 수량이 적습니다. 기다리지 않고 지금 결제할 수 있는 쿠팡 상품 3종을 대안으로 골랐습니다. "
        "다이어리 대신 2027 탁상달력, 리스·트리 대신 크리스마스 인형 장식입니다.",
        [
            ("cp-sanrio-2027-desktop-calendar", "6,930원 · 2027 스케줄러형 탁상달력"),
            ("cp-kitty-christmas-ornament", "15,900원 · 크리스마스 인형 장식·가방걸이"),
            ("cp-motemote-sanrio-note-b5", "3,060원 · B5 노트"),
        ])

    body += "<h2>헛걸음 줄이는 순서</h2>"
    body += steps([
        "오프라인 한정 상품은 <b>앱 재고 → 매장 전화 → 방문</b> 순서로 확인합니다.",
        "다이소는 품번을 메모해 매장에 문의하세요. 1,000~3,000원대는 배송비를 따지면 방문이 낫습니다.",
        "스타벅스처럼 완판된 증정품은 리셀 시세를 확인하고, 필요하면 다음 차수 공지를 기다립니다.",
    ])
    body += note_box("가격·일정은 2026.12.12 확인 기준이며, 12월 17일 보도(머니투데이)의 세븐일레븐 크리스마스 케이크 완판 소식을 12.18에 덧붙였습니다. "
                     "세븐일레븐·다이소·스타벅스 공지와 보도(한국경제·뉴시스·이데일리·이투데이·헤럴드경제)를 함께 정리했습니다.")
    return dict(
        slug="stock", num="02", kick="품절템 공략", upd="2027-01-02", extra=" · 12.17 보도 반영 · 12.23 다이어리 2차 재입고 · 1.2 기준",
        h1="세븐일레븐·다이소·스타벅스 키티 품절템 실전 공략",
        seo_title="키티 품절템 실전 공략 (세븐일레븐·다이소·스타벅스)",
        desc="세븐일레븐 키티 다이어리 2차 12월 23일, 다이소 품번 4종, 스타벅스 리유저블컵 증정 종료와 리셀 시세까지 2026년 12월 12일 확인값을 18일 보도로 보완했습니다.",
        lead=("품절·완판이 걸린 키티 상품을 실제로 잡는 순서만 모았습니다. 세븐일레븐 앱 재고찾기 3단계부터 다이소 품번 4개, "
              "스타벅스 리유저블컵 증정 종료와 리셀 시세까지 — 2026년 12월 12일 확인값."),
        hero=img(BY["seven-tree-cushion"]), hero_credit=credit(BY["seven-tree-cushion"]), body=body)


# ---------------------------------------------------------------- 03 팝업
def page_popup():
    p1, p2 = BY["popup-verish-hello-kitty"], BY["popup-sanrio-question-shop"]
    body = ""
    body += "<h2 class=\"first\">두 팝업 한눈에</h2>"
    body += table(["항목", "성수 베리시", "용산 물음표 상점"], [
        ["기간", spec(p1, "기간"), spec(p2, "기간")],
        ["장소", "성동구 연무장길 36 서연무장 1·2층", "용산 아이파크몰 6층 리빙파크"],
        ["운영 시간", spec(p1, "운영 시간"), spec(p2, "운영 시간")],
        ["입장", spec(p1, "입장"), spec(p2, "입장")],
        ["결제", "카드·현장 결제", "현금 없는 매장"],
    ])
    body += ("<p>두 곳 모두 12월에 열린 키티 팝업이지만 성격은 정반대. 성수 베리시는 <b>입어 보고 사는 언더웨어·파자마 팝업</b>이고, "
             "용산 물음표 상점은 <b>크리스마스 한정 굿즈를 고르는 기프트숍</b>이었습니다. 물음표 상점은 12월 27일(일)에 마감했고, 성수 베리시 X 헬로키티 팝업만 12월 31일(목)까지 문을 엽니다.</p>")
    body += callout("<b>12.27 마감</b> — 용산 산리오 물음표 상점은 12월 27일(일)에 마감했습니다. 성수 베리시 X 헬로키티 팝업은 12월 31일(목)까지 운영합니다.")
    body += callout("<b>12.29 오늘 11:00 오픈</b> — 아드바크(AARDVARK) × 헬로키티 뜨개 컬렉션이 29CM 29에디션에서 단독으로 열립니다. 기획전은 2027년 1월 10일까지이고 전 상품 5% 할인, 1차 입고 수량 한정입니다.")
    body += callout("<b>12.30 기준</b> — 아드바크 × 헬로키티 뜨개 컬렉션은 29CM 29에디션에서 2027년 1월 10일까지 진행 중입니다(전 상품 5% 할인, 1차 입고 수량 한정). 성수 베리시 X 헬로키티 팝업은 내일 12월 31일(목) 마감입니다.")
    body += callout("<b>12.31 오늘 마감</b> — 성수 베리시 X 헬로키티 팝업(11:00~22:00), 스타벅스 코리아 헬로키티 프로모션, 바잇미 X 산리오캐릭터즈 부산 팝업이 모두 오늘 12월 31일(목) 마감입니다. 아드바크 × 헬로키티 뜨개 컬렉션은 29CM 29에디션에서 2027년 1월 10일까지 진행 중입니다(전 상품 5% 할인, 1차 입고 수량 한정).")

    body += callout("<b>1.1 기준</b> — 성수 베리시 X 헬로키티 팝업, 스타벅스 코리아 헬로키티 프로모션, 바잇미 X 산리오캐릭터즈 부산 팝업은 12월 31일(목)로 모두 마감했습니다. 남은 팝업은 <b>아드바크 × 헬로키티 뜨개 컬렉션</b>(29CM 29에디션·2027년 1월 10일까지·전 상품 5% 할인)과 <b>TOP TOY 롯데월드몰 팝업</b>(헬로키티 센추리 웨딩·2027년 1월 3일(일)까지·입장 무료)입니다.")
    body += callout("<b>1.2 기준</b> — 남은 팝업은 <b>TOP TOY 롯데월드몰 팝업</b>(헬로키티 센추리 웨딩·2027년 1월 3일(일)까지·롯데월드몰 1층 아트리움·입장 무료·10:30~22:00)과 <b>아드바크 × 헬로키티 뜨개 컬렉션</b>(29CM 29에디션·2027년 1월 10일(일)까지·전 상품 5% 할인)입니다. TOP TOY는 내일 1월 3일(일)이 마지막 날입니다. 일본 팝업은 하루히 X 산리오 캐릭터즈(유라쿠초 마루이·1월 10일까지), 팝인샌드 X 헬로키티 요코하마(1월 11일까지), B.LEAGUE and ST TOKYO 팝업(1월 11일까지)이 남아 있습니다.")
    body += "<h2>성수 베리시 X 헬로키티 팝업</h2>"
    body += table(["항목", "내용"], [[k, spec(p1, k)] for k in ["기간", "장소", "운영 시간", "입장", "판매", "가격", "혜택"]])
    body += "<h3>방문 전 체크</h3><ul>"
    body += "<li>예약 없이 현장 입장입니다. 매일 11:00에 열고 22:00에 닫습니다.</li>"
    body += "<li>KREAM에서 품절된 파우치·파자마·타월 로브는 매장 재고를 직접 확인하는 편이 빠릅니다.</li>"
    body += "<li>6만 원 이상 구매하면 프리미엄 패키징과 럭키 운세 카드를 줍니다. 당일 구매 영수증 기준.</li>"
    body += "<li>명동·신제주 매장은 구매 혜택만 운영하고, 팝업은 성수 서연무장점 단독입니다.</li></ul>"
    body += callout("<b>실물 확인이 핵심</b> — 코튼 파자마 세트는 리뷰에 “S도 크다”는 평이 있습니다. 사이즈가 고민되면 매장에서 입어 보세요.")

    body += "<h2>용산 산리오캐릭터즈 물음표 상점</h2>"
    body += table(["항목", "내용"], [[k, spec(p2, k)] for k in ["기간", "장소", "운영 시간", "입장", "구성", "증정"]])
    body += "<h3>방문 전 체크</h3><ul>"
    body += "<li>주말·공휴일은 네이버 사전예약이 먼저입니다. 1인 최대 2명까지 예약됩니다.</li>"
    body += "<li>평일은 현장 웨이팅이고, 접수는 매일 09:30부터. 10:30 이전에는 테이스트파크 6F 통로에서 받습니다.</li>"
    body += "<li>호출 후 10분 안에 입장해야 하고, 매장은 현금을 받지 않습니다.</li>"
    body += "<li>크리스마스 한정 굿즈·스티커 19종 픽앤믹스, 럭키백 59,000원, 일일 선착순 1,000명 크리스마스 머리띠가 준비돼 있습니다.</li></ul>"
    body += callout("<b>12월 17일 아이파크몰 발표</b> — 용산 물음표 상점의 누적 실구매 고객은 3만여 명, 하루 평균 1,300여 명이 구매하고 있습니다. "
                    "4층 더 가든에는 대형 헬로키티 에어벌룬이 설치돼 있고, 3층 위시 온 더 스크린(1만 6천여 명 참여)과 산리오 네컷사진(1만 7천여 명)도 함께 운영 중입니다.")

    body += cp_block(
        "팝업 굿즈를 놓쳤을 때 — 쿠팡 4종",
        "물음표 상점 굿즈는 현장에서 고르는 재미가 있지만, 멀어서 못 가거나 원하는 품목이 품절이면 방법이 없습니다. 같은 산리오 라인에서 상시 판매 중인 쿠팡 상품 4종을 대안으로 모았습니다.",
        [
            ("cp-sanrio-flat-pouch", "정가 10,000원 → 7,310원 (26% 할인) · 플랫 파우치"),
            ("cp-lucatan-figure-keyring", "정가 13,900원 → 6,840원 (50% 할인) · 피규어 키링"),
            ("cp-sanrio-diary-mirror-comb", "17,800원 · 다이어리형 케이스 + 거울 + 빗 세트"),
        ],
        ["cp-sanrio-flat-pouch", "cp-lucatan-figure-keyring", "cp-sanrio-diary-mirror-comb", "cp-kitty-christmas-ornament"])

    body += "<h2>1.2 기준 남은 팝업 — TOP TOY 롯데월드몰 1.3 마감 · 아드바크 29CM</h2>"
    body += steps([
        "성수 베리시 X 헬로키티 팝업, 스타벅스 코리아 헬로키티 프로모션, 바잇미 X 산리오캐릭터즈 부산 팝업은 12월 31일(목)로 모두 마감했습니다.",
        "TOP TOY 롯데월드몰 팝업(헬로키티 센추리 웨딩)은 2027년 1월 3일(일)까지 롯데월드몰 1층 아트리움에서 엽니다. 입장 무료, 운영 시간은 10:30~22:00이고 회차별 한정 수량 추첨 판매입니다. 내일이 마지막 날입니다.",
        "아드바크 × 헬로키티 뜨개 컬렉션은 29CM 29에디션에서 2027년 1월 10일(일)까지 진행합니다. 전 상품 5% 할인, 1차 입고 수량 한정입니다.",
        "일본 팝업은 하루히 X 산리오 캐릭터즈(유라쿠초 마루이, 1월 10일까지), 팝인샌드 X 헬로키티 요코하마(1월 11일까지), B.LEAGUE and ST TOKYO 팝업(1월 11일까지)이 남아 있습니다.",
    ])
    body += note_box("일정·증정은 2026.12.12 확인 기준이며 현장 상황에 따라 조기 종료될 수 있습니다. 방문 현황은 2026.12.17 아이파크몰 발표(뉴시스 보도) 기준입니다. "
                     "품절 안내는 산리오 @sanrio_q_official 공지를 확인하세요.")
    return dict(
        slug="popup", num="03", kick="팝업 체크리스트", upd="2027-01-02", extra=" · 방문 현황 12.17 발표 · 물음표 상점 12.27 마감 · 베리시·스타벅스·바잇미 12.31 마감 · 1.2 기준 TOP TOY 롯데월드몰 1.3 마감 임박·아드바크 29CM 1.10 진행 중",
        h1="성수·용산 키티 팝업 2곳 방문 체크리스트",
        seo_title="성수·용산 키티 팝업 2곳 방문 체크리스트 (기간·예약·혜택)",
        desc="성수 베리시 X 헬로키티 팝업과 용산 산리오 물음표 상점의 기간·운영 시간·입장 방식·혜택을 2026년 12월 12일 기준으로 비교하고, 12월 17일 아이파크몰 발표 방문 현황을 덧붙였습니다.",
        lead=("성수 베리시 X 헬로키티 팝업과 용산 산리오 물음표 상점. 두 곳의 기간·운영 시간·입장 방식·혜택을 나란히 놓고, "
              "헛걸음하지 않게 준비물과 방문 순서만 추렸습니다."),
        hero=img(p2), hero_credit=credit(p2), body=body)


# ---------------------------------------------------------------- 04 선물
GIFT_BUDGET = {
    "1만 원 이하": ["cshop-sticker-bongbong-drop", "cshop-socks-winter-bed-sanrio", "cshop-keyring-bee-costume-kitty",
                    "cshop-cup-straw-kitty-250", "cshop-keyring-waterball-kitty", "cshop-socks-junior-5set-sanrio"],
    "1만~1만 5천 원": ["cshop-wallet-pocket-sanrio", "cshop-lunchbox-kitty", "cshop-comb-folding-mirror-kitty",
                        "cshop-wallet-coin-silicone-kitty", "cshop-pouch-gold-charm-kitty", "cshop-bottle-one-touch-480",
                        "cshop-doll-princess-keyring"],
    "1만 5천~2만 원": ["cshop-griptok-bath-kitty-magsafe", "cshop-wallet-roomtour-kitty-magsafe",
                        "cshop-wallet-card-heartpop-kitty", "cshop-towel-bath-summer-days", "cshop-griptok-magsafe-kitty",
                        "cshop-bag-mini-strap-ready", "cshop-griptok-wink-kitty-magsafe"],
}


def page_gift_budget():
    total = sum(len(v) for v in GIFT_BUDGET.values())
    body = ""
    body += "<h2 class=\"first\">예산별로 고르는 %d종</h2>" % total
    body += ("<p>연말 선물로 부담 없는 1~2만 원대 키티 상품만 모았습니다. 대부분 배송비가 따로 붙으니 "
             "<b>상품 가격 + 배송비</b>로 총액을 계산해 예산별로 나누세요. 가격은 2026.12.17 크리에이터샵 표시가 기준.</p>")
    for k, ids in GIFT_BUDGET.items():
        rows = []
        for i in ids:
            it = BY[i]
            rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(ship(it) or "-", "mu"), td(discount(it) or "-", "mu")])
        body += "<h3>%s · %d종</h3>" % (k, len(rows))
        body += table(["상품", "가격", "배송비", "정가·할인"], rows)
    body += callout("<b>배송비 주의</b> — 같은 크리에이터샵이라도 상품마다 배송비가 2,500원·3,000원·3,500원·무료로 다릅니다. "
                    "장바구니에서 합배송이 되는지 결제 직전에 확인하세요.")

    body += "<h2>에디터 3픽</h2>"
    body += picks([
        ("cshop-wallet-roomtour-kitty-magsafe", "정가 25,000원 → 15,900원 · 배송비 3,000원", "1만 5천 원대"),
        ("cshop-griptok-bath-kitty-magsafe", "정가 24,000원 → 15,400원 · 배송비 3,000원", "그립톡"),
        ("cshop-keyring-waterball-kitty", "8,900원 (정가 9,900원, 10% 할인) · 배송비 3,500원", "1만 원 이하"),
    ])

    body += cp_block(
        "쿠팡에서 2만 원 이하 20종",
        "크리에이터샵과 별개로, 쿠팡에서 2만 원 아래로 살 수 있는 키티 상품 20종입니다. 가격이 낮은 순서로 놓았습니다. "
        "같은 쿠팡이라도 판매자가 상품마다 달라 배송비와 도착일이 갈리니, 결제 화면의 총액으로 비교하세요.",
        [
            ("cp-atess-hand-cream-3", "정가 12,900원 → 9,900원 (23% 할인) · 핸드크림 50ml 3개"),
            ("cp-kitty-lid-mug", "정가 18,500원 → 12,900원 (30% 할인) · 뚜껑 머그컵"),
            ("cp-motemote-sanrio-note-b5", "3,060원 · B5 노트"),
        ],
        ["cp-sanrio-cable-protector", "cp-motemote-sanrio-note-b5", "cp-kitty-squishy", "cp-kitty-glassdeco-winter",
         "cp-lucatan-figure-keyring", "cp-sanrio-2027-desktop-calendar", "cp-sanrio-flat-pouch", "cp-kitty-pen-holder",
         "cp-sanrio-mini-2drawer", "cp-duroma-keycap-keyring", "cp-kitty-phone-stand", "cp-dainiz-cereal-bowl",
         "cp-kitty-moodlight-tv", "cp-atess-hand-cream-3", "cp-atess-sanrio-lipcare", "cp-sanrio-hair-brush",
         "cp-kitty-hand-towel-4", "cp-kitty-travel-cup", "cp-kitty-lid-mug", "cp-sanrio-knee-blanket"],
        foot="쿠팡 판매가는 판매자·옵션·쿠폰에 따라 자주 바뀝니다. 위 표의 가격은 각 상품 페이지에서 확인한 표시가이고, 배송비는 별도로 붙을 수 있습니다.")

    body += "<h2>선물 고르는 순서</h2>"
    body += steps([
        "배송비부터 더하세요. 1만 원 이하 상품 대부분이 배송비 3,000~3,500원이라 <b>총액이 한 단계 올라갑니다</b>.",
        "무료배송 상품을 섞으면 같은 예산에서 한 개 더 고릅니다. 포켓지갑 10,900원, 제니 슬리퍼 12,000원, 스텐 텀블러 21,600원이 무료배송.",
        "받는 사람이 쓰는 물건인지 봅니다. 카드지갑·그립톡은 기기와 카드 수납 방식을, 양말은 사이즈를 확인하세요.",
        "2만 원을 넘는 상품(텀블러 21,600원·카드지갑 22,000원대)은 이 가이드에서 뺐습니다. 예산이 늘면 허브 목록에서 고르세요.",
    ])
    body += note_box("가격·배송비·할인은 2026.12.17 네이버 크리에이터샵(오늘의키티) 공개 페이지 기준입니다. "
                     "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립되고, 가격은 원래 판매처와 같습니다.")
    return dict(
        slug="gift-budget", num="04", kick="2만 원 이하 선물",
        h1="1~2만 원대 키티 선물 베스트 — 배송비까지 더한 %d종" % total,
        seo_title="1~2만 원대 키티 선물 베스트 (배송비 포함 총액 비교)",
        desc="1만 원 이하부터 2만 원까지, 크리에이터샵 키티 선물 %d종을 배송비까지 더한 총액으로 비교했습니다. 카드지갑·그립톡·키링·수면양말 가격과 정가 할인 정리." % total,
        lead=("연말 선물 예산 1~2만 원. 카드지갑·그립톡부터 키링·수면양말까지 %d종을 골라 상품 가격과 배송비를 함께 적었습니다. "
              "1만 원짜리 선물도 배송비를 더하면 총액이 달라지니, 결제 전에 표의 배송비 열을 먼저 보세요.") % total,
        hero=img(BY["cshop-wallet-roomtour-kitty-magsafe"]), hero_credit=credit(BY["cshop-wallet-roomtour-kitty-magsafe"]), body=body,
        upd="2026-12-17", extra=" · 쿠팡 상품 12.12 확인")


# ---------------------------------------------------------------- 05 맥세이프
MAGSAFE_GRIP = ["cshop-griptok-bath-kitty-magsafe", "cshop-griptok-magsafe-kitty", "cshop-griptok-wink-kitty-magsafe", "cshop-griptok-bear-kitty-magsafe"]
MAGSAFE_WALLET = ["cshop-wallet-roomtour-kitty-magsafe", "cshop-wallet-card-heartpop-kitty", "cshop-wallet-cutie-kitty-magsafe",
                  "cshop-wallet-card-hearttogether-kitty", "cshop-wallet-card-hipop-kitty", "cshop-wallet-card-attention-kitty"]
MAGSAFE_CASE = ["cshop-case-card-magsafe-kitty", "cshop-case-iphone16-pro-kitty"]


def cmp_table(ids):
    rows = []
    for i in ids:
        it = BY[i]
        rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(discount(it) or "-", "mu"), td(ship(it) or "-", "mu")])
    return table(["상품", "가격", "정가·할인", "배송비"], rows)


def page_magsafe():
    body = ""
    body += "<h2 class=\"first\">맥세이프 그립톡 %d종</h2>" % len(MAGSAFE_GRIP)
    body += ("<p>이름이나 상품명에 <b>맥세이프</b> 표기가 있는 그립톡만 골랐습니다. 표기가 없는 그립톡(스위머 14,800원)은 제외. "
             "가격이 낮은 순서로 놓았습니다.</p>")
    body += cmp_table(MAGSAFE_GRIP)
    body += "<h2>맥세이프 카드지갑 %d종</h2>" % len(MAGSAFE_WALLET)
    body += ("<p>카드지갑은 15,900원대와 21,900~23,900원대, 두 갈래. 정가 할인 폭이 큰 쪽은 15,900원대(정가 25,000원, 36% 할인)입니다.</p>")
    body += cmp_table(MAGSAFE_WALLET)
    body += "<h2>케이스 %d종</h2>" % len(MAGSAFE_CASE)
    body += ("<p>빼꼼 키티는 카드지갑이 붙은 케이스이고, 아이폰16 프로 케이스는 기종이 이름에 고정돼 있습니다. "
             "카드만 붙이는 카드지갑과 이름이 비슷하니 상품명을 끝까지 읽으세요.</p>")
    body += cmp_table(MAGSAFE_CASE)
    body += callout("<b>카드지갑 케이스 ≠ 카드지갑</b> — 빼꼼 키티 맥세이프 카드지갑 케이스(22,000원)는 케이스에 카드지갑이 붙은 형태. "
                    "카드만 붙이는 카드지갑(15,900원대)과 다른 상품입니다.")

    body += "<h2>에디터 3픽</h2>"
    body += picks([
        ("cshop-griptok-magsafe-kitty", "18,400원 (정가 21,400원, 14% 할인) · 배송비 3,000원", "그립톡"),
        ("cshop-case-card-magsafe-kitty", "22,000원 · 배송비 3,000원 · 범퍼 카드지갑 일체형", "카드지갑 케이스"),
        ("cshop-wallet-roomtour-kitty-magsafe", "15,900원 (정가 25,000원, 36% 할인) · 6종 중 선택", "가장 낮은 카드지갑"),
    ])

    body += cp_block(
        "쿠팡에서 보는 아이폰 주변기기 7종",
        "크리에이터샵 그립톡·카드지갑과 별개로, 쿠팡에서 바로 살 수 있는 아이폰 주변기기입니다. 케이스·거치대·필름처럼 폰에 붙는 물건과 워치 줄까지 한 표에 놓았습니다. "
        "가격 할인 폭이 큰 쪽은 케이스(정가 61,100원 → 17,890원)와 필름(정가 27,800원 → 9,900원)입니다.",
        [
            ("cp-sanrio-magsafe-case", "정가 61,100원 → 17,890원 (70% 할인) · 맥세이프 마그네틱 케이스"),
            ("cp-tyreus-kitty-glass-film", "정가 27,800원 → 9,900원 (64% 할인) · 지문방지 강화유리"),
            ("cp-kitty-watch-dock", "16,800원 · 애플워치 충전 거치대"),
        ],
        ["cp-sanrio-magsafe-case", "cp-tyreus-kitty-glass-film", "cp-kitty-watch-dock", "cp-kitty-watch-strap",
         "cp-kitty-phone-stand", "cp-sanrio-magsafe-powerbank", "cp-sanrio-cable-protector"],
        foot="필름은 상품명에 적힌 기종을 먼저 보세요. TYREUS 필름은 아이폰17프로맥스 호환으로 표기돼 있고, 케이스는 산리오캐릭터즈 맥세이프 마그네틱입니다.")

    body += "<h2>고르는 순서</h2>"
    body += steps([
        "<b>기종</b> — 케이스는 상품명에 적힌 기종을 먼저 봅니다. 아이폰16 프로 케이스 18,900원은 이름에 기종이 고정돼 있고, 카드지갑 케이스는 상품명에 아이폰·갤럭시 6종.",
        "<b>붙이는 방식</b> — 그립톡과 카드지갑은 이름에 맥세이프가 있는지로 구분합니다. 카드지갑은 15,900원(룸투어·하트팝)과 21,900~23,900원(큐티·하트투게더·히팝·어텐션)으로 나뉩니다.",
        "<b>총액</b> — 모든 상품 배송비가 3,000원입니다. 15,900원 카드지갑은 결제액 18,900원, 22,000원 케이스는 25,000원으로 계산하세요.",
        "<b>할인 폭</b> — 정가 25,000원에서 36% 내려온 카드지갑이 이 표에서 할인 폭이 가장 큽니다.",
    ])
    body += note_box("가격·정가·할인·배송비는 2026.12.17 네이버 크리에이터샵(오늘의키티) 공개 페이지 기준입니다. 표시가는 판매처 사정에 따라 바뀔 수 있습니다.")
    return dict(
        slug="magsafe", num="05", kick="맥세이프 비교",
        h1="아이폰·맥세이프 키티 그립톡·카드지갑 비교 — 12종 가격표",
        seo_title="아이폰 맥세이프 키티 그립톡·카드지갑 비교 (12종 가격·배송비)",
        desc="크리에이터샵에서 판매 중인 맥세이프 키티 그립톡 4종, 카드지갑 6종, 케이스 2종의 가격과 정가 할인, 배송비를 2026년 12월 17일 기준으로 비교했습니다.",
        lead=("아이폰 뒤에 붙이는 키티 액세서리를 그립톡·카드지갑·케이스로 나눠 비교했습니다. 같은 크리에이터샵 상품이라도 "
              "정가 할인 폭과 배송비가 달라, 결제액은 표 순서와 같지 않을 수 있으니 결제 직전 금액을 확인하세요."),
        hero=img(BY["cshop-griptok-magsafe-kitty"]), hero_credit=credit(BY["cshop-griptok-magsafe-kitty"]), body=body,
        upd="2026-12-17", extra=" · 쿠팡 상품 12.12 확인")


# ---------------------------------------------------------------- 06 일본
JAPAN_ORDER = ["uniqlo-ut-hello-kitty", "casetify-hello-kitty-y2k", "global-mezzo-piano-sanrio",
               "global-ojaga-leather", "urban-sophistication-hello-kitty", "global-avail-sanrio"]


def page_japan_dec():
    body = ""
    body += "<h2 class=\"first\">12월 일본 발매 캘린더</h2>"
    rows = []
    for i in JAPAN_ORDER:
        it = BY[i]
        rows.append([td((it.get("date") or "").replace("-", ".")[5:], "pr"), td(it["title"], "nm"),
                     td(price(it), "pr"), td(spec(it, "판매처") or it.get("store") or "-", "mu")])
    body += ("<p>12월 초 일본에서 열린 키티 신상 6건을 발매일 순으로 정리하고, 12월 중순 추가 발매분을 뒤에 붙였습니다. 국내 정식 출시가 확인된 상품은 없으니 "
             "<b>일본 판매처와 엔화 가격</b>을 그대로 봐 주세요.</p>")
    body += table(["발매", "상품", "가격", "판매처"], rows)

    body += "<h2>메조피아노 X 산리오캐릭터즈 2차</h2>"
    mezzo = BY["global-mezzo-piano-sanrio"]
    body += table(["항목", "내용"], [[k, v] for k, v in mezzo["specs"]])
    body += ("<p>12월 10일 산리오 온라인숍에서 발매됐고, 발매 첫날은 Sanrio+ 단계별 우선 판매입니다. "
             "마스코트홀더 3,696엔, 키홀더·플랫 파우치 1,793엔, 토트백 2,970엔이고 앞머리 클립은 12월 11일부터 순차 발매. "
             "구매 수량 제한이 있고 일부 점포·아울렛은 취급하지 않습니다.</p>")

    body += "<h2>OJAGA DESIGN X 헬로키티 레더 24종</h2>"
    ojaga = BY["global-ojaga-leather"]
    body += table(["항목", "내용"], [[k, v] for k, v in ojaga["specs"]])
    body += ("<p>12월 10일부터 히키다시 스토어에서 예약을 받습니다. 도쿄 다치카와 공방에서 만드는 수제 소가죽이라 색상별 수량이 적고, "
             "발송은 2027년 2월 상순부터 순차적. 연말 선물로는 쓸 수 없는 일정입니다.</p>")

    body += "<h2>같은 주에 나온 나머지 4건</h2>"
    rest = []
    for i in ["uniqlo-ut-hello-kitty", "casetify-hello-kitty-y2k", "urban-sophistication-hello-kitty", "global-avail-sanrio"]:
        it = BY[i]
        rest.append([td(it["title"], "nm"), td(price(it), "pr"), td(it.get("date_label") or "", "mu"), td(it.get("subtitle") or "", "mu")])
    body += table(["상품", "가격", "일정", "특징"], rest)

    body += "<h2>12월 중순~하순 추가 발매 (12.16~12.27)</h2>"
    late_items = ["global-9090girl-kitty-2nd", "jp-shimamura-happybag-kitty-6set", "jp-shimamura-milky-candy-pouch",
                  "jp-sanrio-house-mystars", "jp-sanrio-winter-angel", "jp-chocoball-sanrio",
                  "jp-heralbony-puroland-wear", "jp-avail-fukubukuro-2027", "jp-cvs-kitty-omamori-charm-2026",
                  "jp-ballchain-70s-kitty", "jp-donki-kitty-travel-items", "jp-vis-kitty-tweed-face-pouch",
                  "jp-manekineko-design-2026", "jp-cherry-rouge-design-2026",
                  "jp-shirohato-kitty-bra-shorts", "jp-econeco-kitty-collab", "jp-shobido-card-case-2026",
                  "jp-sega-yumyum-mart-snack", "jp-ftoys-idol-omamori-keychain", "jp-bandai-ouen-potato-stick",
                  "jp-asknowas-pet-walking-bag", "jp-morimoto-lame-gamaguchi", "jp-bleague-sanrio-collab-2026",
                  "jp-vis-kitty-tweed-bag-2026", "jp-lolita-mascot-collection-2026", "jp-candy-pouch-silicone-2026",
                  "jp-takaratomy-micropets-kitty", "jp-bandai-kawaii-closet-kitty-vol1",
                  "jp-takaratomy-placomic-sanrio-2026", "jp-shimamura-honda-jacket-2026",
                  "jp-awaji-kitty-xmas-2026", "jp-bsp-photoframe-figure-kitty",
                  "jp-otonamuse-2027-02-kinokuniya-tote", "jp-sega-mezzopiano-kitty-plush"]
    late_rows = []
    def _mmdd(it):
        label = it.get("date_label") or ""
        if "하순" in label:
            return "12.25", "12월 하순"
        m = re.search(r"(\d{1,2}\.\d{1,2})", label)
        mm = m.group(1) if m else (it.get("date") or "").replace("-", ".")[5:]
        return mm, mm
    for i in late_items:
        it = BY[i]
        mm, mm_label = _mmdd(it)
        late_rows.append((mm, [td(mm_label, "pr"), td(it["title"], "nm"),
                               td(price(it), "pr"), td(spec(it, "판매처") or it.get("store") or "-", "mu")]))
    kd = [i for i in BY if i.startswith("jp-kiddyland-etoile-")]
    if kd:
        late_rows.append(("12.18", [td("12.18", "pr"), td("헬로키티 × 에투알 에 그리오트 %d종" % len(kd), "nm"),
                                     td("660~3,960엔", "pr"), td("키디랜드 24개 매장 · 하라주쿠 키디랜드 온라인", "mu")]))
    late_rows.sort(key=lambda r: (int(r[0].split(".")[0]), int(r[0].split(".")[1])))
    body += table(["발매", "상품", "가격", "판매처"], [r[1] for r in late_rows])
    body += ("<p>12월 16일부터 26일 사이에 추가로 확인된 일본 발매분입니다. 12월 18일부터 퓨어로랜드 3층 엔트런스 왜건에서 "
             "헤랄보니 의상(헬로키티 × 헤랄보니 티셔츠·파커)이, 키디랜드 24개 매장과 하라주쿠 키디랜드 온라인에서 "
             "에투알 에 그리오트 컬렉션이 판매 중이고, 12월 19일부터는 전국 아베일 매장에서 산리오캐릭터즈 복주머니가, "
             "일본 편의점 4사에서 お守り風チャーム이, Ball&Chain KOBE에서 70s HELLO KITTY 컬렉션이 판매를 시작했습니다. "
             "돈키호테 트래블 아이템 3종은 12월 20일부터 순차 발매 중입니다. "
             "12월 16일 공개된 SHIROHATO 노와이어 브라·쇼츠 세트(각 2,970엔), ECONECO 봉제인형·마스코트 참(1,980~3,960엔), "
             "쇼비도 SA 카드케이스(각 2,200엔)와 12월 17~18일 공개된 세가 페이브 Kawaii YumYum MART 스낵(각 1,980엔), "
             "에프토이즈 키미니무츄☆아이돌 오마모리풍 키홀더(각 385엔)도 발매 중입니다. "
             "12월 21일에는 반다이 키미오오엔! 포테토스틱(181엔)이 발매됐고, 12월 22일에는 반다이 스피리츠 포토프레임 피규어 ~헬로키티~(약 12cm)가 전국 게임센터에 순차 등장했습니다. "
             "12월 23일에는 산리오 캐릭터즈 로리타 마스코트 컬렉션(전 8종, 각 2,530엔)과 실리콘 캔디 포치(전 3종, 각 2,200엔)가 나왔고, "
             "12월 24일에는 AS KNOW AS plus 산책 가방(각 4,950엔)·시크릿 치비토모(각 946엔)·VIS 트위드 라인이 나왔습니다. "
             "12월 25일에는 otona MUSE 2027년 2월호 부록 키노쿠니야 토트백(1,890엔)·세가 mezzo piano 봉제인형이 나왔고, "
             "12월 하순에는 모리모토산교 라메가마구치(각 770엔)가 나오며, 12월 26일에는 B.LEAGUE 콜라보 굿즈가 and ST TOKYO 팝업에서 먼저 판매를 시작했고 "
             "다카라토미 마이크로펫(전 4종, 각 3,300엔)·반다이 Kawaii Closet HELLO KITTY vol.1(전 10종+시크릿, 각 1,760엔)·타카라토미 플라코믹(전 4종, 각 1,628엔)·시마무라파크 산리오×HONDA 자켓(15:00, M/L/LL, 각 10,670엔)이 12월 26일 발매됐습니다. "
             "산리오 12월 4주차 신상(마네키네코·사쿠란보 루주·시크릿 치비토모)과 2027년 복주머니는 아래에 따로 정리했습니다. 가격은 세금 포함 엔화입니다.</p>")
    body += callout("<b>12.27 마감 — 아와지 캠페인 18:00 종료</b> — 아와지섬 AWAJI HELLO KITTY APPLE LAND 공식 온라인숍 크리스마스 캠페인은 12월 27일(일) 18:00(JST)에 끝났습니다. "
                    "헬로키티 스위츠 마켓 나고야(마츠자쿠야 나고야점 본관 7층)는 12월 30일(수)까지 열고, 마지막 날은 17:00에 닫습니다. "
                    "12월 26일에는 다카라토미 마이크로펫 산리오캐릭터즈 헬로키티(전 4종, 각 3,300엔)가 전국 장난감 전문점·타카라토미 몰 등에서 순차 발매됐고, "
                    "같은 날 GR8에서 <b>HIROSHI NAGAI × HELLO KITTY</b> 신작(리본 쿠션 각 9,900엔·L/S TEE 각 11,000엔·스티커 세트 1,980엔)이 선행 발매됐고, "
                    "<b>SAN HIDEAKI MIHARA × HELLO KITTY</b> 메일형 가죽지갑 컬렉션(19,800~35,200엔)과 <b>ear PAPILLONNER × 헬로키티</b> 수지 부품 토트백(11,000~18,700엔)도 판매 중입니다. "
                    "반다이 Kawaii Closet HELLO KITTY vol.1(전 10종+시크릿 1종, 각 1,760엔)과 타카라토미 플라코믹 산리오 캐릭터즈(전 4종, 각 1,628엔)도 나왔습니다. "
                    "15:00에는 시마무라파크 온라인스토어에서 산리오×HONDA 자켓(HONDA×HELLO KITTY 핑크·HONDA×KUROMI 레드, M/L/LL, 각 10,670엔)이 발매됐고, "
                    "B.LEAGUE × 산리오 캐릭터즈 콜라보 굿즈(550~2,980엔)도 and ST TOKYO 팝업(1월 11일까지)에서 선행 판매를 시작했습니다. "
                    "산리오 2027 복주머니는 온라인 주문분이 12월 25일부터 순차 발송 중이고, 매장 예약분 수령은 12월 26일부터 시작됐습니다. "
                    "12월 25일에는 otona MUSE 2027년 2월호 부록 키노쿠니야 × 헬로키티 쇼핑 토트백(1,890엔)과 세가 mezzo piano × 헬로키티 봉제인형(게임센터 경품)이 나왔고, "
                    "유라쿠초 마루이 8층에서는 <b>하루히 × 산리오 캐릭터즈 팝업</b>(12.25~2027.1.10, 11:00~19:00, 입장 무료)이 열려 있습니다. 하루히×헬로키티 아크릴 스탠드 2,200엔 등 550~3,080엔이고, 12.25·26 일부 시간대는 LINE 사전예약제였습니다. "
                    "산리오 윈터엔젤 디자인 시리즈 8종은 직영점·백화점 코너 판매가 12월 20일에, 온라인숍 판매가 12월 23일에 끝났습니다. "
                    "반다이 스피리츠 포토프레임 피규어 ~헬로키티~(전 1종, 약 12cm)는 12월 23일부터 전국 게임센터·온라인 크레인에 순차 등장 중이고, "
                    "돈키호테 한정 산리오캐릭터즈 트래블 아이템 3종(수하물 커버 3,959엔·네임태그 1,099엔·3WAY 담요 2,199엔)은 12월 20일부터 순차 발매 중이며, 지역·점포별 입고 시기가 다릅니다. "
                    "아베일 복주머니 30종은 12월 19일부터 매장 판매 중이고, 9090girl 2차는 매장 15곳과 팝업 2곳·도쿄점에서 판매 중입니다. "
                    "일본 편의점 4사의 お守り風チャーム(전 8종, 각 792엔)과 Ball&Chain KOBE의 70s HELLO KITTY 컬렉션도 12월 19일부터 판매 중입니다.")

    body += "<h2>12월 넷째 주 신상 (12.24 발매)</h2>"
    body += ("<p>산리오가 12월 4주차 신상으로 공개한 직영점·온라인숍 정품 3개 시리즈입니다. 모두 12월 24일(목) 발매이고, 온라인숍은 같은 날 9:30에 상품이 열리고 10:00에 판매를 시작합니다. "
             "일부 점포·아울렛·산리오카페는 취급하지 않습니다.</p>")
    week4 = ["jp-manekineko-design-2026", "jp-cherry-rouge-design-2026", "jp-chibitomo-secret-keychain-2026"]
    rows4 = []
    for i in week4:
        it = BY[i]
        rows4.append([td(it["title"], "nm"), td(price(it), "pr"),
                      td(re.sub(r"\s*·\s*D-\d+", "", it.get("date_label") or ""), "mu"),
                      td(it.get("subtitle") or "", "mu")])
    body += table(["상품", "가격", "일정", "특징"], rows4)
    body += ("<p><b>마네키네코 디자인 시리즈</b>는 행운의 마네키네코를 파스텔과 프릴로 풀어낸 라인입니다. 헬로키티 봉제인형이 3,696엔, 마스코트홀더(전 6종) 2,497엔, 백 참(전 6종) 990엔, 씰 440엔, 캐릭터형 킨차쿠(전 3종) 1,650엔입니다. "
             "<b>사쿠란보 루주 디자인 시리즈</b>는 다크 체리 컬러 원피스로 꾸민 라인으로, 마스코트홀더(전 6종) 2,497엔부터 스티커 세트 693엔까지 7종입니다. "
             "같은 날 <b>시크릿 치비토모 시리즈</b>(着物·縁起物·まねき猫, 각 946엔)도 나옵니다. 가격은 세금 포함 엔화입니다.</p>")
    body += callout("<b>산리오 2027 복주머니</b> — 헬로키티 포함 7캐릭터, 각 4,990엔. 예약은 12월 1일~13일로 끝났고, "
                    "매장 예약분은 12월 26일(토)부터 수령, 온라인 주문분은 12월 25일(금)부터 순차 발송 중입니다. "
                    "구성은 지퍼 토트백, 2027년 양(히츠지)을 안은 연도 표기 봉제인형, 마스코트홀더, 티슈박스커버, 모코모코 룸소크, 바스타올 등입니다. "
                    "1인당 캐릭터별 1개까지. 매장 예약 정원이 차지 않은 점포는 초매출 이후 판매될 수 있다고 공지돼 있습니다.")
    body += ("<p>그 밖에 12월 18일 <b>BRILMY × 헬로키티 6차 콜라보</b>(체크무늬 코스메 포치 3종·팝업 한정 2종)가 발매돼 "
             "루미네에스트 신주쿠 1층 팝업은 12월 25일 끝났고, <b>HELLO KITTY 50 ARTS BOOK</b>(4,950엔)은 "
             "이케부쿠로 PARCO 팝업(1월 11일까지)을 거쳐 12월 24일 서점에 나왔습니다. "
             "<b>B.LEAGUE × 산리오캐릭터즈</b> 굿즈(전 6아이템, 550~2,980엔)는 12월 26일부터 and ST TOKYO 팝업(1월 11일까지)에서 먼저 팝니다.</p>")

    body += "<h2>12월 28일~29일 추가 확인 — 클리카트·모치마로·AMERICAN HOLIC</h2>"
    body += ("<p>12월 29일 확인 — 12월 30일(수)이 헬로키티 스위츠 마켓 나고야 마지막 날(17:00 폐장)이고, 니토리 N+ × 헬로키티 2탄은 12월 30일(수) 13:00에 니토리넷에서 판매를 시작합니다. "
             "12월 28일에는 전국 문구 취급점에서 <b>제브라 클리카트(CLICKART) × 산리오 캐릭터즈</b> 한정 디자인 4색(각 242엔·4색 세트 968엔, 헬로키티·마이멜로디는 레드)이, "
             "전국 양판점 과자 코너에서 <b>반다이 캔디 산리오 캐릭터즈 모치마로 초코 참 &amp; 초코 마시멜로</b>(전 8종·헬로키티 1번, 각 396엔)가 발매됐습니다. "
             "같은 날 <b>아베일 × 산리오 캐릭터즈 2027 신작</b>(이치고맨 헬로키티 가마구치 지갑·딸기 아트·헬로키티 자수 풀오버)이 공개돼 2027년 1월 1일 매장 발매, 온라인 1월 4일 12:00 판매로 예고됐고, "
             "<b>타카라토미아츠 PERIHAPI! 어깨기댐 Hug. Hello Kitty and Friends PART.2</b>(전 8종·시크릿 2종, 각 1,870엔)도 12월 하순 발매 중입니다. "
             "12월 30일에는 <b>AMERICAN HOLIC × 산리오 캐릭터즈 마이멜로디 생일 컬렉션</b>(2,990~6,990엔, 헬로키티는 총무늬 스웨트·보아 파우치·토트백·슈슈 참)이 AMERICAN HOLIC 매장·STRIPE CLUB·ZOZOTOWN에서 순차 발매됩니다. "
             "2027년 1월 7일(온라인 19:00)에는 <b>AYANOKOJI × 헬로키티 70s 컬렉션</b>(가마구치 파우치 7종·사과 가방 9,955엔·가죽 지갑 22,000엔, 3,465~22,000엔)이, "
             "1월 15일에는 <b>산리오 퓨로랜드 아크릴 참 전 35종</b>(헬로키티 포함, 각 935엔)이 엔트런스 숍에서, "
             "2027년 2월 상순에는 <b>이컴 산리오 캐릭터즈 레오파드 키즈 캡 3종</b>(헬로키티 2종·쿠로미 1종, 각 1,650엔)이 발매됩니다. 가격은 세금 포함 엔화입니다.</p>")

    body += "<h2>12월 30일 오늘 — 스위츠 마켓 나고야 마감·니토리 N+ 13:00</h2>"
    body += ("<p>12월 30일(수) 기준 — 오늘이 헬로키티 스위츠 마켓 나고야 마지막 날이고 17:00에 폐장합니다(10:00~18:00 운영·입장 무료·5,500엔 이상 구매 시 오리지널 미니 자 선착순). "             "니토리 N+ × 헬로키티 2탄은 오늘 13:00에 니토리넷에서 판매를 시작하고, 매장 판매는 2027년 1월 1일(금)부터입니다. "             "니트 풀오버·기모 풀오버 3,990엔, 니트 카디건 4,990엔, 머플러 2,990엔, 바라클라바 2,490엔, 암워머·레그워머 각 1,990엔입니다. "             "같은 날 <b>AMERICAN HOLIC × 산리오 캐릭터즈 마이멜로디 생일 컬렉션</b>(2,990~6,990엔, 헬로키티는 총무늬 스웨트·보아 파우치·토트백·슈슈 참)도 AMERICAN HOLIC 매장·STRIPE CLUB·ZOZOTOWN에서 순차 발매됩니다. "             "12월 31일(목)에는 <b>베리시 X 헬로키티 성수 팝업</b>(11:00~22:00), <b>스타벅스 코리아 헬로키티 프로모션</b>(단테 텀블러 591ml 53,000원), <b>바잇미 X 산리오캐릭터즈 부산 팝업</b>이 모두 마감합니다.</p>")

    body += "<h2>12월 31일 오늘 — 연말 마감·내일 새해 발매</h2>"
    body += ("<p>12월 31일(목) 기준 — 오늘은 <b>베리시 X 헬로키티 성수 팝업</b>(11:00~22:00), <b>스타벅스 코리아 헬로키티 프로모션</b>(단테 텀블러 591ml 53,000원), "
             "<b>바잇미 X 산리오캐릭터즈 부산 팝업</b>이 모두 마감하는 날입니다. "
             "내일 2027년 1월 1일(금·공휴일)에는 <b>ROPÉ PICNIC × 헬로키티 을미년 컬렉션</b>(10종·2,200~6,490엔), <b>petit main × 산리오 캐릭터즈 을미년 컬렉션</b>(9종·550~3,520엔), "
             "<b>KEN MATSUDAIRA × HELLO KITTY 소크스</b>(시마무라 매장 선행·온라인 1.4 15:00)가 나오고, 니토리 N+ × 헬로키티 2탄은 매장 판매를 시작합니다. "
             "12월 30일 추가 확인 — <b>CLAYGE(クレージュ) × 헬로키티 클렌징 밤 2종</b>(모이스처라이징·포어스무딩 블랙, 각 95g·각 1,760엔, 한정 프래그런스 ‘リボンブーケの香り’)이 2027년 1월 8일(금) 전국 버라이어티숍·드러그스토어와 CLAYGE 공식 웹스토어에서 수량 한정으로 발매됩니다. "
             "<b>버스데이 × 산리오 캐릭터즈 유아 실리콘 식기 4종</b>(헬로키티·포무포무푸린·시나모롤, 플레이트 1,639엔·3WAY 머그 1,529엔·스푼&amp;포크 979엔·볼 1,089엔)은 2027년 1월 1일 매장 초매출, 온라인은 1월 6일 12:00부터입니다.</p>")

    body += "<h2>1월 1일 오늘 — 새해 첫날 발매·매장 판매</h2>"
    body += ("<p>2027년 1월 1일(금·공휴일) 기준 — 오늘 <b>ROPÉ PICNIC × 헬로키티 을미년 컬렉션</b>(10종·2,200~6,490엔)과 <b>petit main × 산리오 캐릭터즈 을미년 컬렉션</b>(9종·550~3,520엔)이 발매되고, "
             "<b>KEN MATSUDAIRA × HELLO KITTY 소크스</b>는 전국 시마무라 매장에서 먼저 나옵니다(온라인 시마무라 파크 1월 4일(월) 15:00). "
             "<b>버스데이 × 산리오 캐릭터즈 유아 실리콘 식기 4종</b>(979~1,639엔)은 각 매장 초매출부터(온라인 1월 6일 12:00), <b>니토리 N+ × 헬로키티 2탄</b>은 N+ 매장 판매를 시작합니다(니토리넷은 12월 30일 13:00부터). "
             "<b>유니클로 산리오캐릭터즈 베이비 파자마 3종</b>은 각 2,490엔·80~120cm로 온라인스토어 8:15부터 열고 120 사이즈는 온라인 한정입니다. "
             "<b>Sombrilla × 헬로키티 &lsquo;Vibes &amp; Glitter&rsquo; 8종</b>은 공식 온라인숍 11:00·성수 쇼룸 13:00에 열고 소프트드라이백 2종은 1월 11일(월) 발매, "
             "<b>히로시마 도쇼구 산리오캐릭터즈 오마모리 7종</b>은 9:00부터 초의 각 800엔에 수여합니다(1인 1체·현장만, 우송·예약 불가).</p>")

    body += "<h2>새해 1월 예고 — 을미년 컬렉션·니토리 N+·소크스·헤어왁스</h2>"
    body += ("<p>12월 30일(수) 13:00에는 <b>니토리 N+ × 헬로키티 2탄</b>이 니토리넷에서 판매를 시작합니다. "
             "헬로키티와 아기양 '피피'가 함께 있는 겨울 디자인으로, 매장 판매는 2027년 1월 1일(금)입니다. "
             "니트 풀오버·기모 풀오버 3,990엔, 니트 카디건 4,990엔, 머플러 2,990엔, 바라클라바 2,490엔, 암워머·레그워머 각 1,990엔입니다. "
             "2027년 1월 1일(금)에는 <b>KEN MATSUDAIRA × HELLO KITTY</b> 코라보 소크스가 전국 시마무라 매장에서 먼저 나오고(온라인 1월 4일 15:00), "
             "같은 날 <b>ROPÉ PICNIC × 헬로키티 2027 을미년(ひつじ) 컬렉션</b>(10종, 니트 6,490엔·보아 후드 5,489엔·에코백 2,200엔)과 "
             "<b>petit main × 산리오 캐릭터즈 을미년 컬렉션</b>(9종, 550~3,520엔)이 J'aDoRe JUN ONLINE·전국 petit main 매장에서 순차 발매됩니다. "
             "1월 12일(화)에는 宝島社 <b>sweet 2027년 2월호 부록</b> 마르디 메크르디 × 헬로키티 舟形 토트백·보아 포치 2점 세트(1,890엔)가 나오고, "
             "1월 15일(금)에는 <b>product × 헬로키티</b> 헤어왁스·라스팅 왁스·라스팅 오일 3종이 헤어왁스 2,178엔·라스팅 왁스 2,420엔·라스팅 오일 2,750엔으로 수량 한정 발매됩니다. "
             "1월 18일(월)에는 <b>russet × 헬로키티 컬렉션</b>(리버시블 토트·숄더·빅토트·멀티 포치·레더 백참 5종, 9,900~36,300엔)과 <b>GU × 산리오 HAPPY HEART COLLECTION</b>(헬로키티·시나모롤, 전 8종)이 나오고, "
             "1월 22일(금)에는 <b>LINE FRIENDS 15주년 × 산리오 캐릭터즈</b>(헬로키티 × 브라운, 시부야 팝업 1.22~2.8)가, "
             "1월 30일(토)에는 <b>AWAJI HELLO KITTY APPLE LAND 한정 오리지널 백 6종·핀즈 3종</b>이 판매됩니다. "
             "가격은 세금 포함 엔화입니다.</p>")

    body += "<h2>1월 2일 기준 — 1월 일정 한눈에</h2>"
    body += ("<p>2027년 1월 2일(토) 기준 — 새해 첫 주말 이후 1월 일정을 날짜순으로 정리했습니다. "
             "<b>1월 6일(수)~12일(화)</b> 프랑크 뮐러 × 헬로키티 「トノウ カーベックス ハローキティ」 한정 시계가 긴자 미츠코시 본관 1층 팝업에서 선행 판매(스테인리스 스틸 × 다이아몬드 각 25본 한정·각 267만 3,000엔), "
             "<b>1월 7일(목) 19:00</b> AYANOKOJI × 헬로키티 70's 컬렉션 온라인 판매 시작(1월 8일(금) 전 매장·3,465~22,000엔·전 9종·가마구치 사과 가방 9,955엔), "
             "<b>1월 8일(금)</b> CLAYGE × 헬로키티 클렌징 밤 2종(각 95g·각 1,760엔·수량 한정), "
             "<b>1월 10일(일)</b> 하루히 X 산리오 캐릭터즈 팝업(유라쿠초 마루이 8층·11:00~19:00)과 아드바크 × 헬로키티 뜨개 컬렉션(29CM·전 상품 5% 할인) 마감, "
             "<b>1월 11일(월)</b> 팝인샌드 X 헬로키티 요코하마와 B.LEAGUE and ST TOKYO 팝업 마감, "
             "<b>1월 12일(화)</b> sweet 2027년 2월호 부록 마르디 메크르디 × 헬로키티(1,890엔), "
             "<b>1월 15일(금)</b> product × 헬로키티 헤어왁스·라스팅 왁스·라스팅 오일 3종(2,178~2,750엔)과 산리오 퓨로랜드 아크릴 참 전 35종(각 935엔), "
             "<b>1월 18일(월)</b> russet × 헬로키티 컬렉션(9,900~36,300엔)과 GU × 산리오 캐릭터즈 HAPPY HEART COLLECTION(전 8종·990~2,990엔·1월 25일에서 1월 18일로 앞당김), "
             "<b>1월 22일(금)</b> LINE FRIENDS 15주년 × 산리오 캐릭터즈(440~2,750엔·시부야 팝업 1.22~2.8), "
             "<b>1월 30일(토)</b> AWAJI HELLO KITTY APPLE LAND 한정 백 6종·핀즈 3종(1,320~5,830엔)이 차례로 열립니다. 가격은 세금 포함 엔화입니다.</p>")

    body += "<h2>에디터 3픽</h2>"
    body += picks([
        ("global-mezzo-piano-sanrio", "마스코트홀더 3,696엔 · 키홀더·파우치 1,793엔", "12.10 발매"),
        ("global-ojaga-leather", "수제 가죽 24종 · 키캡 4,950엔부터 · 2027년 2월 발송", "12.10 예약"),
        ("casetify-hello-kitty-y2k", "케이스 6,380~15,180엔 · 액세서리 3,960~16,060엔", "12.08 세계 동시"),
    ])

    body += cp_block(
        "기다리는 동안 손에 쥘 쿠팡 대안 4종",
        "일본 발매는 예약·발송 일정이 길어 연말에 못 쓰는 상품도 있습니다. 같은 산리오 라인에서 국내 쿠팡으로 바로 받을 수 있는 4종을 골뱤습니다.",
        [
            ("cp-sanrio-diary-mirror-comb", "17,800원 · 다이어리형 케이스 + 거울 + 빗 세트"),
            ("cp-sanrio-flat-pouch", "정가 10,000원 → 7,310원 (26% 할인) · 플랫 파우치"),
            ("cp-otamatone-kitty", "24,990원 · 오타마톤 멜로디 키링 장난감"),
        ],
        ["cp-sanrio-diary-mirror-comb", "cp-sanrio-flat-pouch", "cp-otamatone-kitty", "cp-sanrio-2027-desktop-calendar"])

    body += "<h2>일본 상품 살 때 확인할 것</h2>"
    body += steps([
        "메조피아노는 <b>발매 첫날 Sanrio+ 우선 판매</b>이고 수량 제한이 있습니다. 앞머리 클립은 12.11부터 순차 발매.",
        "오자가 가죽은 <b>12.10부터 예약, 2027년 2월 상순부터 순차 발송</b>. 지금 사도 연말 선물로는 못 씁니다.",
        "아베일은 산리오 공지에 가격이 없습니다. 현지 점포에서 확인하세요.",
        "유니클로 UT는 <b>국내 정식 출시 일정이 확인되지 않았고</b>, 일본 UT 풀라인업 매장·온라인스토어에서만 판매합니다.",
    ])
    body += callout("<b>엔화 표시</b> — 표의 가격은 모두 세금 포함 엔화. 국제배송비·관세·구매대행 수수료는 포함되지 않았고, "
                    "환율에 따라 원화 결제액이 달라집니다.")
    body += note_box("산리오 재팬·CASETiFY·유니클로 UT 공지와 PR TIMES 보도자료(2026.12.07~12.12), 12월 중순 추가 발매분(2026.12.14~12.27 확인), 산리오 12월 4주차 신상 안내(2026.12.18 게시)와 12.27~28 소싱분(을미년 컬렉션·sweet 부록·russet·LINE FRIENDS·AWAJI 한정·클리카트·모치마로·PERIHAPI·AMERICAN HOLIC·아베일 2027·AYANOKOJI 70s·퓨로랜드 아크릴 참·이컴 키즈 캡)을 2026.12.29에 정리했습니다. 발매일·가격은 각 판매처 공지가 우선.")
    return dict(
        slug="japan-dec", num="06", kick="일본 12월 발매", upd="2027-01-02", extra=" · 1.2 기준 1월 일정 · 1.6 프랑크 뮐러 · 1.7 AYANOKOJI · 1.8 CLAYGE · 1.10 하루히·아드바크 마감 · 1.11 팝인샌드·B.LEAGUE 마감 · 1.12 sweet 부록 · 1.15 헤어왁스·퓨로랜드 아크릴 참 · 1.18 russet·GU · 1.22 LINE FRIENDS · 1.30 아와지", 
        h1="일본 12월 키티 신상·메조피아노 정리 — 발매일과 엔화 가격",
        seo_title="일본 12월 키티 신상 정리 (메조피아노·오자가·CASETiFY·유니클로)",
        desc="12월 일본에서 발매된 키티 신상. 메조피아노 2차 3,696엔, 오자가 레더 24종 예약, CASETiFY Y2K, 유니클로 UT 1,990엔과 12월 중순 헤랄보니·키디랜드 에투알 에 그리오트·아베일 복주머니·윈터엔젤·편의점 부적 참·Ball&Chain·돈키호테 트래블, 12월 21일 반다이 포테토스틱, 12월 22일 반다이 스피리츠 포토프레임 피규어, 12월 24일 마네키네코·사쿠란보 루주·치비토모·산책 가방, 12월 25일 otona MUSE 토트백·세가 mezzo piano 봉제인형·하루히 팝업, 12월 26일 B.LEAGUE·마이크로펫·Kawaii Closet·플라코믹·HONDA 자켓, 12월 30일 니토리 N+ 2탄, 2027년 1월 1일 ROPÉ PICNIC·petit main 을미년 컬렉션·KEN MATSUDAIRA 소크스, 1월 12일 sweet 마르디 부록, 1월 15일 product 헤어왁스, 1월 18일 russet·GU, 1월 22일 LINE FRIENDS 15주년, 1월 30일 AWAJI 한정, 2027 복주머니까지 발매일과 엔화 가격을 정리했습니다.",
        lead=("12월 초 일본에서 열린 키티 신상 6건을 발매일 순으로 정리하고 12월 중순~하순 추가 발매분과 12월 24일 신상(마네키네코·사쿠란보 루주·시크릿 치비토모·AS KNOW AS 산책 가방·VIS 트위드), 12월 25일 신상(otona MUSE 토트백·세가 mezzo piano 봉제인형)·하루히 팝업, 12월 26일 신상(마이크로펫·Kawaii Closet·플라코믹·HONDA 자켓)·B.LEAGUE, 새해 1월 예고(니토리 N+ 2탄·을미년 컬렉션·소크스·sweet 마르디 부록·product 헤어왁스·russet·GU·LINE FRIENDS·AWAJI 한정), 산리오 2027 복주머니를 뒤에 붙였습니다. 국내 정식 출시가 확인된 상품은 없으니 일본 판매처와 "
              "엔화 가격을 그대로 봐 주세요. 구매대행·직구는 배송비와 관세가 따로 붙습니다."),
        hero=img(BY["global-mezzo-piano-sanrio"]), hero_credit=credit(BY["global-mezzo-piano-sanrio"]), body=body)


# ---------------------------------------------------------------- 07 뷰티
BEAUTY_OY = ["oy-esnature-toner", "oy-anua-toner-pochacco", "oy-loreal-shampoo-hello-kitty", "oy-loreal-hairpack-hello-kitty",
             "oy-daleaf-fixer-hello-kitty", "oy-pleuvoir-sanitizer", "oy-kai-nail-clipper"]
BEAUTY_CM = ["cm29-kentroyal-oral-care", "cm29-kentroyal-toothpaste"]


def page_beauty():
    body = ""
    body += "<h2 class=\"first\">올리브영 %d종</h2>" % len(BEAUTY_OY)
    rows = []
    for i in BEAUTY_OY:
        it = BY[i]
        comp = spec(it, "구성") or spec(it, "품목") or "-"
        period = spec(it, "기간") or it.get("date_label") or "-"
        rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(comp, "mu"), td(period, "mu")])
    body += ("<p>올리브영에서 판매 중인 키티·산리오 콜라보 스킨케어·헤어·리빙 상품. 기획 상품은 구성품이 먼저 떨어지면 "
             "단품만 남으니 <b>구성</b>부터 확인하세요.</p>")
    body += table(["상품", "가격", "구성", "기간·출시"], rows)

    body += "<h2>29CM 구강케어 %d종</h2>" % len(BEAUTY_CM)
    rows2 = []
    for i in BEAUTY_CM:
        it = BY[i]
        rows2.append([td(it["title"], "nm"), td(price(it), "pr"), td(discount(it) or "-", "mu"), td(spec(it, "배송") or spec(it, "구성") or "-", "mu")])
    body += ("<p>켄트로얄 X 헬로키티 구강케어는 29CM 리미티드 오더 단독. 오랄케어 미스트·치약·칫솔 모음이 11,900원부터, "
             "치약 110g 단품이 13,600원입니다.</p>")
    body += table(["상품", "가격", "정가·할인", "배송·구성"], rows2)
    body += callout("<b>29CM 배송</b> — %s. 구강케어 모음은 11,900원부터라 배송비를 더하면 무료배송 기준에 못 미치기 쉽습니다." % esc(spec(BY["cm29-kentroyal-oral-care"], "배송")))

    body += "<h2>에디터 3픽</h2>"
    body += picks([
        ("oy-esnature-toner", "토너 300ml + 크림 30ml + 말랑스티커 · 18,900원 (정가 25,000원)", "기획전"),
        ("cm29-kentroyal-oral-care", "미스트·치약·칫솔 모음 · 11,900원부터 (정가 15,900원)", "29CM 단독"),
        ("cm29-kentroyal-toothpaste", "치약 110g 애플향 · 13,600원 (정가 17,000원)", "선물용"),
    ])

    body += cp_block(
        "쿠팡 뷰티·리빙 6종",
        "올리브영·29CM 기획 상품을 놓쳤을 때 쿠팡에서 바로 받는 손·입·머리 관리입니다. 핸드크림·립케어·헤어브러쉬처럼 매일 쓰는 물건이 먼저고, 여행용 양치컵·핸드타올이 뒤를 받칩니다.",
        [
            ("cp-atess-hand-cream-3", "정가 12,900원 → 9,900원 (23% 할인) · 체리블러쉬향 50ml 3개"),
            ("cp-atess-sanrio-lipcare", "10,160원 · 립케어 4.5g 2개"),
            ("cp-sanrio-hair-brush", "10,780원 · 입체 헤어브러쉬"),
        ],
        ["cp-atess-hand-cream-3", "cp-atess-sanrio-lipcare", "cp-sanrio-hair-brush", "cp-sanrio-diary-mirror-comb",
         "cp-kitty-travel-cup", "cp-kitty-hand-towel-4"])

    body += "<h2>올리브영에서 찾는 순서</h2>"
    body += steps([
        "올리브영 앱에서 상품명을 검색하고 상품 페이지의 <b>매장 재고</b>를 확인합니다.",
        "기획 구성이 품절되면 단품만 남습니다. 토너 기획(크림 30ml + 스티커), 샴푸 기획(카드키링 파우치), 헤어팩 기획(퀼팅 파우치)의 구성품부터 보세요.",
        "<b>오늘드림</b>이 되는 매장이면 당일 수령이 가능합니다. 매장과 온라인 재고는 서로 다릅니다.",
        "기간 상품을 확인합니다. 에스네이처 기획전은 2026.12.31까지, 로레알파리 샴푸·헤어팩은 2026.11.01 출시 올리브영 단독입니다.",
    ])
    body += note_box("가격·구성은 2026.12.12 올리브영 기획전·상품 페이지와 29CM 상품 페이지 기준입니다. "
                     "일부 올리브영 상품은 판매처가 실물 사진을 제공하지 않아 이름과 가격만 표기했습니다.")
    return dict(
        slug="beauty", num="07", kick="올리브영·뷰티",
        h1="올리브영·뷰티 키티 콜라보 모음 — 9종 가격과 기획 구성",
        seo_title="올리브영·뷰티 키티 콜라보 모음 (에스네이처·달리프·켄트로얄)",
        desc="올리브영과 29CM에서 판매 중인 키티·산리오 콜라보 뷰티·리빙 9종. 토너·샴푸·헤어팩 기획 구성과 손소독제·손톱깎이·구강케어 가격을 2026년 12월 12일 기준으로 정리했습니다.",
        lead=("올리브영과 29CM에서 판매 중인 키티·산리오 콜라보 뷰티·리빙 상품 9종입니다. 스킨케어·헤어 4종, "
              "리빙 3종, 구강케어 2종으로 나눠 가격과 기획 구성을 적었습니다."),
        hero=img(BY["oy-esnature-toner"]), hero_credit=credit(BY["oy-esnature-toner"]), body=body)


# ---------------------------------------------------------------- 08 데스크테리어
DESK_PAD = ["cp-kitty-roomtour-deskmat", "cp-kitty-pixel-deskmat", "cp-sanrio-wireless-charge-pad"]
DESK_GEAR = ["cp-kitty-keyboard", "cp-kitty-wireless-mouse"]
DESK_DECO = ["cp-kitty-peekaboo-lamp", "cp-kitty-digital-clock", "cp-kitty-flower-vase-figure", "cp-kitty-memo-holder"]
DESK_GIFT = ["cp-kitty-heart-doll-gift-set", "cp-kitty-straw-tumbler-500", "cp-kitty-lid-mug",
             "cp-kitty-hinoki-diffuser", "cp-kitty-wool-muffler", "cp-sanrio-magsafe-powerbank"]


def desk_table(ids, role):
    rows = []
    for i in ids:
        it = BY[i]
        rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(discount(it) or "-", "mu"), td(role.get(i, "-"), "mu")])
    return table(["상품", "가격", "정가·할인", "역할"], rows)


def page_desk():
    role = {
        "cp-kitty-roomtour-deskmat": "800×300 기본 장패드",
        "cp-kitty-pixel-deskmat": "픽셀 도트 패턴",
        "cp-sanrio-wireless-charge-pad": "패드 위에서 무선충전",
        "cp-kitty-keyboard": "유선 USB·저소음",
        "cp-kitty-wireless-mouse": "블루투스 무소음",
        "cp-kitty-peekaboo-lamp": "터치·리모컨 무드등",
        "cp-kitty-digital-clock": "무소음 디지털 시계",
        "cp-kitty-flower-vase-figure": "책상 위 오브제",
        "cp-kitty-memo-holder": "메모·카드 꽂이",
        "cp-kitty-heart-doll-gift-set": "선물봉투 포함 인형",
        "cp-kitty-straw-tumbler-500": "500ml 보온보냉",
        "cp-kitty-lid-mug": "뚜껑 있는 머그",
        "cp-kitty-hinoki-diffuser": "히노끼 향 200ml",
        "cp-kitty-wool-muffler": "울 양모 목도리",
        "cp-sanrio-magsafe-powerbank": "5000mAh 맥세이프",
    }
    desk_ids = DESK_PAD + DESK_GEAR + DESK_DECO
    lo = min(desk_ids, key=lambda i: price_int(BY[i]))
    hi = max(desk_ids, key=lambda i: price_int(BY[i]))
    body = ""
    body += "<h2 class=\"first\">한눈에 — 책상 위 %d종, %s부터 %s까지</h2>" % (len(desk_ids), price(BY[lo]), price(BY[hi]))
    body += ("<p>연말에 책상을 한 번 정리할 사람을 위해 키티 제품만 골랐습니다. 장패드·키보드·마우스처럼 매일 손이 가는 물건이 앞에, "
             "무드등·탁상시계·피규어처럼 눈에 먼저 들어오는 물건이 뒤에 옵니다. 가격은 2026년 12월 12일 쿠팡 판매가 기준입니다.</p>")

    body += "<h2>장패드 3종 — 800×300이 기본, 무선충전 패드는 따로</h2>"
    body += ("<p>장패드는 키보드와 마우스를 함께 올리는 800×300mm 크기가 기본입니다. 룸투어와 픽셀은 이 크기이고, "
             "듀얼 고속무선충전 패드는 패드 위에 폰을 올려두면 충전이 되는 물건이라 책상 폭이 넉넉해야 합니다.</p>")
    body += desk_table(DESK_PAD, role)

    body += "<h2>입력기기 — 키보드와 마우스</h2>"
    body += ("<p>키보드는 유선 USB 모델이고 핑크 한 가지 색입니다. 정가 78,800원에서 52% 내려온 가격이 이 목록에서 할인 폭이 가장 큽니다. "
             "마우스는 블루투스로 연결하는 무소음 모델입니다.</p>")
    body += desk_table(DESK_GEAR, role)
    body += callout("<b>키보드 배열 확인</b> — 텐키리스와 풀배열은 상품 페이지 옵션에서 갈립니다. 숫자 키패드를 쓰면 풀배열을 고르세요.")

    body += "<h2>조명·시계·소품 4종</h2>"
    body += ("<p>무드등은 실리콘 재질에 터치와 리모컨을 같이 쓰는 탁상형이고, 시계는 무소음 디지털입니다. "
             "화병 피규어는 꽃 한두 송이를 꽂아 두는 오브제, 메모꽂이는 카드와 메모를 세워 두는 자리입니다.</p>")
    body += desk_table(DESK_DECO, role)
    body += note_box("무드등·시계는 전원 방식(USB·건전지)이 상품마다 다릅니다. 콘센트가 닿지 않는 자리에 둘 생각이라면 결제 전에 전원 방식을 확인하세요.")

    body += "<h2>연말 선물로 같이 담는 6종</h2>"
    body += ("<p>같은 쿠팡 상품 중에서 선물로 넘길 수 있는 것만 모았습니다. 인형 선물세트는 선물봉투와 보관함이 같이 오고, "
             "디퓨저와 목도리는 받는 사람의 취향을 덜 타는 쪽입니다. 판매자가 상품마다 달라 도착일은 갈릴 수 있습니다.</p>")
    body += desk_table(DESK_GIFT, role)

    body += cp_block(
        "데스크 위 작은 것 5종",
        "큰 가구를 바꾸지 않아도 책상 인상이 달라지는 것은 작은 물건입니다. 키캡 키링·폰 거치대·펜홀더·노트·케이블 보호캡까지, 전부 1만 원 아래부터 시작합니다.",
        [
            ("cp-duroma-keycap-keyring", "정가 21,000원 → 8,690원 (58% 할인) · LED 키캡키링 키티 2구"),
            ("cp-kitty-pen-holder", "8,470원 · 다용도 꽂이함 펜홀더"),
            ("cp-kitty-phone-stand", "8,910원 · 미끄럼틀 휴대폰 거치대"),
        ],
        ["cp-duroma-keycap-keyring", "cp-kitty-pen-holder", "cp-kitty-phone-stand", "cp-motemote-sanrio-note-b5",
         "cp-sanrio-cable-protector"])

    body += cp_block(
        "키보드·마우스 한 벌 더 보기",
        "위 입력기기와 다른 결을 원할 때 보는 두 세트입니다. 레트로 세트는 키보드와 마우스가 같이 오고, 팜레스트 콤보는 손목받침이 붙은 구성입니다. 값은 유선 단품보다 높지만 두 개를 한 번에 맞춥니다.",
        [
            ("cp-sanrio-retro-keyboard-mouse", "39,900원 · 레트로 무선 키보드 + 마우스 세트"),
            ("cp-sanrio-palmrest-keyboard-mouse", "44,000원 · 팜레스트 무선 콤보"),
        ])

    body += cp_block(
        "수납과 2027 캘린더 — 서랍·워치 거치대",
        "책상이 넓어 보이는 건 수납이 자리를 잡을 때입니다. 미니 서랍은 상단 칸막이와 뚜껑이 있고, 수납정리함은 대형 1개입니다. 12월에 사두면 바로 쓸 수 있는 2027 탁상달력도 같이 놓았습니다.",
        [
            ("cp-sanrio-mini-2drawer", "8,500원 · 2단 서랍 · 상단 칸막이 · 뚜껑형"),
            ("cp-kitty-storage-box", "정가 50,000원 → 15,800원 (68% 할인) · 대형 수납정리함"),
            ("cp-sanrio-2027-desktop-calendar", "6,930원 · 2027 스케줄러형 탁상달력"),
        ],
        ["cp-sanrio-mini-2drawer", "cp-kitty-storage-box", "cp-sanrio-2027-desktop-calendar",
         "cp-kitty-watch-dock", "cp-kitty-watch-strap"])

    body += "<h2>에디터 3픽</h2>"
    body += picks([
        ("cp-kitty-roomtour-deskmat", "14,000원 (정가 15,000원) · 800×300 기본 크기", "책상 첫 장"),
        ("cp-kitty-keyboard", "37,800원 (정가 78,800원, 52% 할인) · 유선 USB 핑크", "할인 폭 1위"),
        ("cp-kitty-heart-doll-gift-set", "26,900원 · 25cm 인형 + 선물봉투 + 보관함", "연말 선물"),
    ])

    body += "<h2>사는 순서</h2>"
    body += steps([
        "장패드 크기부터 정합니다. 800×300은 키보드와 마우스가 들어가는 폭이고, 모니터 받침대까지 올리려면 900×400을 봐야 합니다.",
        "책상 폭을 재 둡니다. 무선충전 패드는 충전 코일 위치가 정해져 있어 폰을 놓을 자리가 따로 필요합니다.",
        "키보드·마우스는 연결 방식을 확인합니다. 이 목록의 키보드는 유선 USB, 마우스는 블루투스입니다.",
        "선물용은 포장이 붙은 상품을 먼저 봅니다. 인형 선물세트만 선물봉투와 보관함이 함께 옵니다.",
    ])
    body += note_box("가격·할인·구성은 2026.12.12 쿠팡 상품 페이지 기준입니다. 표시가는 판매자·옵션·쿠폰에 따라 자주 바뀌고, "
                     "재고와 배송 조건도 상품마다 다릅니다. 결제 직전 금액을 한 번 더 확인하세요.")
    return dict(
        slug="desk", num="08", kick="데스크테리어",
        h1="헬로키티 데스크테리어 셋업 — 책상 위 9종과 연말 선물 6종",
        seo_title="헬로키티 데스크테리어 셋업 (장패드·키보드·무드등·시계 가격)",
        desc="헬로키티 데스크테리어 15종. 룸투어·픽셀 장패드 13,000원부터 키보드 37,800원, 무드등·탁상시계·메모꽂이와 연말 선물 6종까지 2026년 12월 12일 쿠팡 판매가로 정리했습니다.",
        lead=("책상 위에 올릴 키티 제품 9종과 연말 선물로 넘길 6종, 모두 15종입니다. 장패드·키보드·마우스처럼 매일 쓰는 물건부터 "
              "무드등·피규어까지 가격과 할인, 역할을 한 표에 적었습니다."),
        hero=img(BY["cp-kitty-roomtour-deskmat"]), hero_credit=credit(BY["cp-kitty-roomtour-deskmat"]), body=body)


# ---------------------------------------------------------------- 09 홈리빙
HOME_LIVING = ["ohou-kitty-bread-plate-mug", "ohou-kitty-coral-tri-plate", "ohou-kitty-blanket-ribbon",
               "ohou-kitty-keycap-lamp", "ohou-kitty-pedal-bin", "gmarket-kitty-clover-cushion-blanket",
               "gmarket-kitty-quilt-mini-blanket"]


def page_home_living():
    role = {
        "ohou-kitty-bread-plate-mug": "식빵 모양 접시 + 270ml 머그",
        "ohou-kitty-coral-tri-plate": "22cm 삼절접시",
        "ohou-kitty-blanket-ribbon": "150×200cm 차렵이불",
        "ohou-kitty-keycap-lamp": "키캡 모양 탁상 무드등",
        "ohou-kitty-pedal-bin": "페달형 휴지통",
        "gmarket-kitty-clover-cushion-blanket": "쿠션 겸 담요",
        "gmarket-kitty-quilt-mini-blanket": "미니 퀼트이불·낮잠 담요",
    }
    ids = [i for i in HOME_LIVING if i in BY]
    rows = []
    for i in ids:
        it = BY[i]
        rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(it.get("store") or "-", "mu"),
                     td(spec(it, "배송") or "-", "mu"), td(role.get(i, "-"), "mu")])
    prices = [price_int(BY[i]) for i in ids if price_int(BY[i])]
    lo, hi = (min(prices), max(prices)) if prices else (0, 0)
    body = ""
    body += "<h2 class=\"first\">한눈에 — 방을 바꾸는 7종, %s부터 %s까지</h2>" % ("{:,}원".format(lo), "{:,}원".format(hi))
    body += ("<p>방 분위기를 바꿀 때는 큰 가구보다 <b>매일 손이 가는 물건</b>부터 갈아끼우는 편이 빠릅니다. "
             "이번에 모은 7종은 식기 2종, 잠자리 2종, 조명 1종, 수납 1종, 소파 소품 1종입니다. "
             "가격은 2026년 12월 13일 각 판매처 상품 페이지 기준이고, 오늘의집 상품에는 큐레이터 링크(3%)가 붙어 있습니다.</p>")
    body += table(["상품", "가격", "판매처", "배송", "역할"], rows)
    body += callout("<b>배송비를 같이 보세요</b> — 오늘의집 코렐 삼절접시와 러블랭 휴지통, G마켓 두 상품은 배송비가 따로 붙습니다. "
                    "상품값이 낮을수록 배송비 비중이 커지니 결제 화면의 총액으로 비교하세요.")

    body += "<h2>식기 — 식탁 위에 키티를 한 조각</h2>"
    body += ("<p>보퀴진 식빵 플레이트 앤 머그세트는 접시가 식빵 모양으로 파여 있어 빵·과일을 올려두기 좋습니다. "
             "정가 39,000원에서 36% 내려온 24,900원이고 무료배송입니다. 코렐 애플가든 삼절접시는 22cm 한 접시에 세 칸이 나뉘어 "
             "간식·안주를 담기 좋고, 코렐 특유의 두께라 식기세척기에 넣어도 부담이 적습니다.</p>")
    body += picks([
        ("ohou-kitty-bread-plate-mug", "정가 39,000원 → 24,900원 · 무료배송", "식기 1픽"),
        ("ohou-kitty-coral-tri-plate", "19,900원 · 배송비 3,000원(3만 원 이상 무료)", "찬기"),
    ])

    body += "<h2>잠자리 — 이불과 담요</h2>"
    body += ("<p>나라홈데코 차렵이불은 150×200cm 1인용 차렵이불로, 겨울에는 이불 단품으로 쓰고 여름에는 얇게 덮는 식으로 돌려 씁니다. "
             "G마켓 미니 퀼트이불은 소파에 두고 낮잠용으로 쓰기 좋은 크기이고, 네잎클로버 쿠션 담요는 쿠션 안에 담요가 들어간 형태라 "
             "손님이 왔을 때 꺼내 쓰기 편합니다.</p>")
    body += picks([
        ("ohou-kitty-blanket-ribbon", "정가 50,000원 → 39,800원 · 무료배송", "침구"),
        ("gmarket-kitty-quilt-mini-blanket", "정가 30,000원 → 27,000원 · 배송비 3,000원", "낮잠"),
        ("gmarket-kitty-clover-cushion-blanket", "34,000원 · 배송비 3,000원", "소파 소품"),
    ])

    body += "<h2>조명과 수납 — 분위기를 마무리하는 두 가지</h2>"
    body += ("<p>로이체 키캡 무드등은 키보드 키캡을 닮은 탁상형 조명입니다. 책상·협탁처럼 좁은 자리에 두기 좋습니다. "
             "러블랭 페달 휴지통은 발판을 밟아 여는 방식이라 욕실·화장대 옆에 두고 손을 대지 않고 쓰기 좋습니다.</p>")
    body += picks([
        ("ohou-kitty-keycap-lamp", "24,900원 · 무료배송", "조명"),
        ("ohou-kitty-pedal-bin", "정가 22,000원 → 15,600원 · 배송비 3,000원", "수납"),
    ])

    body += cp_block(
        "쿠팡 홈데코 12종 — 러그·쿠션·수납",
        "오늘의집·G마켓 주문과 별개로, 쿠팡에서 바로 받는 홈데코입니다. 바닥(러그·카펫)과 앉는 자리(쿠션·방석), 식탁 위 머그·시리얼볼, 수납까지 12종입니다. "
        "사무실 의자에 얹는 방석과 소파에 두는 만두 쿠션은 쓰는 자리가 다르니 용도부터 보세요.",
        [
            ("cp-acm-kitty-rug", "13,300원 · 미끄럼방지 발매트 겸용 러그"),
            ("cp-kitty-mandu-cushion", "정가 32,500원 → 10,070원 (69% 할인) · 만두 쿠션 베개"),
            ("cp-sanrio-knee-blanket", "정가 15,010원 → 13,010원 (13% 할인) · 극세사 무릎담요"),
        ],
        ["cp-acm-kitty-rug", "cp-rokiki-kitty-rug", "cp-sanrio-knee-blanket", "cp-kitty-mandu-cushion",
         "cp-kitty-chair-cushion", "cp-siple-kitty-seat-cushion", "cp-kitty-body-pillow-blue",
         "cp-angel-kitty-mug-280", "cp-dainiz-cereal-bowl", "cp-kitty-hinoki-diffuser",
         "cp-sanrio-mini-2drawer", "cp-kitty-storage-box"],
        foot="쿠팡 판매가·재고·배송 조건은 판매자와 옵션에 따라 자주 바뀝니다. 특히 씨플 사무실 방석은 판매자가 로테이션되어 2만 원대(26,900~28,900원)로 표시됩니다. 결제 직전 가격을 한 번 더 보세요.")

    body += "<h2>방을 바꾸는 순서</h2>"
    body += steps([
        "먼저 <b>잠자리</b>를 정합니다. 차렵이불 색을 기준으로 방의 밝기를 잡으면 나머지 소품 고르기가 쉬워집니다.",
        "다음은 <b>식기</b>입니다. 접시와 머그를 같은 라인으로 맞추면 선반 위가 정리돼 보입니다.",
        "마지막에 <b>조명·수납</b>을 더합니다. 무드등은 콘센트 위치, 휴지통은 문이 열리는 방향을 먼저 확인하세요.",
        "배송비가 붙는 상품은 한 주문에 묶어 3만 원·4만 원 무료배송 기준을 넘기는 편이 낫습니다.",
    ])
    body += note_box("가격·배송비는 2026.12.13 오늘의집·G마켓 상품 페이지에서 확인한 값입니다. "
                     "재고·옵션·쿠폰에 따라 결제 금액이 달라질 수 있고, G마켓은 판매자에 따라 출고일이 갈립니다. "
                     "배송 도착 예정일 표기는 12.18 기준으로 판매처 확인 안내로 정리했습니다.")
    return dict(
        slug="home-living", num="09", kick="홈리빙·방꾸미기",
        upd="2026-12-18", extra=" · 배송 표기 정정",
        h1="헬로키티 홈리빙·방꾸미기 — 식기·침구·조명 7종 가격표",
        seo_title="헬로키티 홈리빙·방꾸미기 7종 (오늘의집·G마켓 가격)",
        desc="헬로키티 홈리빙 7종. 보퀴진 식기세트 24,900원, 코렐 삼절접시 19,900원, 나라홈데코 차렵이불 39,800원, 키캡 무드등·페달 휴지통까지 2026년 12월 13일 가격으로 정리했습니다.",
        lead=("방 분위기를 바꾸고 싶을 때 바로 쓸 수 있는 키티 홈리빙 7종입니다. 식기 2종, 잠자리 2종, 조명 1종, "
              "수납 1종, 소파 소품 1종을 오늘의집과 G마켓 가격 그대로 담았습니다."),
        hero=img(BY["ohou-kitty-bread-plate-mug"]), hero_credit=credit(BY["ohou-kitty-bread-plate-mug"]), body=body)


# ---------------------------------------------------------------- 10 퓨로랜드
TRIP_IDS = ["klook-puroland-ticket", "klook-harmonyland-ticket",
            "kyobo-osyare-techo-kitty-tote-bag", "kyobo-inred-kitty-pouch",
            "kyobo-kitty-friend-sticker-minibook"]


def page_puroland_trip():
    tickets = [i for i in ["klook-puroland-ticket", "klook-harmonyland-ticket"] if i in BY]
    books = [i for i in ["kyobo-osyare-techo-kitty-tote-bag", "kyobo-inred-kitty-pouch",
                         "kyobo-kitty-friend-sticker-minibook"] if i in BY]
    rows = []
    for i in tickets:
        it = BY[i]
        rows.append([td(it["title"], "nm"), td(price(it), "pr"), td(spec(it, "배송") or "-", "mu"),
                     td((it.get("specs") or [["", ""]])[0][1], "mu")])
    brow = []
    for i in books:
        it = BY[i]
        brow.append([td(it["title"], "nm"), td(price(it), "pr"), td(spec(it, "배송") or "-", "mu"),
                     td(discount(it) or "-", "mu")])
    body = ""
    body += "<h2 class=\"first\">퓨로랜드와 하모니랜드, 겨울에 가면 좋은 이유</h2>"
    body += ("<p>도쿄 산리오 퓨로랜드의 <b>일루미네이션 크리스마스</b>는 12월 25일 마지막 날로 끝났습니다. 11월 6일부터 크리스마스 당일까지 이어졌으니, "
             "1월 2일 현재는 새 시즌 일정을 공식 안내에서 확인하세요. "
             "실내 파크라 비가 와도 일정을 잡기 쉽습니다. 오이타 하모니랜드는 야외 파크로, 하모니랜드 1일 패스포트 한 장이면 "
             "어트랙션과 퍼레이드까지 함께 즐길 수 있습니다.</p>")
    body += table(["입장권", "가격", "이용 방식", "유효 기간"], rows)
    body += callout("<b>날짜를 정해야 합니다</b> — 클룩 티켓은 결제할 때 방문일을 고르는 상품입니다. 여권 이름과 결제 정보가 같아야 "
                    "현장에서 막히지 않으니, 예약자 이름을 먼저 확인해 두세요.")

    body += "<h2>굿즈북 — 부록이 본품인 잡지 3종</h2>"
    body += ("<p>일본 잡지는 겉표지보다 <b>부록</b>으로 사는 경우가 많습니다. 오토나노오샤레테초우 2026.11 증간에는 헬로키티 토트백과 파우치가, "
             "인레드 2026.12에는 똑딱이 파우치가 들어 있습니다. 둘 다 교보문고가 무료배송으로 보내며, 도착 예정일은 주문 시 교보문고 안내에서 확인할 수 있습니다. "
             "헬로키티 프렌드 스티커미니북은 4,000원으로 부담 없이 선물하기 좋습니다.</p>")
    body += table(["상품", "가격", "배송", "부록·할인"], brow)
    body += picks([
        ("klook-puroland-ticket", "1일 티켓 28,300원 · 4인 그룹 27,900원", "일루미네이션 12.25 종료"),
        ("kyobo-osyare-techo-kitty-tote-bag", "17,500원 · 부록 토트백+파우치 · 무료배송", "굿즈북"),
        ("kyobo-inred-kitty-pouch", "17,600원 · 부록 똑딱이 파우치", "무료배송"),
    ])

    body += cp_block(
        "여행 가방에 넣는 쿠팡 4종",
        "입장권과 굿즈북을 준비했다면, 가방 안에 넣을 것도 짰으면 좋습니다. 여행용 양치컵·캔버스 토트백·플랫 파우치·케이블 보호캡입니다. 기내 반입이나 현지 사용은 판매처 설명을 직접 확인하세요.",
        [
            ("cp-kitty-canvas-tote", "정가 50,000원 → 12,900원 (74% 할인) · 캔버스 토트백"),
            ("cp-kitty-travel-cup", "11,000원 · 여행용 양치컵"),
            ("cp-sanrio-flat-pouch", "정가 10,000원 → 7,310원 (26% 할인) · 플랫 파우치"),
        ],
        ["cp-kitty-canvas-tote", "cp-kitty-travel-cup", "cp-sanrio-flat-pouch", "cp-sanrio-cable-protector"])

    body += "<h2>예약에서 입장까지</h2>"
    body += steps([
        "클룩에서 방문일과 인원을 고르고 결제합니다. 결제 직후 모바일 바우처가 발급됩니다.",
        "바우처의 QR을 저장해 두세요. 퓨로랜드는 입구에서 QR을 스캔하고 들어갑니다.",
        "굿즈북은 교보문고 배송 일정을 확인하고 주문합니다. 여행 출발 전에 받으려면 주문 시 안내되는 도착 예정일로 날짜를 먼저 계산하세요.",
        "현장에서 굿즈를 더 사려면 입장 직후 굿즈숍에 들러 품절 여부를 확인하는 편이 낫습니다.",
    ])
    body += note_box("입장권 가격·유효 기간은 2026.12.13 클룩 상품 페이지, 잡지 가격은 같은 날 교보문고 상품 페이지 기준입니다. "
                     "환율·프로모션에 따라 결제 금액이 달라질 수 있고, 일본 잡지는 재고가 소진되면 예약 판매로 바뀝니다. "
                     "배송 도착 예정일 표기는 12.18 기준으로 판매처 확인 안내로 정리했습니다. 2027년 1월 15일에는 퓨로랜드 아크릴 참 전 35종(각 935엔)이 엔트런스 숍에서 발매 예정입니다.")
    return dict(
        slug="puroland-trip", num="10", kick="퓨로랜드·굿즈북",
        upd="2027-01-02", extra=" · 크리스마스 일루미네이션 12.25 종료 · 새 시즌 일정 확인 · 1.15 아크릴 참 35종 발매 예고 · 1.2 기준",
        h1="산리오 퓨로랜드 여행과 키티 굿즈북 — 티켓·잡지 5종",
        seo_title="산리오 퓨로랜드 티켓·키티 굿즈북 5종 (클룩·교보문고 가격)",
        desc="도쿄 산리오 퓨로랜드 1일 티켓 28,300원, 오이타 하모니랜드 25,200원, 헬로키티 토트백 굿즈북 17,500원까지. 2026년 12월 13일 클룩·교보문고 가격으로 정리했습니다.",
        lead=("겨울에 퓨로랜드에 갈 계획이라면 입장권과 굿즈북을 함께 준비하는 편이 좋습니다. "
              "클룩 입장권 2종과 교보문고 키티 잡지 3종을 실제 판매가로 정리했습니다."),
        hero=img(BY["klook-puroland-ticket"]), hero_credit=credit(BY["klook-puroland-ticket"]), body=body)


# ---------------------------------------------------------------- 11 겨울방
WINTER_BED = ["cp-sanrio-knee-blanket", "cp-rokiki-kitty-rug", "cp-acm-kitty-rug", "cp-kitty-body-pillow-blue"]
WINTER_SEAT = ["cp-kitty-mandu-cushion", "cp-kitty-chair-cushion", "cp-siple-kitty-seat-cushion"]
WINTER_LIGHT = ["cp-kitty-peekaboo-lamp", "cp-kitty-moodlight-tv", "cp-kitty-hinoki-diffuser"]
WINTER_FEET = ["cp-sanrio-fur-slipper", "cp-cpple-bath-slipper"]
WINTER_KEEP = ["cp-sanrio-mini-2drawer", "cp-kitty-storage-box", "cp-kitty-hairtie-organizer", "cp-kitty-digital-clock"]
WINTER_ALL = WINTER_BED + WINTER_SEAT + WINTER_LIGHT + WINTER_FEET + WINTER_KEEP


def page_winter_room():
    role = {
        "cp-sanrio-knee-blanket": "극세사 무릎담요",
        "cp-rokiki-kitty-rug": "침대 가장자리 카펫",
        "cp-acm-kitty-rug": "미끄럼방지 러그 겸 발매트",
        "cp-kitty-body-pillow-blue": "바디필로우 (블루)",
        "cp-kitty-mandu-cushion": "만두 쿠션 베개",
        "cp-kitty-chair-cushion": "등받이+방석 일체형",
        "cp-siple-kitty-seat-cushion": "허리 쿠션 일체형 방석",
        "cp-kitty-peekaboo-lamp": "실리콘 무드등·터치·리모컨",
        "cp-kitty-moodlight-tv": "TV 오브제 무드등",
        "cp-kitty-hinoki-diffuser": "히노끼 향 디퓨저 200ml",
        "cp-sanrio-fur-slipper": "털 슬리퍼 (발핫팩 포함)",
        "cp-cpple-bath-slipper": "욕실화·거실화",
        "cp-sanrio-mini-2drawer": "2단 서랍·상단 칸막이",
        "cp-kitty-storage-box": "대형 수납정리함",
        "cp-kitty-hairtie-organizer": "머리끈·악세사리 정리함 2개",
        "cp-kitty-digital-clock": "무소음 디지털 탁상시계",
    }
    ids = cp_ids(WINTER_ALL)
    lo, hi = cp_range(ids)
    body = ""
    body += "<h2 class=\"first\">한눈에 — %d종, %s부터 %s까지</h2>" % (len(ids), won(lo), won(hi))
    body += ("<p>겨울에 방에서 보내는 시간이 길어지면 큰 가구보다 <b>바닥·발·불빛</b>이 먼저 눈에 들어옵니다. "
             "이번에 모은 %d종은 잠자리 4종, 앉는 자리 3종, 불빛·향 3종, 발 2종, 수납·시계 4종입니다. "
             "가격은 쿠팡 판매가 그대로이고, 표시가가 자주 바뀌는 상품은 결제 직전 금액을 한 번 더 보세요.</p>") % len(ids)
    body += cp_table(ids, role)
    body += callout("<b>배송비를 따로 보세요</b> — 같은 쿠팡이라도 판매자가 상품마다 달라 배송비와 도착일이 갈립니다. "
                    "8,500원 서랍과 9,630원 오브제 무드등처럼 값이 낮은 상품은 배송비를 더해야 총액이 잡힙니다.")

    body += cp_block(
        "바닥부터 — 담요·러그·바디필로우",
        "방이 추울 때 가장 먼저 바뀌는 건 발밑입니다. 침대 가장자리에 까는 카펫, 미끄럼방지 러그, 소파에 두는 무릎담요, 안고 자는 바디필로우 순서로 놓았습니다.",
        [
            ("cp-sanrio-knee-blanket", "정가 15,010원 → 13,010원 (13% 할인) · 극세사 무릎담요"),
            ("cp-rokiki-kitty-rug", "정가 23,600원 → 13,600원 (42% 할인) · 침대 가장자리 카펫"),
            ("cp-kitty-body-pillow-blue", "17,300원 · 블루 한 가지 색"),
        ])

    body += cp_block(
        "앉는 자리 — 쿠션 3종",
        "방석은 쓰는 자리로 갈립니다. 소파·침대에 두는 만두 쿠션, 의자 등받이까지 덮는 일체형 쿠션, 사무실 의자에 얹는 허리 쿠션 일체형입니다. 의자 쿠션은 등받이와 방석이 붙은 형태인지부터 보세요.",
        [
            ("cp-kitty-mandu-cushion", "정가 32,500원 → 10,070원 (69% 할인) · 만두 쿠션"),
            ("cp-kitty-chair-cushion", "21,000원 · 등받이+방석 일체형"),
            ("cp-siple-kitty-seat-cushion", "2만 원대 · 판매자 로테이션 · 무료배송·상품평 52개"),
        ])

    body += cp_block(
        "불빛과 향 — 방의 온도를 바꾸는 3종",
        "조명과 향은 같은 방이라도 다른 장면을 만듭니다. 빼꼼 무드등은 실리콘에 터치·리모컨을 같이 쓰고, TV 오브제는 빛이 나오는 소품입니다. 디퓨저는 200ml 히노끼 향입니다.",
        [
            ("cp-kitty-peekaboo-lamp", "정가 40,000원 → 24,600원 (38% 할인) · 터치·리모컨"),
            ("cp-kitty-moodlight-tv", "정가 19,100원 → 9,630원 (49% 할인) · TV 오브제"),
            ("cp-kitty-hinoki-diffuser", "정가 33,000원 → 29,700원 (10% 할인) · 공식 판매처 200ml"),
        ])

    body += cp_block(
        "발과 정리 — 실내화·수납",
        "실내화 2종과 수납 3종, 탁상시계까지입니다. 머리끈 수납함은 2개 세트라 화장대와 욕실에 나눠 놓기 좋습니다.",
        [
            ("cp-sanrio-fur-slipper", "정가 39,500원 → 19,720원 (50% 할인) · 발핫팩 포함"),
            ("cp-kitty-storage-box", "정가 50,000원 → 15,800원 (68% 할인) · 대형 수납정리함"),
            ("cp-sanrio-mini-2drawer", "8,500원 · 2단 서랍·상단 칸막이·뚜껑형"),
        ])

    body += "<h2>값이 가장 많이 빠진 3종</h2>"
    body += ("<p>정가보다 내려간 폭만 보면 만두 쿠션(69%), 수납정리함(68%), 털 슬리퍼(50%) 순서입니다. "
             "다만 할인율은 판매자가 정한 정가에 따라 달라지므로, 필요한 물건인지를 먼저 정하는 편이 낫습니다.</p>")

    body += "<h2>방을 바꾸는 순서</h2>"
    body += steps([
        "<b>발밑</b>부터 바꿉니다. 러그·카펫은 방 크기를 재 두고, 침대 옆인지 창가인지 자리를 먼저 정하세요.",
        "다음은 <b>앉는 자리</b>입니다. 의자에 얹을지 소파에 둘지를 정하면 쿠션 종류가 하나로 좁혀집니다.",
        "<b>불빛</b>은 콘센트 위치를 확인합니다. 무드등·오브제는 전원 방식이 상품마다 다릅니다.",
        "마지막에 <b>수납</b>을 넣습니다. 서랍과 수납함은 놓을 자리의 폭을 재고 사세요.",
        "배송비를 더해 총액을 봅니다. 상품마다 판매자가 달라 한 주문에 묶이지 않는 경우가 많습니다.",
    ])
    body += note_box("가격·구성은 2026.12.12~12.16 쿠팡 상품 페이지에서 확인한 값입니다. 쿠팡 판매가는 판매자·옵션·쿠폰에 따라 "
                     "자주 바뀌고, 재고와 배송 조건도 상품마다 다릅니다. 제휴 표기가 있는 링크로 구매하면 오늘의키티가 수수료를 받습니다.")
    return dict(
        slug="winter-room", num="11", kick="겨울방 홈데코", upd="2026-12-16",
        h1="키티 겨울방 꾸미기 — 담요·러그·무드등 16종",
        seo_title="키티 겨울방 꾸미기 16종 (담요·러그·무드등·수납 쿠팡 가격)",
        desc="겨울 방에 두는 키티 홈데코 16종. 무릎담요 13,010원, 침대 카펫 13,600원, 빼꼼 무드등 24,600원, 2단 서랍 8,500원까지 2026년 12월 쿠팡 판매가로 정리했습니다.",
        lead=("겨울에 방에서 보내는 시간이 길어지면 큰 가구보다 바닥과 불빛이 먼저 눈에 들어옵니다. "
              "담요·러그·쿠션·무드등·수납까지 16종을 쿠팡 판매가 그대로 한 표에 모았습니다."),
        hero=img(BY["cp-kitty-peekaboo-lamp"]), hero_credit=credit(BY["cp-kitty-peekaboo-lamp"]), body=body)


# ---------------------------------------------------------------- 12 연말 선물
def page_holiday_gift():
    party = ["cp-kitty-balloon-party", "cp-kitty-christmas-ornament"]
    table_ids = ["cp-angel-kitty-mug-280", "cp-kitty-lid-mug", "cp-dainiz-cereal-bowl",
                 "cp-kitty-straw-tumbler-500", "cp-sanrio-tumbler-700"]
    gift = ["cp-morian-sanrio-doll-bouquet", "cp-kitty-heart-doll-gift-set",
            "cp-atess-hand-cream-3", "cp-atess-sanrio-lipcare"]
    small = ["cp-lucatan-figure-keyring", "cp-duroma-keycap-keyring", "cp-kitty-hand-towel-4"]
    ids = cp_ids(party + table_ids + gift + small)
    role = {
        "cp-kitty-balloon-party": "링커벌룬 생일·파티세트",
        "cp-kitty-christmas-ornament": "크리스마스 인형 장식·가방걸이",
        "cp-angel-kitty-mug-280": "다이컷 머그 280ml",
        "cp-kitty-lid-mug": "뚜껑 있는 세라믹 머그 (레드)",
        "cp-dainiz-cereal-bowl": "시리얼볼 1개",
        "cp-kitty-straw-tumbler-500": "빨대 보온보냉 500ml",
        "cp-sanrio-tumbler-700": "텀블러 700ml",
        "cp-morian-sanrio-doll-bouquet": "인형 꽃다발 1개",
        "cp-kitty-heart-doll-gift-set": "선물봉투+악세사리보관함",
        "cp-atess-hand-cream-3": "핸드크림 50ml 3개",
        "cp-atess-sanrio-lipcare": "립케어 4.5g 2개",
        "cp-lucatan-figure-keyring": "피규어 키링",
        "cp-duroma-keycap-keyring": "LED 키캡키링 키티 2구",
        "cp-kitty-hand-towel-4": "극세사 핸드타월 4장",
    }
    lo, hi = cp_range(ids)
    body = ""
    body += "<h2 class=\"first\">한눈에 — %d종, %s부터 %s까지</h2>" % (len(ids), won(lo), won(hi))
    body += ("<p>1월 2일, 2027년 새해 첫 주말입니다. 연말·신년 모임을 마무리하는 주말이기도 합니다(가격은 12월 16일 확인). 연말 파티에 필요한 소품과, 손에 쥐여 줄 선물은 고르는 기준이 다릅니다. "
             "이번 정리는 <b>파티 소품 2종 · 식탁과 음료 5종 · 선물 4종 · 작은 선물 3종</b>으로 나눠 %d종을 담았습니다. "
             "모두 쿠팡에서 상시 판매 중인 상품이고, 가격은 상품 페이지 표시가 그대로입니다.</p>") % len(ids)
    body += cp_table(ids, role)
    body += callout("<b>1~2만 원 예산이면</b> 이 페이지보다 <b>GUIDE 04 「1~2만 원대 키티 선물 베스트」</b>가 먼저입니다. "
                    "크리에이터샵 20종을 배송비까지 더해 비교해 두었습니다.")

    body += cp_block(
        "파티 전날 사는 것",
        "풍선과 트리 장식입니다. 링커벌룬 세트는 숫자풍선이 빠진 구성이라 나이 표시가 필요하면 따로 사야 합니다. 인형 장식은 가방걸이로도 쓸 수 있습니다.",
        [
            ("cp-kitty-balloon-party", "정가 22,900원 → 18,900원 (17% 할인) · 숫자풍선 없음"),
            ("cp-kitty-christmas-ornament", "15,900원 · 인형 장식·가방걸이"),
        ])

    body += cp_block(
        "식탁과 음료",
        "손님이 왔을 때 꺼내는 그릇과 잔입니다. 머그 2종(280ml·뚜껑형), 시리얼볼, 빨대 텀블러 500ml, 텀블러 700ml입니다. "
        "커피잔으로 쓰는지 물병으로 쓰는지에 따라 고르는 폭이 달라집니다.",
        [
            ("cp-angel-kitty-mug-280", "정가 54,100원 → 38,380원 (29% 할인) · 다이컷 280ml"),
            ("cp-kitty-lid-mug", "정가 18,500원 → 12,900원 (30% 할인) · 뚜껑 머그"),
            ("cp-kitty-straw-tumbler-500", "16,750원 · 빨대 보온보냉 500ml"),
        ])

    body += cp_block(
        "선물로 넘기는 것",
        "받는 사람이 바로 써도 부담 없는 것부터 골랐습니다. 인형 꽃다발·하트 인형 선물세트는 포장이 붙어 있고, 핸드크림과 립케어는 개수가 여러 개라 나뉘어 줄 수 있습니다.",
        [
            ("cp-morian-sanrio-doll-bouquet", "19,530원 · 인형 꽃다발"),
            ("cp-kitty-heart-doll-gift-set", "26,900원 · 선물봉투 + 악세사리 보관함"),
            ("cp-atess-hand-cream-3", "정가 12,900원 → 9,900원 (23% 할인) · 50ml 3개"),
        ])

    body += "<h2>사는 순서</h2>"
    body += steps([
        "<b>날짜</b>부터 정합니다. 파티 소품은 당일 아침에 써야 하니 도착 예정일을 먼저 봅니다.",
        "<b>식탁</b>은 인원수로 정합니다. 머그·텀블러는 용량이 적혀 있으니 280ml인지 500·700ml인지 확인하세요.",
        "<b>선물</b>은 포장이 붙었는지로 가릅니다. 선물봉투와 보관함이 같이 오는 상품은 하트 인형 선물세트뿐입니다.",
        "작은 선물은 <b>개수</b>로 계산합니다. 핸드크림 3개·립케어 2개·핸드타월 4장은 나뉘어 줄 수 있습니다.",
        "결제 직전 배송비와 도착일을 다시 봅니다. 판매자가 상품마다 달라 도착일이 갈릴 수 있습니다.",
    ])
    body += note_box("가격·구성은 2026.12.12~12.16 쿠팡 상품 페이지에서 확인한 값입니다. 쿠팡 판매가는 판매자·옵션·쿠폰에 따라 "
                     "자주 바뀌고, 재고와 배송 조건도 상품마다 다릅니다. 제휴 표기가 있는 링크로 구매하면 오늘의키티가 수수료를 받습니다.")
    return dict(
        slug="holiday-gift", num="12", kick="연말 선물·파티", upd="2027-01-02", extra=" · 가격 12.16 확인 · 2027 새해 첫 주말 · 1.2 기준",
        h1="크리스마스·연말 파티와 선물 — 쿠팡 키티 14종",
        seo_title="크리스마스·연말 선물 키티 14종 (파티 소품·머그·인형 쿠팡 가격)",
        desc="크리스마스와 연말 파티에 쓰는 키티 굿즈 14종. 풍선 파티세트 18,900원, 하트 인형 선물세트 26,900원, 인형 꽃다발 19,530원, 핸드크림 3개 9,900원까지 쿠팡 판매가로 정리했습니다.",
        lead=("1월 2일, 2027년 새해 첫 주말입니다. 연말·신년 모임을 마무리하는 주말이기도 합니다(가격은 12월 16일 확인). 파티 소품·식탁 위 머그·선물용 인형과 작은 키링까지 "
              "14종을 쿠팡 판매가 그대로 담았습니다."),
        hero=img(BY["cp-kitty-heart-doll-gift-set"]), hero_credit=credit(BY["cp-kitty-heart-doll-gift-set"]), body=body)


# ---------------------------------------------------------------- 13 연말 홈파티 식기
TABLEWARE_ROLE = {
    "ohou-kitty-bread-plate-mug": "식빵 접시 + 270ml 머그",
    "ohou-kitty-vintage-brunch-set": "머그 + 플레이트 1인세트",
    "ohou-kitty-coral-tri-plate": "22cm 삼절접시",
    "ohou-kitty-cutlery-set": "수저 + 젓가락 + 받침",
    "cp-kitty-lid-mug": "뚜껑 머그 (레드)",
    "cshop-mug-ceramic-kitty": "도자기 머그잔",
    "cp-angel-kitty-mug-280": "다이컷 머그 280ml",
    "cp-dainiz-cereal-bowl": "시리얼볼 1개",
    "cshop-cup-straw-kitty-250": "빨대컵 250ml",
    "cshop-tumbler-steel-350-kitty": "스텐 텀블러 350ml",
    "cp-kitty-straw-tumbler-500": "빨대 보온보냉 500ml",
    "cp-sanrio-tumbler-700": "텀블러 700ml",
    "cshop-chopsticks-big-ribbon": "슬라이드 젓가락 16.5cm",
    "cshop-chopsticks-bamboo-mashugumi-kitty": "대나무 젓가락 3P",
    "ohou-kitty-tissue-cover-red": "티슈커버 (레드클래식)",
    "cp-kitty-christmas-ornament": "인형 장식·가방걸이",
    "cp-kitty-hand-towel-4": "극세사 핸드타월 4장",
    "cp-kitty-balloon-party": "링커벌룬 세트",
    "ohou-kitty-sponge-scrubber": "스펀지 수세미",
    "ohou-kitty-compact-scrubber": "압축 수세미",
    "ohou-kitty-handwash-set": "핸드워시 용기 + 리필 3",
}

TABLEWARE_NOTE = {
    "ohou-kitty-bread-plate-mug": "접시 + 270ml 머그 · 무료배송 · 쿠폰가 21,165원",
    "ohou-kitty-vintage-brunch-set": "머그 1P + 플레이트 1P · 무료배송",
    "ohou-kitty-coral-tri-plate": "배송비 3,000원(3만 원 이상 무료) · 12.16 일시 판매정지",
    "ohou-kitty-cutlery-set": "수저 + 젓가락 + 받침 · 무료배송 · 쿠폰가 19,465원",
    "cp-kitty-lid-mug": "레드 한 색 · 하트 손잡이 뚜껑",
    "cshop-mug-ceramic-kitty": "도자기 · 배송비 2,500원",
    "cp-angel-kitty-mug-280": "280ml · 다이컷 (핑크)",
    "cp-dainiz-cereal-bowl": "시리얼볼 1개 (헬로키티)",
    "cshop-cup-straw-kitty-250": "250ml · 배송비 3,000원",
    "cshop-tumbler-steel-350-kitty": "이중 스텐 · 무료배송",
    "cp-kitty-straw-tumbler-500": "500ml 보온보냉",
    "cp-sanrio-tumbler-700": "700ml 대용량",
    "cshop-chopsticks-big-ribbon": "16.5cm 슬라이드 · 배송비 3,000원",
    "cshop-chopsticks-bamboo-mashugumi-kitty": "16cm 대나무 3P · 배송비 3,000원",
    "ohou-kitty-tissue-cover-red": "무료배송 · 리뷰 0개",
    "cp-kitty-christmas-ornament": "인형 장식·가방걸이",
    "cp-kitty-hand-towel-4": "극세사 핸드타월 4장",
    "cp-kitty-balloon-party": "숫자풍선 없음",
    "ohou-kitty-sponge-scrubber": "주방 스펀지 수세미",
    "ohou-kitty-compact-scrubber": "주방·욕실 겸용 압축 수세미",
    "ohou-kitty-handwash-set": "용기 490ml + 리필 450ml 3개",
}
TABLEWARE_TAG = {
    "ohou-kitty-bread-plate-mug": "한 상 세트",
    "ohou-kitty-vintage-brunch-set": "1인 세트",
    "ohou-kitty-coral-tri-plate": "판매정지",
    "ohou-kitty-cutlery-set": "수저 세트",
    "cp-kitty-lid-mug": "가장 낮은 가격",
    "cshop-mug-ceramic-kitty": "도자기",
    "cp-angel-kitty-mug-280": "프리미엄",
    "cp-dainiz-cereal-bowl": "간식·과일",
    "cshop-cup-straw-kitty-250": "아이 손님",
    "cshop-tumbler-steel-350-kitty": "스텐",
    "cp-kitty-straw-tumbler-500": "보냉",
    "cp-sanrio-tumbler-700": "대용량",
    "cshop-chopsticks-big-ribbon": "1인 세팅",
    "cshop-chopsticks-bamboo-mashugumi-kitty": "3P",
    "ohou-kitty-tissue-cover-red": "무료배송",
    "cp-kitty-christmas-ornament": "장식",
    "cp-kitty-hand-towel-4": "손님용",
    "cp-kitty-balloon-party": "파티",
    "ohou-kitty-sponge-scrubber": "주방",
    "ohou-kitty-compact-scrubber": "욕실·주방",
    "ohou-kitty-handwash-set": "화장실·주방",
}

TABLEWARE_GROUPS = [
    ("식기", ["ohou-kitty-bread-plate-mug", "ohou-kitty-vintage-brunch-set",
             "ohou-kitty-coral-tri-plate", "ohou-kitty-cutlery-set"]),
    ("머그", ["cp-kitty-lid-mug", "cshop-mug-ceramic-kitty", "cp-angel-kitty-mug-280"]),
    ("볼·텀블러", ["cp-dainiz-cereal-bowl", "cshop-cup-straw-kitty-250", "cshop-tumbler-steel-350-kitty",
                "cp-kitty-straw-tumbler-500", "cp-sanrio-tumbler-700"]),
    ("수저·젓가락", ["cshop-chopsticks-big-ribbon", "cshop-chopsticks-bamboo-mashugumi-kitty"]),
    ("식탁 소품", ["ohou-kitty-tissue-cover-red", "cp-kitty-christmas-ornament",
                "cp-kitty-hand-towel-4", "cp-kitty-balloon-party"]),
    ("뒷정리", ["ohou-kitty-sponge-scrubber", "ohou-kitty-compact-scrubber", "ohou-kitty-handwash-set"]),
]
# 손님 넷 상차림 예시 — 표시가 합계를 코드로 더해 문장에 넣는다(손으로 계산하지 않는다)
TABLEWARE_CART = ["ohou-kitty-bread-plate-mug", "ohou-kitty-cutlery-set", "cp-kitty-lid-mug",
                  "cp-dainiz-cereal-bowl", "ohou-kitty-tissue-cover-red", "cp-kitty-hand-towel-4",
                  "ohou-kitty-sponge-scrubber"]


def tw_row(it):
    name = ('<a class="cpk" href="%s" target="_blank" %s>%s</a>'
            % (esc(buy_url(it)), rel_attr(it) + " " + track_attrs(it), esc(it["title"])))
    return [tdhtml(name, "nm"), td(price(it), "pr"), td(it.get("store") or "-", "mu"),
            td(TABLEWARE_ROLE.get(it["id"], "-"), "mu")]


def page_home_party_tableware():
    groups = [(name, cp_ids(ids)) for name, ids in TABLEWARE_GROUPS]
    ids = [i for _, g in groups for i in g]
    plates = dict(groups)["식기"]
    mugs = dict(groups)["머그"]
    cups = dict(groups)["볼·텀블러"]
    cutlery = dict(groups)["수저·젓가락"]
    decor = dict(groups)["식탁 소품"]
    clean = dict(groups)["뒷정리"]
    lo, hi = cp_range(ids)
    cart = cp_ids(TABLEWARE_CART)
    cart_sum = sum(price_int(BY[i]) for i in cart)
    body = ""
    body += "<h2 class=\"first\">한눈에 — %d종, %s부터 %s까지</h2>" % (len(ids), won(lo), won(hi))
    body += ("<p>연말 모임에 꺼낼 상차림을 <b>식기·머그·볼과 텀블러·수저·식탁 소품·뒷정리</b> 여섯 갈래로 나눠 %d종을 모았습니다. "
             "값은 2026년 12월 16~17일 각 판매처 상품 페이지의 표시가 그대로이고, 쿠폰가가 따로 붙는 상품은 본문에 함께 적었습니다. "
             "접시와 머그가 한 벌로 오는 세트부터 젓가락 6,000원대까지, 손님 수와 예산에 맞춰 고르는 순서로 정리했습니다.</p>") % len(ids)
    body += table(["상품", "가격", "판매처", "쓰임"], [tw_row(BY[i]) for i in ids])
    body += callout("<b>배송비·쿠폰을 같이 보세요</b> — 오늘의집 코렐 삼절접시, 크리에이터샵 세 상품은 배송비가 따로 붙습니다. "
                    "식빵 세트와 빈티지 브런치 세트는 쿠폰가가 각 21,165원, 수저세트는 19,465원으로 표시됩니다.")

    body += "<h2>식기 4종 — 접시와 한 상 세트</h2>"
    body += ("<p>상차림의 뼈대는 접시와 한 상 세트입니다. 보프렌즈 식빵 플레이트 앤 머그세트는 접시가 160×195×22mm로 파여 있고 "
             "머그가 270ml라 빵과 과일을 올려 두기 좋습니다. 정가 39,000원에서 36% 내린 24,900원이고, 식기세척기·전자레인지·오븐에 "
             "넣을 수 있습니다. 리뷰는 364개에 평점 4.9입니다(12.17 확인).</p>")
    body += ("<p>빈티지 브런치 1인세트는 머그 1P와 플레이트 1P 구성으로 정가 35,000원에서 28% 내린 24,900원입니다. "
             "수저세트는 수저·젓가락·받침까지 오고 수저는 304 스테인리스, 받침은 도자기입니다. 무료배송으로 12/22(화) 이내 도착 예정으로 표시되어 있습니다(12.17 확인).</p>")
    body += picks([(i, TABLEWARE_NOTE.get(i, ""), TABLEWARE_TAG.get(i, "")) for i in plates])
    body += callout("<b>코렐 삼절접시는 지금 구매 버튼이 닫혀 있습니다</b> — 22cm 한 접시에 세 칸이 나뉜 모델(KI0426012)이지만, "
                    "2026년 12월 17일 08:00 확인 시에도 일시 판매정지 상태였습니다. 재개 여부는 상품 페이지에서 확인하세요.")

    body += "<h2>머그 3종 — 손님 수만큼 맞추기</h2>"
    body += ("<p>잔은 같은 상품을 여러 개 사는 편이 식탁이 정돈돼 보입니다. 값이 가장 낮은 뚜껑 머그는 레드 한 색에 하트 손잡이와 "
             "뚜껑이 붙어 있어 마시다 남은 음료를 덮어 둘 수 있습니다. 엔젤 키티 다이컷 머그는 280ml·12×10cm로 이 목록에서 가장 비싸지만, "
             "손님 한 사람 몫으로 눈에 띄는 잔입니다. 크리에이터샵 도자기 머그잔은 커플컵으로 묶어 파는 상품이라 2개를 맞추기 좋습니다.</p>")
    body += picks([(i, TABLEWARE_NOTE.get(i, ""), TABLEWARE_TAG.get(i, "")) for i in mugs])

    body += "<h2>볼·텀블러 5종 — 물과 간식</h2>"
    body += ("<p>음료는 무엇을 담느냐로 갈립니다. 시리얼볼은 과일·간식 그릇으로도 쓰고, 250ml 빨대컵은 아이 손님 몫입니다. "
             "스텐 텀블러 350ml와 빨대 보온보냉 500ml, 700ml 텀블러는 소재와 용량이 달라 같은 식탁에 놓아도 쓰임이 겹치지 않습니다.</p>")
    body += picks([(i, TABLEWARE_NOTE.get(i, ""), TABLEWARE_TAG.get(i, "")) for i in cups])

    body += "<h2>수저·젓가락 2종 — 1인 세팅</h2>"
    body += ("<p>수저세트를 골랐다면 젓가락만 더하면 1인 세팅이 끝납니다. 빅리본 슬라이드 젓가락은 16.5cm, 마슈구미는 16cm 대나무 "
             "3P 세트입니다. 둘 다 6,000원대지만 크리에이터샵 상품이라 배송비 3,000원이 붙습니다.</p>")
    body += picks([(i, TABLEWARE_NOTE.get(i, ""), TABLEWARE_TAG.get(i, "")) for i in cutlery])

    body += "<h2>식탁 위 소품 4종 — 티슈·장식·타월·풍선</h2>"
    body += ("<p>상차림은 그릇만으로 완성되지 않습니다. 레드클래식 티슈커버는 무료배송이고, 아직 리뷰는 없습니다(스크랩 90). "
             "크리스마스 인형 장식은 식탁 한쪽이나 트리에 걸고, 핸드타월 4장은 손님 손 닦이용으로 나눠 둘 수 있습니다. "
             "링커벌룬 세트는 숫자풍선이 빠진 구성이라 나이 표시가 필요하면 따로 사야 합니다.</p>")
    body += picks([(i, TABLEWARE_NOTE.get(i, ""), TABLEWARE_TAG.get(i, "")) for i in decor])

    body += "<h2>뒷정리 3종 — 설거지와 손 씻기</h2>"
    body += ("<p>파티가 끝나면 설거지가 남습니다. 스펀지 수세미 5,300원과 압축 수세미 6,900원은 주방에서 쓰고, 핸드워시 세트는 용기 490ml에 "
             "리필 450ml가 3개 들어 있어 손님을 받는 동안 화장실·주방에 나눠 둘 수 있습니다. 세 상품 모두 오늘의집 공식 상품 페이지로 "
             "바로 연결됩니다.</p>")
    body += picks([(i, TABLEWARE_NOTE.get(i, ""), TABLEWARE_TAG.get(i, "")) for i in clean])

    body += "<h2>손님 넷 상차림 예시 — %d종, 표시가 합계 %s</h2>" % (len(cart), won(cart_sum))
    body += ("<p>네 명이 앉는 식탁을 처음부터 맞춘다면 이렇게 담습니다. 접시와 머그가 한 벌씩 오는 세트에 공용으로 쓸 수저세트와 볼, "
             "손님이 오기 전에 꺼내 둘 티슈커버와 핸드타월, 끝나고 쓸 수세미까지입니다. 같은 상품을 두 개씩 늘리면 그만큼 금액이 올라갑니다.</p>")
    body += "<ul>" + "".join("<li>%s · %s</li>" % (esc(BY[i]["title"]), esc(price(BY[i]))) for i in cart) + "</ul>"
    body += callout("<b>표시가 합계 %s</b> · 쿠폰을 쓰면 식빵 세트 21,165원·수저세트 19,465원으로 더 내려갑니다. "
                    "배송비는 판매처와 주문 단위에 따라 따로 붙으니 결제 화면의 총액으로 확인하세요." % won(cart_sum))

    body += "<h2>사는 순서</h2>"
    body += steps([
        "<b>손님 수</b>부터 셉니다. 접시·머그·수저는 1인 1개씩 늘어나고, 볼과 텀블러는 두세 명이 나눠 씁니다.",
        "<b>한 상 세트</b>를 먼저 고릅니다. 식빵 플레이트 앤 머그세트와 빈티지 브런치 세트는 접시와 머그가 같이 와 개수를 맞추기 쉽습니다.",
        "<b>배송일</b>을 확인합니다. 도착 예정일은 주문 시점과 판매처에 따라 달라지니, 파티 날짜에서 거꾸로 계산해 상품 페이지에서 확인하세요.",
        "<b>식기세척기·전자레인지</b> 사용 가능 표시를 봅니다. 표에 적힌 것은 식빵 세트뿐이니, 나머지는 상품 페이지 설명을 직접 확인하세요.",
        "마지막에 <b>식탁 소품과 뒷정리</b>를 담습니다. 티슈커버·핸드타월·수세미는 값이 낮아 배송비 비중이 커지니 한 주문에 묶는 편이 낫습니다.",
    ])
    body += note_box("가격·구성·배송은 오늘의집·네이버 크리에이터샵 2026.12.17, 쿠팡 2026.12.16 상품 페이지에서 확인한 값입니다. "
                     "표시가·재고·도착 예정일은 판매자와 옵션에 따라 자주 바뀌고, 코렐 삼절접시는 확인 시점에 일시 판매정지였습니다. "
                     "배송 도착 예정일 표기는 12.18 기준으로 판매처 확인 안내로 정리했습니다. "
                     "제휴 표기가 있는 링크로 구매하면 오늘의키티가 수수료를 받고, 구매 가격은 판매처와 같습니다.")
    return dict(
        slug="home-party-tableware", num="13", kick="연말 홈파티 식기", upd="2027-01-02", extra=" · 배송 표기 정정 · 1.2 기준",
        h1="연말 홈파티 상차림 — 키티 식기·머그·소품 21종",
        seo_title="연말 홈파티 키티 식기 21종 (식빵 플레이트·삼절접시·머그 가격)",
        desc="연말 홈파티 상차림에 쓰는 키티 식기·머그·텀블러·식탁 소품 21종. 식빵 플레이트 앤 머그세트 24,900원, 코렐 삼절접시 19,900원, 빨대 보냉 텀블러 500ml 16,750원까지 2026년 12월 16~17일 판매처 표시가로 정리했습니다.",
        lead=("크리스마스와 연말 모임에 꺼낼 키티 상차림 21종입니다. 접시·수저 같은 식기 4종, 머그 3종, 볼과 텀블러 5종, "
              "수저·젓가락 2종, 식탁 소품 4종, 파티 뒤 설거지까지 3종을 판매처 표시가 그대로 담았습니다."),
        hero=img(BY["ohou-kitty-bread-plate-mug"]), hero_credit=credit(BY["ohou-kitty-bread-plate-mug"]), body=body)


# ---------------------------------------------------------------- privacy
def page_privacy():
    body = """
<p>오늘의키티(todaykitty.kr)는 헬로키티·산리오 신상 정보를 정리해 보여주는 개인 운영 정보 페이지입니다. 회원가입·로그인 없이 볼 수 있고, 이름·전화번호 같은 개인정보를 직접 받지 않습니다.</p>
<h2 class="first">1. 자동으로 기록되는 정보</h2>
<p>방문 통계를 위해 Google Analytics 4를 사용합니다. 이때 접속 기기·브라우저 정보, 방문 페이지, 머문 시간, 대략적인 지역(도시 수준), 유입 경로가 쿠키를 통해 수집됩니다. 이름·주민번호·전화번호·상세 주소는 수집하지 않습니다.</p>
<h2>2. 이용 목적</h2>
<ul>
<li>어떤 상품·가이드가 읽히는지 확인해 목록 순서와 내용을 고칩니다.</li>
<li>페이지 오류·느린 구간을 찾아 고칩니다.</li>
<li>문의를 보내주신 경우 그 내용에 답장합니다.</li>
</ul>
<h2>3. 제휴 링크와 쿠키</h2>
<p>이 페이지의 버튼 중 <b>제휴</b> 표기가 있는 링크는 쿠팡파트너스·네이버 쇼핑커넥트 등 제휴 프로그램 링크입니다. 이 링크를 눌러 이동하면 해당 사업자가 쿠키를 두어 구매 여부를 확인하고, 구매가 이루어지면 오늘의키티가 일정액의 수수료를 받습니다. 구매 가격은 같고, 구매자 정보가 오늘의키티로 넘어오지 않습니다. 쿠키는 브라우저 설정에서 거부·삭제할 수 있으며, 이 경우에도 페이지는 그대로 볼 수 있습니다.</p>
<h2>4. 보관과 위탁</h2>
<p>방문 통계는 Google LLC의 Google Analytics 4에 저장되고 보관 기간은 해당 서비스 설정을 따릅니다. 문의 메일은 답장과 기록 확인 목적으로만 보관하며, 목적이 끝나면 지웁니다. 그 밖의 제3자에게 정보를 넘기지 않습니다.</p>
<h2>5. 문의·열람·삭제</h2>
<p>본인이 남긴 정보의 열람·정정·삭제를 원하시면 <b>todaykitty.kr@gmail.com</b> 또는 인스타그램 DM <b>@todaykitty.kr</b>로 알려주세요. 확인 후 지체 없이 처리합니다.</p>
<h2>6. 운영자</h2>
<p>오늘의키티(개인 운영) · 문의 todaykitty.kr@gmail.com · 인스타그램 @todaykitty.kr</p>
<p class="note-box">이 방침은 2026년 12월 12일부터 적용합니다. 내용이 바뀌면 이 페이지에 먼저 적고 시행일을 고칩니다.</p>
"""
    return dict(
        slug="privacy", num="", kick="안내",
        h1="개인정보처리방침",
        seo_title="개인정보처리방침",
        desc="오늘의키티(todaykitty.kr)가 자동으로 기록하는 정보(Google Analytics 4), 제휴 링크 쿠키, 보관과 문의·삭제 방법을 안내합니다.",
        lead="오늘의키티가 받는 정보와 쓰는 방법을 정리했습니다. 2026년 12월 12일 시행.",
        hero="", hero_credit="", body=body)


def privacy_page():
    p = page_privacy()
    url = BASE + "privacy.html"
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps({
        "@context": "https://schema.org", "@type": "WebPage", "name": "개인정보처리방침",
        "url": url, "inLanguage": "ko-KR",
        "isPartOf": {"@type": "WebSite", "name": "오늘의키티", "url": BASE},
        "dateModified": UPD,
    }, ensure_ascii=False))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>개인정보처리방침 · 오늘의키티</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:title" content="개인정보처리방침 · 오늘의키티">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="오늘의키티">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="./favicon.ico">
<link rel="icon" type="image/png" sizes="192x192" href="./assets/logo/favicon-192.png">
<link rel="apple-touch-icon" href="./assets/logo/apple-touch-icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{CSS}</style>
{style_block()}
{ld}
</head>
<body>
{header_html("./")}<main>
  <nav class="crumb" aria-label="현재 위치"><a href="./index.html">홈</a> › <span>개인정보처리방침</span></nav>
  <article>
    <p class="kicker">안내 · 2026.12.12 시행</p>
    <h1>개인정보처리방침</h1>
    <p class="lead">{esc(p['lead'])}</p>
    {p['body']}
    <div class="cta-box">
      <b>문의는 메일로 받습니다</b>
      <p>정보 열람·정정·삭제, 제휴·광고 문의 모두 같은 주소로 보내주세요.</p>
      <a href="mailto:todaykitty.kr@gmail.com">todaykitty.kr@gmail.com</a>
    </div>
  </article>
</main>
<footer class="site">
  <div class="foot">
    <p><b>오늘의키티</b> · 헬로키티·산리오 신상 매거진 (개인 운영)</p>
    <p>© 2026 오늘의키티. 산리오·각 브랜드와 공식 제휴 관계가 아닙니다.</p>
    <p>문의 <a href="mailto:todaykitty.kr@gmail.com">todaykitty.kr@gmail.com</a> · 인스타그램 <a href="https://www.instagram.com/todaykitty.kr/" target="_blank" rel="noopener">@todaykitty.kr</a></p>
  </div>
</footer>
</body>
</html>
"""


BUILDERS = {
    "verish": page_verish, "stock": page_stock, "popup": page_popup,
    "gift-budget": page_gift_budget, "magsafe": page_magsafe,
    "japan-dec": page_japan_dec, "beauty": page_beauty, "desk": page_desk,
    "home-living": page_home_living, "puroland-trip": page_puroland_trip,
    "winter-room": page_winter_room, "holiday-gift": page_holiday_gift,
    "home-party-tableware": page_home_party_tableware,
}


def body_text(html_text):
    t = re.sub(r"<script.*?</script>", " ", html_text, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def main():
    check_only = "--check" in sys.argv
    OUT.mkdir(exist_ok=True)
    total = 0
    for slug, builder in BUILDERS.items():
        meta = builder()
        page = render_page(meta["slug"], meta["num"], meta["kick"], meta["h1"], meta["seo_title"],
                           meta["desc"], meta["lead"], meta["hero"], meta["body"], meta["hero_credit"],
                           meta.get("upd"), meta.get("extra", ""))
        chars = len(body_text(meta["body"]))
        total += chars
        print("guides/%-12s %6d자  %s" % (slug + ".html", chars, meta["h1"]))
        if chars < 1000:
            sys.exit("본문이 1,000자 미만: " + slug)
        if not check_only:
            (OUT / (slug + ".html")).write_text(page, encoding="utf-8")
    print("privacy.html")
    if not check_only:
        (HERE / "privacy.html").write_text(privacy_page(), encoding="utf-8")
    print("본문 합계 %d자 · %s" % (total, "검사만" if check_only else "생성 완료"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
