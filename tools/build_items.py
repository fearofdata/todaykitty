#!/usr/bin/env python3
"""상품별 정적 상세 페이지(/items/<id>.html)와 전체 목록(items/index.html),
그리고 index.html의 스크립트 없는 전체 상품 목록(<noscript>)을 data.json에서 생성한다.

왜 필요한가
- 메인은 data.json을 JS로 읽어 그리기 때문에, 자바스크립트를 실행하지 않는
  검색엔진·AI 크롤러에게는 상품명·가격·설명이 보이지 않았다(2026-12-13 점검).
- 모달+해시(#id) 방식이라 상품 하나를 공유할 URL도 없었다.

이 스크립트가 만드는 것
- items/<id>.html      : 상품 1건 = 고유 title·description·canonical·OG·JSON-LD
                         (사진+확실한 원화 가격이 있으면 Product, 팝업은 Event, 그 밖은 ItemPage)
                         + 판매처(제휴 직링크 우선)·가격표·재고 확인 방법·확인 기준일
- items/index.html     : 177종 전체 목록(HTML 사이트맵) — 카테고리별 링크
- index.html <noscript>: 같은 목록을 메인에도 넣어 JS 없는 크롤러가 전 상품을 읽게 한다

숫자·문구는 전부 data.json에서 읽는다. 스크립트에는 틀만 둔다.
    python3 tools/build_items.py          # 생성
    python3 tools/build_items.py --check  # 쓰지 않고 검증만
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_nav import header_html, style_block  # noqa: E402  전 페이지 공통 상단 헤더

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "data.json"
INDEX = HERE / "index.html"
ITEMS_DIR = HERE / "items"
BASE = "https://todaykitty.kr/"

CAT_START = "<!-- STATIC-CATALOG:START (tools/build_items.py 생성 · 직접 수정하지 말 것) -->"
CAT_END = "<!-- STATIC-CATALOG:END -->"
CSS_START = "/* STATIC-CATALOG:START (tools/build_items.py 생성) */"
CSS_END = "/* STATIC-CATALOG:END */"

# 제휴 키 → 프로그램 이름(대가성 고지에 쓴다). affiliate-config.js의 partner 값과 맞춘다.
PROGRAM = {
    "coupang": "쿠팡파트너스",
    "naver": "네이버 쇼핑커넥트",
    "ohou": "오늘의집 큐레이터",
    "klook": "링크프라이스 · 클룩",
    "kyobo": "링크프라이스 · 교보문고",
    "gmarket": "링크프라이스 · G마켓",
    "oliveyoung": "올리브영 큐레이터",
    "musinsa": "무신사",
    "kream": "KREAM",
    "29cm": "29CM 큐레이터",
    "ably": "에이블리 셀렉샵",
    "kakaogift": "카카오톡 선어필리에이트",
}

CHANNEL_LABEL = {
    "coupang": "쿠팡", "naver": "네이버", "ohou": "오늘의집", "klook": "클룩",
    "kyobo": "교보문고", "gmarket": "G마켓", "oliveyoung": "올리브영",
    "musinsa": "무신사", "kream": "KREAM", "29cm": "29CM", "ably": "에이블리",
    "kakaogift": "카카오 선물하기",
}

STATUS_ORDER = {"PreOrder": 0, "InStock": 1, "OutOfStock": 2, "SoldOut": 3}

# ---------- GA4 · 클릭 트래킹 (index.html · guides/*.html 과 같은 값) ----------
GA_ID = "G-Q8MB34WJS9"
GA_TAG = """<!-- Google tag (gtag.js) · GA4 오늘의키티 -->
<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', '%s');
</script>""" % (GA_ID, GA_ID)

# kitty-track.js 캐시 버전 — kitty-track.js 를 고치면 이 값을 올린다(전 페이지 같은 값).
TRACK_VERSION = "20261215items"
TRACK_JS = '<script src="../kitty-track.js?v=%s"></script>' % TRACK_VERSION

# 제휴 키 → 화면에 보이는 판매처 이름 (data-vendor-label). tools/build_guides.py 와 같은 표.
VENDOR_LABELS = {
    "coupang": "쿠팡(파트너스)", "naver": "네이버 브랜드커넥트", "ohou": "오늘의집",
    "klook": "클룩(Klook)", "kyobo": "교보문고", "gmarket": "G마켓",
    "oliveyoung": "올리브영", "musinsa": "무신사", "kream": "크림(KREAM)",
    "29cm": "29CM", "ably": "에이블리", "kakaogift": "카카오 선물하기",
}

# 구매가 실제로 되는 판매처 호스트. Offer.url 은 이 목록에 있는 페이지에만 붙인다.
# (보도 기사·인스타그램·발매 안내를 구매처처럼 쓰지 않기 위한 목록 · 2026-12-13)
SHOP_HOSTS = (
    "coupang.com", "cshop.naver.com", "smartstore.naver.com", "brand.naver.com",
    "kream.co.kr", "oliveyoung.co.kr", "ohou.se", "musinsa.com", "daisomall.co.kr",
    "kyobobook.co.kr", "kurly.com", "klook.com", "gmarket.co.kr", "29cm.co.kr",
    "a-bly.com", "pji.co.kr", "bgfretail.com", "casetify.com", "uniqlo.com",
    "yz-store.com", "hkds.jp", "verish.me", "urban-sophistication.com",
)


def esc(s):
    return (str(s if s is not None else "")
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def track_attrs(it, vendor="", kind="channel", link_kind="channel_direct"):
    """구매·판매처 링크의 클릭 트래킹 속성 — kitty-track.js bindPage() 가 읽는다.

    link_kind 는 수익 정산 기준값(index.html 의 linkKindFor 와 같은 어휘)
      direct_affiliate   상품별 제휴 직링크
      search_fallback    제휴 코드 없이 판매처 검색으로 나가는 링크
      channel_direct     판매처 자체 페이지(공식·재고 확인처)
    vendor 를 비우면 kitty-track.js 가 URL 호스트로 판매처를 추정한다.
    """
    parts = []
    if vendor:
        parts.append('data-vendor="%s"' % esc(vendor))
        parts.append('data-vendor-label="%s"'
                     % esc(VENDOR_LABELS.get(vendor) or CHANNEL_LABEL.get(vendor) or vendor))
    parts += [
        'data-track="1"',
        'data-kind="%s"' % esc(kind),
        'data-link-kind="%s"' % esc(link_kind),
        'data-item="%s"' % esc(it["id"]),
        'data-item-title="%s"' % esc(it["title"]),
    ]
    return " ".join(parts)


def price_int(price):
    digits = re.sub(r"[^0-9]", "", str(price or ""))
    return int(digits) if digits else 0


def price_token(price):
    """표시용 가격 문자열 → 구조화 데이터에 쓸 숫자. 확실한 원화만 통과시킨다.

    2026-12-13 이전에는 문자열의 숫자를 전부 이어 붙여("6만 원 이상" → 6원,
    "2,300~15,900엔" → 230015900원) 구조화 데이터 가격이 실제와 달랐다.
    지어낼 수 없는 값은 None 을 돌려주고, 부르는 쪽이 Product 대신 ItemPage를 쓴다.

    "24,900원"      → ("single", 24900)
    "각 19,900원"    → ("single", 19900)   구성별 같은 가격
    "11,900원~"     → ("from", 11900)     최저가만 확실할 때
    "6만 원 이상"    → (None, None)        구매 조건이지 가격이 아니다
    "2,300~15,900엔" → (None, None)        엔화·범위
    ""              → (None, None)
    """
    p = str(price or "").strip()
    m = re.fullmatch(r"(?:각\s*)?([0-9][0-9,]*)\s*원", p)
    if m:
        return "single", int(m.group(1).replace(",", ""))
    m = re.fullmatch(r"([0-9][0-9,]*)\s*원\s*~\.*", p)
    if m:
        return "from", int(m.group(1).replace(",", ""))
    return None, None


def purchase_url(it):
    """Offer.url — 실제로 구매가 되는 판매처 페이지.

    구글 스펙(Offer.url): "A URL of the product web page from which a shopper can
    purchase the product." 오늘의키티는 판매자가 아니라 판매처로 보내는 큐레이션이므로
    자기 상세 페이지가 아니라 판매처 페이지를 넣는다(2026-12-13).

    data.json 의 link 는 상품 페이지일 때도 있고 출시 보도 기사(연합뉴스·조선비즈·
    PR TIMES·인스타그램)일 때도 있어 호스트를 보고 골른다. 구매 페이지가 없으면
    url 을 넣지 않는다(스펙: 생략 가능. 기사 링크를 구매처처럼 쓰면 안 된다).
    """
    cands = [str(it.get("link") or "")]
    cands += [str((c or {}).get("url") or "") for c in it.get("channels") or []]
    for u in cands:
        u = u.strip()
        if not u.startswith("http"):
            continue
        host = re.sub(r"^https?://([^/]+).*$", r"\1", u).lower()
        if any(host == h or host.endswith("." + h) for h in SHOP_HOSTS):
            return u
    return ""


def img_src(path, prefix):
    """data.json 이미지 경로 → 페이지 기준 상대 경로. 없으면 빈 문자열."""
    p = (path or "").split("?")[0]
    if not p:
        return ""
    q = path.split("?", 1)[1] if "?" in path else ""
    p = p.lstrip("./")
    url = prefix + p
    return url + ("?" + q if q else "")


def img_abs(path):
    p = (path or "").split("?")[0]
    if not p:
        return ""
    return p if p.startswith("http") else BASE + p.lstrip("./")


def spec_rows(it):
    return [(str(k), str(v)) for k, v in (it.get("specs") or []) if k]


def stock_text(it):
    return " ".join(v for k, v in spec_rows(it) if k == "재고")


def status_of(it, ref):
    """index.html 상태 판단(statusOf)과 같은 기준: 종료 → 일시품절 → 예약 → 판매 중."""
    d = it.get("dday") or {}
    to = d.get("to")
    if to and to < ref:
        return {"key": "ended", "label": "종료", "schema": "https://schema.org/SoldOut",
                "tone": "ended"}
    badge = str(it.get("badge") or "")
    stock = stock_text(it)
    partial = "일부" in stock
    soldout = ("일시품절" in badge) or ("일시품절" in stock and not partial)
    if soldout:
        return {"key": "soldout", "label": "일시품절", "schema": "https://schema.org/OutOfStock",
                "tone": "ended"}
    if d.get("type") == "upcoming" and d.get("from"):
        import datetime as _dt
        try:
            left = (_dt.date.fromisoformat(d["from"]) - _dt.date.fromisoformat(ref)).days
        except ValueError:
            left = None
        tag = ((d.get("label") or "오픈") + " 입고 예정").strip()
        if left is not None:
            tag += " D-%d" % left if left > 0 else (" D-DAY" if left == 0 else "")
        return {"key": "upcoming", "label": tag, "schema": "https://schema.org/PreOrder",
                "tone": "hot"}
    if d.get("type") == "always" or (not d.get("from") and not d.get("to")):
        return {"key": "always", "label": "상시 판매", "schema": "https://schema.org/InStock",
                "tone": "always"}
    return {"key": "live", "label": "판매 중", "schema": "https://schema.org/InStock",
            "tone": "live"}


def date_label(it):
    return str(it.get("date") or it.get("date_label") or "").replace("-", ".")


def first_affiliate(it):
    links = it.get("affiliate_links") or {}
    if not isinstance(links, dict):
        return None
    for key, url in links.items():
        if isinstance(url, str) and url.strip():
            return key, url.strip()
    return None


def item_url(it):
    return BASE + "items/" + it["id"] + ".html"


def load_channel_search_templates():
    """affiliate-config.js 의 채널별 searchTemplate 을 그대로 읽는다.

    검색 URL 을 파이썬에 따로 적어 두면 index.html 과 두 곳이 어긋나므로 JS 설정
    파일에서 직접 가져온다(tools/test_fallback_cta.py 가 같은 값을 대조한다).
    """
    src = (HERE / "affiliate-config.js").read_text(encoding="utf-8")
    i = src.find("\n  affiliate: {")
    if i < 0:
        return {}
    start = src.index("{", i)
    depth = 0
    end = None
    for j in range(start, len(src)):
        ch = src[j]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = j
                break
    if end is None:
        return {}
    body = src[start:end]
    out = {}
    for m in re.finditer(r'\n    "?([A-Za-z0-9]+)"?\s*:\s*\{(.*?)\n    \}', body, re.S):
        t = re.search(r'searchTemplate:\s*"([^"]*)"', m.group(2))
        if t and t.group(1):
            out[m.group(1)] = t.group(1)
    return out


SEARCH_TEMPLATE = load_channel_search_templates()
# 무제휴 상품 상세 페이지에 붙이는 기본 검색 CTA (index.html 모달의 .buy-alt 와 같은 채널)
SEARCH_CTA = (("coupang", "쿠팡에서 검색"), ("naver", "네이버 쇼핑에서 검색"))


CSS = """
.static-cat{margin:26px 0 0;border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px;background:#fff}
.static-cat h2{font-size:16px;margin:0 0 6px;letter-spacing:-.03em}
.static-cat p.cat-lead{margin:0 0 14px;font-size:12.5px;color:var(--sub);line-height:1.7}
.static-cat h3{font-size:12px;font-weight:800;color:var(--rose);letter-spacing:.04em;margin:18px 0 8px}
.static-cat ul{list-style:none;margin:0;padding:0}
.static-cat li{padding:7px 0;border-bottom:1px solid var(--line);font-size:12.5px;line-height:1.55;
  display:flex;gap:8px;flex-wrap:wrap;align-items:baseline}
.static-cat li:last-child{border-bottom:0}
.static-cat li a{font-weight:700;color:var(--ink)}
.static-cat li a:hover{color:var(--rose)}
.static-cat li span.pr{color:var(--rose);font-weight:800;font-variant-numeric:tabular-nums}
.static-cat li span.st{color:var(--muted);font-size:11.5px}
"""

PAGE_CSS = """
:root{--bg:#fff;--ink:#16151A;--ink2:#33323B;--sub:#6C6A77;--muted:#9B99A5;--line:#EFEFF2;--line2:#E3E3E9;
--rose:#E6004C;--soft:#FFF2F6;--roseline:#FFD3E1;--cream:#FFF7FA;--butter:#FFF6DC;--radius:14px}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);line-height:1.7;letter-spacing:-.005em;
font-family:"Pretendard","Pretendard Variable",-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
header.site{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.95);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.bar{max-width:860px;margin:0 auto;padding:11px 20px;display:flex;align-items:center;gap:14px}
.logo{display:flex;align-items:center;gap:8px;flex:none}
.logo .lg{height:28px;width:auto;display:block}
nav.top{margin-left:auto;display:flex;align-items:center;gap:15px;font-size:12.5px;color:var(--sub);flex-wrap:wrap}
nav.top a:hover{color:var(--ink)}
nav.top a.cur{display:inline-flex;padding:6px 12px;border-radius:999px;background:var(--rose);border:1px solid var(--rose);color:#fff;font-weight:800;font-size:12px}
main{max-width:820px;margin:0 auto;padding:0 20px 70px}
.crumb{font-size:11.5px;color:var(--muted);padding:16px 0 0}
.crumb a:hover{color:var(--ink)}
.kicker{margin:18px 0 8px;font-size:11px;font-weight:800;letter-spacing:.14em;color:var(--rose)}
h1{font-size:clamp(22px,4.2vw,32px);line-height:1.3;font-weight:900;letter-spacing:-.04em;margin:0 0 10px;word-break:keep-all}
.lead{font-size:14.5px;color:var(--sub);margin:0 0 10px;line-height:1.75;word-break:keep-all}
.meta{font-size:11.5px;color:var(--muted);margin:0 0 20px;display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.meta .dot{width:3px;height:3px;border-radius:50%;background:var(--line2)}
.buybox{border:1px solid var(--line);border-radius:16px;padding:16px 18px;background:#fff;margin:0 0 22px}
.buybox .row{display:flex;gap:14px;align-items:flex-start;justify-content:space-between;flex-wrap:wrap}
.buybox .p{font-size:24px;font-weight:900;color:var(--rose);letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.buybox .st{display:inline-flex;font-size:11px;font-weight:800;padding:3px 9px;border-radius:999px;background:var(--soft);color:var(--rose);border:1px solid var(--roseline)}
.buybox .st.ended{background:#F5F5F7;color:#6C6A77;border-color:#E3E3E9}
.buybox .sub{font-size:12px;color:var(--sub);margin:8px 0 0;line-height:1.65}
.btns{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.btn{display:inline-flex;align-items:center;gap:6px;border-radius:9px;padding:11px 16px;font-size:12.5px;font-weight:800;border:1px solid transparent}
.btn.main{background:var(--rose);color:#fff}
.btn.main:hover{background:#C90043}
.btn.quiet{background:#fff;border-color:var(--line2);color:var(--ink2)}
.btn.quiet:hover{border-color:#FFB3CC;background:#FFFAFB}
.btn .tag{font-size:9.5px;font-weight:800;background:rgba(255,255,255,.24);border-radius:4px;padding:1px 5px;letter-spacing:.02em}
.disc{font-size:10.5px;color:var(--muted);line-height:1.6;margin:10px 0 0}
.hero{margin:0 0 6px;border-radius:16px;overflow:hidden;border:1px solid var(--line);background:var(--soft);line-height:0}
.hero img{width:100%;display:block;aspect-ratio:1/1;object-fit:cover}
.hero.noimg{aspect-ratio:16/9;display:flex;align-items:center;justify-content:center;font-size:56px;line-height:1}
figcaption{font-size:10.5px;color:var(--muted);margin:6px 0 22px;line-height:1.5}
h2{font-size:17px;font-weight:900;letter-spacing:-.03em;margin:32px 0 10px;padding-top:18px;border-top:1px solid var(--line);word-break:keep-all}
h2.first{border-top:0;padding-top:0;margin-top:24px}
p{margin:0 0 12px;font-size:14px;color:var(--ink2);word-break:keep-all}
ul,ol{margin:0 0 14px;padding-left:20px;font-size:13.5px;color:var(--ink2)}
li{margin:0 0 6px;line-height:1.7;word-break:keep-all}
b,strong{color:var(--ink)}
.tbl-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:6px 0 16px}
.gtbl{width:100%;border-collapse:collapse;font-size:13px}
.gtbl th,.gtbl td{border-bottom:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top;line-height:1.55;word-break:keep-all}
.gtbl th{width:30%;font-size:11px;font-weight:800;color:var(--muted);letter-spacing:.02em;white-space:nowrap;background:#FAFAFB}
.gtbl td.pr{color:var(--rose);font-weight:800;white-space:nowrap;font-variant-numeric:tabular-nums}
.note-box{background:var(--cream);border:1px solid var(--roseline);border-radius:10px;padding:13px 15px;font-size:12px;color:var(--sub);margin:16px 0;line-height:1.7}
.callout{background:var(--butter);border-radius:10px;padding:13px 15px;font-size:12.5px;line-height:1.7;margin:14px 0;color:#5C4A12}
.steps{counter-reset:s;list-style:none;padding:0;margin:12px 0 16px}
.steps li{counter-increment:s;position:relative;padding-left:30px;margin-bottom:9px;font-size:13.5px}
.steps li::before{content:counter(s);position:absolute;left:0;top:1px;width:20px;height:20px;border-radius:50%;
background:var(--soft);color:var(--rose);font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center;border:1px solid var(--roseline)}
.related{margin-top:36px;padding-top:20px;border-top:1px solid var(--line)}
.related h2{margin:0 0 10px;padding:0;border:0;font-size:14.5px}
.related ul{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
@media(max-width:640px){.related ul{grid-template-columns:1fr}}
.related a{display:block;border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:12.5px;font-weight:700;
line-height:1.45;color:var(--ink2);word-break:keep-all}
.related a:hover{border-color:#FFB3CC;background:#FFFAFB}
.related a span{display:block;font-size:10px;color:var(--rose);font-weight:800;margin-bottom:2px;letter-spacing:.05em}
footer.site{border-top:1px solid var(--line);background:#FAFAFB;margin-top:44px}
footer .foot{max-width:820px;margin:0 auto;padding:24px 20px 40px;font-size:11.5px;color:var(--muted);line-height:1.8}
footer .foot p{margin:0 0 8px;font-size:11.5px;color:var(--muted)}
footer .foot b,footer .foot strong{color:var(--ink2)}
footer .foot a{text-decoration:underline;text-decoration-color:var(--line2);color:var(--ink2)}
@media(max-width:640px){
.bar{flex-wrap:wrap;row-gap:6px;padding:9px 18px}
nav.top{flex-basis:100%;justify-content:flex-end;flex-wrap:nowrap;gap:12px;overflow-x:auto}
nav.top a{white-space:nowrap}
}
"""
PAGE_CSS += CSS


def head(title, desc, canonical, og_image, ld, prefix):
    og = ('<meta property="og:image" content="%s">' % esc(og_image)) if og_image else ""
    tw = ('<meta name="twitter:image" content="%s">' % esc(og_image)) if og_image else ""
    return f"""<!DOCTYPE html>
<!-- generated by tools/build_items.py · 직접 수정하지 말 것 -->
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{GA_TAG}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canonical)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:site_name" content="오늘의키티">
<meta property="og:locale" content="ko_KR">
{og}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
{tw}
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="{prefix}favicon.ico">
<link rel="icon" type="image/png" sizes="192x192" href="{prefix}assets/logo/favicon-192.png">
<link rel="apple-touch-icon" href="{prefix}assets/logo/apple-touch-icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{PAGE_CSS}</style>
{style_block()}
{ld}
</head>
"""


def header(prefix, active="", body_attrs=""):
    """상단 헤더는 tools/site_nav.py 한 곳에서 만든다(메인과 같은 탭 구성).

    상품 상세·전체 목록은 모두 메인의 '신상 목록' 탭 안에 있으므로 grid 를 켠다.
    body_attrs 로 <body> 에 트래킹 식별자(data-kitty-page 등)를 붙인다.
    """
    return "<body%s>\n" % body_attrs + header_html(prefix, active="grid")


def footer(prefix):
    return f"""<footer class="site">
  <div class="foot">
    <p><b>오늘의키티</b> · 헬로키티·산리오 신상 매거진 (개인 운영)</p>
    <p>© 2026 오늘의키티. 산리오·각 브랜드와 공식 제휴 관계가 아닙니다. 가격·재고·행사는 확인 시점 기준이며 판매처 안내가 우선입니다.</p>
    <p>대가성 고지 · <b>제휴</b> 표기가 있는 링크는 쿠팡파트너스·네이버 쇼핑커넥트·오늘의집 큐레이터·링크프라이스 등 제휴 프로그램 활동의 일환으로, 구매가 이루어지면 일정액의 수수료를 받을 수 있습니다. 구매 가격에는 영향이 없습니다.</p>
    <p>문의 <a href="mailto:todaykitty.kr@gmail.com">todaykitty.kr@gmail.com</a> · 인스타그램 <a href="https://www.instagram.com/todaykitty.kr/" target="_blank" rel="noopener">@todaykitty.kr</a> · <a href="{prefix}privacy.html">개인정보처리방침</a></p>
  </div>
</footer>
"""


def product_ld(it, st, ref):
    """상품 상세의 Product JSON-LD.

    구글 검색콘솔 'Merchant listings' 알림(2026-12-13) 대응 원칙
    - 상품 사진(image)은 필수 → 사진이 없으면 Product를 달지 않고 ItemPage로 내린다.
      없는 사진을 만들어 붙이지 않는다.
    - shippingDetails·hasMerchantReturnPolicy 는 구글 스펙에서 '권장'(필수 아님)이고,
      OfferShippingDetails 는 deliveryTime(처리·배송 소요일)과 shippingRate 를 필수로 받는데
      이 사이트는 판매자가 아니라 판매처 안내 허브라 확인된 배송 소요일·반품 기간이 없다.
      확인되지 않은 값을 넣지 않는다(2026-12-13 결정).
    - 판매자(seller)와 Offer.url 은 실제 판매처를 가리킨다.
    - brand 는 판매처명이 아니라 제조 브랜드 자리라서 넣지 않는다(쿠팡·올리브영은 브랜드가 아님).
    """
    img = img_abs(it.get("image"))
    kind, amount = price_token(it.get("price"))
    if not img or not kind:
        return None
    ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": it["title"],
        "url": item_url(it),
        "image": [img],
        "description": " ".join(x for x in [it.get("subtitle"), it.get("note")] if x),
        "category": it.get("category") or "",
        "inLanguage": "ko-KR",
        "isPartOf": {"@type": "WebSite", "name": "오늘의키티", "url": BASE},
    }
    seller = {"@type": "Organization", "name": it.get("store") or "오늘의키티"}
    buy = purchase_url(it)
    if kind == "single":
        ld["offers"] = {
            "@type": "Offer",
            "price": str(amount),
            "priceCurrency": "KRW",
            "availability": st["schema"],
            "seller": seller,
            "itemCondition": "https://schema.org/NewCondition",
        }
    else:
        ld["offers"] = {
            "@type": "AggregateOffer",
            "lowPrice": str(amount),
            "priceCurrency": "KRW",
            "availability": st["schema"],
        }
    if buy:
        ld["offers"]["url"] = buy
    return ld


def event_ld(it):
    """팝업·전시는 상품이 아니라 일정이 있는 행사다 → Event(기간·장소는 data.json 실측값)."""
    img = img_abs(it.get("image"))
    d = it.get("dday") or {}
    start = d.get("from")
    if not img or not start:
        return None
    place = ""
    for k, v in spec_rows(it):
        if k == "장소":
            place = v
    ld = {
        "@context": "https://schema.org",
        "@type": "Event",
        "name": it["title"],
        "url": item_url(it),
        "image": [img],
        "description": " ".join(x for x in [it.get("subtitle"), it.get("note")] if x),
        "startDate": start,
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": {
            "@type": "Place",
            "name": it.get("store") or place or "현장",
            "address": place or it.get("store") or "",
        },
    }
    if d.get("to"):
        ld["endDate"] = d["to"]
    return ld


def item_page_ld(it, st, ref):
    """상품 사진이나 확실한 가격이 없어 Product로 표시할 수 없는 페이지.

    페이지 자체는 그대로 색인되지만, 상품 리치 결과 대상이 아니라고 분명히 밝힌다.
    (사진 없는 Product는 구글에 'Missing field image'로 잡힌다 — 2026-12-13)
    """
    return {
        "@context": "https://schema.org",
        "@type": "ItemPage",
        "name": it["title"],
        "url": item_url(it),
        "description": desc_for(it, st, ref),
        "inLanguage": "ko-KR",
        "isPartOf": {"@type": "WebSite", "name": "오늘의키티", "url": BASE},
        "about": {"@type": "Thing", "name": it["title"],
                  "description": it.get("subtitle") or ""},
    }


def crumb_ld(it):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "오늘의키티", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "상품 전체", "item": BASE + "items/index.html"},
            {"@type": "ListItem", "position": 3, "name": it.get("category") or "상품",
             "item": BASE + "items/index.html#" + (it.get("category") or "")},
            {"@type": "ListItem", "position": 4, "name": it["title"], "item": item_url(it)},
        ],
    }


def ld_script(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(
        obj, ensure_ascii=False).replace("</", "<\\/")


def desc_for(it, st, ref):
    parts = []
    sub = (it.get("subtitle") or "").strip()
    if sub:
        parts.append(sub)
    parts.append("%s · %s" % (it.get("store") or "", it.get("price") or "가격 확인"))
    parts.append("%s 확인 기준 · 판매처·재고 확인 링크" % ref.replace("-", "."))
    s = " / ".join(parts)
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) > 150:
        s = s[:149].rstrip() + "…"
    return s


def title_for(it, st):
    t = it["title"]
    if len(t) > 38:
        t = t[:37].rstrip() + "…"
    price = it.get("price") or "가격 확인"
    return "%s · %s | 오늘의키티" % (t, price)


def render_item(it, ref, by_cat):
    st = status_of(it, ref)
    aff = first_affiliate(it)
    official = (it.get("link") or "").strip()
    img = img_src(it.get("image"), "../")
    img_a = img_abs(it.get("image"))
    rows = spec_rows(it)
    pt = it.get("price_table") or []
    guide = it.get("stock_guide") or {}
    cat = it.get("category") or ""
    site = it.get("store") or ""

    # ---------- 구매 버튼 (제휴 직링크 우선 · 2026-12-12 확정 규칙 유지) ----------
    btns = []
    disc = ""
    if aff:
        key, url = aff
        btns.append('<a class="btn main" href="%s" target="_blank" rel="sponsored nofollow noopener" %s>'
                    '%s에서 보기 <span class="tag">제휴</span> <span aria-hidden="true">→</span></a>'
                    % (esc(url), track_attrs(it, key, "affiliate", "direct_affiliate"),
                       esc(CHANNEL_LABEL.get(key, "판매처"))))
        if official and official != url:
            btns.append('<a class="btn quiet" href="%s" target="_blank" rel="noopener nofollow" %s>%s</a>'
                        % (esc(official), track_attrs(it), esc(it.get("link_label") or "공식 상품 페이지")))
        disc = ("이 버튼의 <b>제휴</b> 링크는 %s 활동의 일환으로 %s 페이지로 연결되며, 구매가 이루어지면 "
                "오늘의키티가 일정액의 수수료를 받을 수 있습니다. 구매 가격은 같습니다."
                % (esc(PROGRAM.get(key, "제휴 프로그램")), esc(CHANNEL_LABEL.get(key, "판매처"))))
    elif official:
        btns.append('<a class="btn main" href="%s" target="_blank" rel="noopener nofollow" %s>%s <span aria-hidden="true">→</span></a>'
                    % (esc(official), track_attrs(it), esc(it.get("link_label") or "판매처 페이지")))
        disc = "이 상품은 제휴 링크가 없어 판매처 공식 페이지로 바로 연결됩니다."
    else:
        btns.append('<span class="btn quiet">판매처 링크 없음</span>')

    # ---------- 무제휴 상품 기본 검색 CTA (2026-12-14) ----------
    # 제휴 직링크가 없어도 쿠팡·네이버 검색으로 구매 동선을 남긴다. URL 은
    # affiliate-config.js 의 searchTemplate 만 쓰고 sponsored 표기는 붙이지 않는다.
    if not aff and SEARCH_TEMPLATE:
        kw = str(it.get("coupang_keyword") or it["title"]).strip()
        search_btns = []
        for key, label in SEARCH_CTA:
            tpl = SEARCH_TEMPLATE.get(key)
            if not tpl:
                continue
            url = tpl.replace("{keyword}", quote(kw, safe=""))
            search_btns.append('<a class="btn quiet" href="%s" target="_blank" '
                               'rel="noopener nofollow" %s>%s</a>'
                               % (esc(url), track_attrs(it, kind="channel", link_kind="search_fallback"),
                                  esc(label)))
        if search_btns:
            btns.extend(search_btns)
            disc = ("이 상품은 전용 제휴 링크가 없어 판매처 페이지·검색 결과로 연결됩니다. "
                    "검색 버튼으로는 수수료가 발생하지 않습니다.")

    # ---------- 채널 목록 ----------
    chans = [c for c in (it.get("channels") or []) if c.get("url")]
    if chans:
        chan_html = "<ul>" + "".join(
            '<li><a href="%s" target="_blank" rel="noopener nofollow" %s>%s</a></li>'
            % (esc(c["url"]), track_attrs(it), esc(c.get("label") or c["url"])) for c in chans) + "</ul>"
    else:
        chan_html = ""

    # ---------- 가격표 ----------
    price_html = ""
    if len(pt) > 1:
        price_html = ('<div class="tbl-wrap"><table class="gtbl"><thead><tr><th>품명</th><th>발매·확인</th>'
                      '<th>가격</th><th>판매처</th></tr></thead><tbody>')
        for p in pt:
            price_html += "<tr><td>%s</td><td>%s</td><td class=\"pr\">%s</td><td>%s</td></tr>" % (
                esc(p.get("name") or it["title"]), esc(p.get("released") or ""),
                esc(p.get("price") or ""), esc(p.get("channel") or ""))
        price_html += "</tbody></table></div>"

    # ---------- 재고 확인 ----------
    stock_html = ""
    if guide.get("steps"):
        stock_html = ('<ol class="steps">' + "".join("<li>%s</li>" % esc(s) for s in guide["steps"]) + "</ol>")
    stock_tip = guide.get("tip") or ""

    # ---------- 사진 ----------
    if img:
        hero = ('<figure style="margin:0"><div class="hero"><img src="%s" alt="%s" decoding="async"></div>'
                '<figcaption>%s · %s 확인</figcaption></figure>'
                % (esc(img), esc(it["title"]), esc(it.get("imageCredit") or site or "판매처"), ref.replace("-", ".")))
    else:
        hero = ('<figure style="margin:0"><div class="hero noimg" aria-hidden="true">%s</div>'
                '<figcaption>판매처 사진이 없어 이름·가격만 표기합니다 · %s 확인</figcaption></figure>'
                % (esc(it.get("icon") or "🎀"), ref.replace("-", ".")))

    # ---------- 관련 상품 ----------
    peers = [x for x in by_cat.get(cat, []) if x["id"] != it["id"]][:6]
    rel = ""
    if peers:
        rel = ('<section class="related"><h2>같은 카테고리 — %s</h2><ul>%s</ul></section>'
               % (esc(cat), "".join(
                   '<li><a href="./%s.html"><span>%s</span>%s</a></li>'
                   % (esc(p["id"]), esc(p.get("price") or "가격 확인"), esc(p["title"])) for p in peers)))

    # 본문에서 한 번만 읽히게 정리: 판매 방식과 같은 말이면 날짜 라벨에서 뺀다
    dl = date_label(it)
    if it.get("sale_method") and dl.startswith(it["sale_method"]):
        dl = dl[len(it["sale_method"]):].lstrip(" ·")
        if not dl:
            dl = it.get("date_label") or ""
    core = [("판매가", it.get("price") or "가격 확인")]
    if site:
        core.append(("판매처", site))
    if it.get("sale_method"):
        core.append(("판매 방식", it["sale_method"]))
    if dl:
        core.append(("출시·확인", dl))
    if st["label"] != (it.get("sale_method") or ""):
        core.append(("상태", st["label"]))
    skip = {"판매가", "판매처", "가격"}
    extra = [(k, v) for k, v in rows if k not in skip]
    core_rows_html = "".join('<tr><th>%s</th><td%s>%s</td></tr>' % (
        esc(k), ' class="pr"' if k == "판매가" else '', esc(v)) for k, v in core)
    extra_rows_html = "".join('<tr><th>%s</th><td>%s</td></tr>' % (esc(k), esc(v)) for k, v in extra)
    sub_line = " · ".join(x for x in [site, it.get("sale_method") if it.get("sale_method") != "상시 판매" else "",
                                      dl or (it.get("date_label") if not dl else "")] if x)

    ttl = title_for(it, st)
    desc = desc_for(it, st, ref)
    if it.get("content_type") == "popup":
        ld_obj = event_ld(it)
    else:
        ld_obj = product_ld(it, st, ref)
    if ld_obj is None:            # 사진·가격이 확실치 않으면 상품이 아니라 안내 페이지로
        ld_obj = item_page_ld(it, st, ref)
    ld = ld_script(ld_obj) + "\n" + ld_script(crumb_ld(it))

    tabs = ""
    if it.get("tags"):
        tabs = " ".join("#" + str(t) for t in it["tags"])

    meta_bits = [ref.replace("-", "."), " 확인 기준"]
    if cat:
        meta_bits = [esc(cat), "dot", "오늘의키티 편집부", "dot"] + meta_bits
    bits = [cat, "오늘의키티 편집부", ref.replace("-", ".") + " 확인 기준", "가격·재고는 판매처 공지가 우선"]
    meta_html = '<p class="meta">%s</p>' % " · ".join(esc(b) for b in bits if b)

    # 클릭·페이지뷰 트래킹 식별자 — kitty-track.js 가 <body> 의 data-item 을 읽는다.
    body_attrs = ' data-kitty-page data-item="%s" data-item-title="%s" data-item-category="%s"' % (
        esc(it["id"]), esc(it["title"]), esc(cat))

    body = f"""{header("../", body_attrs=body_attrs)}
<main>
  <nav class="crumb" aria-label="현재 위치"><a href="../index.html">홈</a> › <a href="../items/index.html">상품 전체</a> › <span>{esc(cat or "상품")}</span></nav>
  <article>
    <p class="kicker">{esc(cat or "상품")} · 상품 정보</p>
    <h1>{esc(it["title"])}</h1>
    {('<p class="lead">' + esc(it['subtitle']) + '</p>') if it.get('subtitle') else ''}
    {meta_html}
    <div class="buybox">
      <div class="row">
        <div><span class="p">{esc(it.get("price") or "가격 확인")}</span></div>
        <div><span class="st {st['tone']}">{esc(st['label'])}</span></div>
      </div>
      <p class="sub">{esc(sub_line)}</p>
      <div class="btns">{''.join(btns)}</div>
      {('<p class="disc">' + disc + '</p>') if disc else ''}
    </div>
    {hero}
    <h2 class="first">가격·판매처 한눈에</h2>
    <div class="tbl-wrap"><table class="gtbl"><tbody>
      {core_rows_html}{extra_rows_html}
    </tbody></table></div>
    {('<p class="note-box">' + esc(it["sale_note"]) + '</p>') if it.get("sale_note") else ''}
    <h2>어디서 살 수 있나요</h2>
    <p>{esc(site)}에서 판매하는 상품입니다. 아래 링크는 모두 판매처로 이동합니다.</p>
    {chan_html}
    {('<h2>재고 확인 방법</h2>' + ('<p>%s 기준 안내입니다.</p>' % esc(guide.get("app") or site)) + stock_html +
      (('<p class="note-box">' + esc(stock_tip) + '</p>') if stock_tip else '')) if stock_html else ''}
    {('<h2>품목별 가격·판매처</h2>' + price_html) if price_html else ''}
    {('<h2>정리</h2><p>' + esc(it["note"]) + '</p>') if it.get("note") else ''}
    {('<p class="note-box">확인 기준 ' + esc(ref.replace("-", ".")) + ' · 가격·재고·행사 기간은 판매처 사정에 따라 달라질 수 있습니다. 결제 직전 금액을 한 번 더 확인하세요.</p>')}
    {('<p style="font-size:11.5px;color:var(--muted)">' + esc(tabs) + '</p>') if tabs else ''}
    {rel}
    <div class="note-box" style="margin-top:26px">
      <b>오늘의키티</b>는 국내에서 실제 판매 중인 헬로키티·산리오 신상을 모아 판매처·가격·재고 확인 방법을 정리합니다.
      <a href="../calendar.html" style="color:var(--rose);font-weight:700">신상 캘린더</a>와
      <a href="../items/index.html" style="color:var(--rose);font-weight:700">전체 상품 목록</a>도 함께 보세요.
    </div>
  </article>
</main>
{footer("../")}
{TRACK_JS}
</body>
</html>
"""
    return head(ttl, desc, item_url(it), img_a, ld, "../") + body


def render_index(data, cats, ref):
    groups = []
    for cat in cats:
        rows = [it for it in data if (it.get("category") or "") == cat]
        if not rows:
            continue
        lis = "".join(
            '<li><a href="./%s.html">%s</a><span class="pr">%s</span><span class="st">%s · %s</span></li>'
            % (esc(it["id"]), esc(it["title"]), esc(it.get("price") or "가격 확인"),
               esc(it.get("store") or ""), esc(status_of(it, ref)["label"]))
            for it in rows)
        groups.append('<h3 id="%s">%s · %d종</h3><ul>%s</ul>' % (esc(cat), esc(cat), len(rows), lis))
    ld = ld_script({
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "오늘의키티 전체 상품 목록",
        "url": BASE + "items/index.html",
        "description": "%s 확인 기준 국내에서 판매 중인 헬로키티·산리오 상품 %d종 목록." % (ref, len(data)),
        "isPartOf": {"@type": "WebSite", "name": "오늘의키티", "url": BASE},
    }) + "\n" + ld_script({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "오늘의키티", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "상품 전체", "item": BASE + "items/index.html"},
        ],
    })
    title = "전체 상품 목록 %d종 — 헬로키티·산리오 신상 | 오늘의키티" % len(data)
    desc = "%s 확인 기준 국내에서 판매 중인 헬로키티·산리오 신상 %d종을 카테고리별로 모았습니다. 상품마다 가격·판매처·재고 확인 링크가 있는 상세 페이지로 연결됩니다." % (ref.replace("-", "."), len(data))
    body = header("../", active="items",
                  body_attrs=' data-kitty-page data-page="items-index"') + f"""<main>
  <nav class="crumb" aria-label="현재 위치"><a href="../index.html">홈</a> › <span>상품 전체</span></nav>
  <article>
    <p class="kicker">전체 상품 · {ref.replace("-", ".")} 확인</p>
    <h1>헬로키티·산리오 신상 전체 {len(data)}종</h1>
    <p class="lead">국내에서 실제 판매 중인 상품을 카테고리별로 모았습니다. 상품 이름을 누르면 가격·판매처·재고 확인 방법이 있는 상세 페이지로 이동합니다.</p>
    <p class="meta">{ref.replace("-", ".")} 확인 기준 · 오늘의키티 편집부 · 가격·재고는 판매처 공지가 우선</p>
    <div class="static-cat">{''.join(groups)}</div>
    <div class="note-box" style="margin-top:24px">가격·재고·행사 기간은 {ref.replace("-", ".")} 확인 값이며 판매처 사정에 따라 달라질 수 있습니다. <a href="../calendar.html" style="color:var(--rose);font-weight:700">신상 캘린더</a>에서 날짜별로도 볼 수 있습니다.</div>
  </article>
</main>
""" + footer("../") + TRACK_JS + "\n</body>\n</html>\n"
    return head(title, desc, BASE + "items/index.html", "", ld, "../") + body


def catalog_html(data, cats, ref):
    groups = []
    for cat in cats:
        rows = [it for it in data if (it.get("category") or "") == cat]
        if not rows:
            continue
        lis = "".join(
            '<li><a href="./items/%s.html">%s</a><span class="pr">%s</span><span class="st">%s</span></li>'
            % (esc(it["id"]), esc(it["title"]), esc(it.get("price") or "가격 확인"), esc(it.get("store") or ""))
            for it in rows)
        groups.append("<h3>%s · %d종</h3><ul>%s</ul>" % (esc(cat), len(rows), lis))
    return (
        CAT_START + "\n<noscript>\n"
        '<section class="static-cat" aria-label="전체 상품 목록 (스크립트 없이 보기)">\n'
        "<h2>전체 상품 목록 — %s 확인 기준 %d종</h2>\n"
        '<p class="cat-lead">자바스크립트 없이 보는 목록입니다. 상품 이름을 누르면 가격·판매처·재고 확인 방법이 있는 '
        "상세 페이지로 이동합니다. 본문의 카드·캘린더는 스크립트를 켜면 그대로 보입니다.</p>\n"
        "%s\n</section>\n</noscript>\n" % (ref.replace("-", "."), len(data), "\n".join(groups))
        + CAT_END
    )


def main():
    check_only = "--check" in sys.argv
    data_obj = json.loads(DATA.read_text(encoding="utf-8"))
    ref = data_obj["updated"]
    data = data_obj["items"]
    cats = data_obj.get("categories") or []
    # data.json에 없는 카테고리도 빠뜨리지 않는다
    for it in data:
        c = it.get("category") or "기타"
        if c not in cats:
            cats.append(c)
    by_cat = {}
    for it in data:
        by_cat.setdefault(it.get("category") or "", []).append(it)

    bad = [it["id"] for it in data if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", it["id"])]
    if bad:
        sys.exit("URL로 쓸 수 없는 id: %s" % ", ".join(bad))

    pages = {it["id"]: render_item(it, ref, by_cat) for it in data}
    idx_page = render_index(data, cats, ref)
    cat = catalog_html(data, cats, ref)

    html = INDEX.read_text(encoding="utf-8")
    anchor = '<section class="grid" id="grid" aria-live="polite"></section>'
    if anchor not in html:
        sys.exit("index.html 에서 상품 그리드 앵커를 찾지 못했습니다")
    if CAT_START in html:
        s = html.index(CAT_START)
        e = html.index(CAT_END) + len(CAT_END)
        new_html = html[:s] + cat + html[e:]
    else:
        new_html = html.replace(anchor, anchor + "\n\n  " + cat, 1)

    css_block = CSS_START + CSS + CSS_END
    if CSS_START in new_html:
        s = new_html.index(CSS_START)
        e = new_html.index(CSS_END) + len(CSS_END)
        new_html = new_html[:s] + css_block + new_html[e:]
    else:
        new_html = new_html.replace("</style>", "  " + css_block + "\n</style>", 1)

    print("상품 페이지 %d개 · 목록 1개 · 메인 noscript 목록 %d종" % (len(pages), len(data)))
    if check_only:
        stale = []
        for k, v in pages.items():
            f = ITEMS_DIR / (k + ".html")
            if not f.exists() or f.read_text(encoding="utf-8") != v:
                stale.append(k)
        ok = not stale and new_html == html and (ITEMS_DIR / "index.html").exists() \
            and (ITEMS_DIR / "index.html").read_text(encoding="utf-8") == idx_page
        print("최신" if ok else "차이 있음: %s" % (", ".join(stale[:10]) or "index/목록"))
        return 0 if ok else 1

    ITEMS_DIR.mkdir(exist_ok=True)
    # data.json에서 빠진 상품의 생성 페이지는 지운다(직접 만든 파일은 건드리지 않는다).
    for f in ITEMS_DIR.glob("*.html"):
        if f.name == "index.html" or f.stem in pages:
            continue
        if "generated by tools/build_items.py" in f.read_text(encoding="utf-8", errors="ignore"):
            f.unlink()
    for k, v in pages.items():
        (ITEMS_DIR / (k + ".html")).write_text(v, encoding="utf-8")
    (ITEMS_DIR / "index.html").write_text(idx_page, encoding="utf-8")
    INDEX.write_text(new_html, encoding="utf-8")
    print("items/*.html · items/index.html · index.html noscript 목록 갱신 완료")
    return 0


if __name__ == "__main__":
    sys.exit(main())
