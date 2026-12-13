#!/usr/bin/env python3
"""오늘의키티 공통 상단 헤더(로고 + 상단 탭 + 큐레이션 CTA).

메인 index.html 의 헤더를 기준으로 모든 페이지가 같은 탭 구성을 쓰도록
헤더 마크업과 CSS 를 한 곳에서 만든다. 생성 스크립트는 header_html() 을,
정적 페이지 일괄 반영은 tools/apply_site_nav.py 를 쓴다.

    from site_nav import header_html, NAV_CSS, style_block
    header_html("../", active="daiso")   # items/, guides/ 같은 하위 폴더
    header_html("./")                    # 루트 페이지
    style_block()                        # </head> 앞에 넣을 <style> 블록
"""
from urllib.parse import quote

INSTAGRAM = "https://www.instagram.com/todaykitty.kr/"
CONTACT_MAIL = "todaykitty.kr@gmail.com"
CONTACT_SUBJECT = "[오늘의키티] 광고·제휴 문의"
CONTACT_HREF = "mailto:%s?subject=%s" % (CONTACT_MAIL, quote(CONTACT_SUBJECT))

# 헤더 탭 정의 — (키, 전체 라벨, 모바일 라벨, 경로, 클래스)
# 경로는 prefix 뒤에 붙는 값. prefix 는 "index.html" 앞까지의 상대 경로.
TABS = [
    ("grid", "신상 목록", "상품", "index.html#grid", ""),
    ("calendar", "신상 캘린더", "캘린더", "index.html#calendar", ""),
    ("stores", "판매처", "판매처", "index.html#stores", "hide-sm"),
    ("daiso", "다이소 품번", "다이소", "daiso.html", ""),
    ("archive", "키티소식", "소식", "archive.html", ""),
]

NAV_CSS = """/* site-nav:START — tools/site_nav.py 생성 · 전 페이지 공통 상단 헤더 (직접 수정 금지) */
header.site{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.94);
  -webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid #EFEFF2}
header.site .bar{max-width:1220px;margin:0 auto;padding:13px 24px;display:flex;align-items:center;
  gap:22px;height:auto;flex-wrap:nowrap}
header.site .logo{display:flex;align-items:center;gap:9px;flex:none}
header.site .logo .lg{height:30px;width:auto;display:block;flex:none}
header.site nav.top{margin-left:auto;display:flex;align-items:center;gap:20px;flex-wrap:wrap;
  font-size:inherit;color:inherit;font-weight:400}
header.site nav.top .lbl-sm{display:none}
header.site nav.top a{font-size:13.5px;color:#6C6A77;padding:6px 0;border-bottom:2px solid transparent;
  font-weight:400;line-height:1.55;letter-spacing:-.005em;border-radius:0;background:none;
  transition:color .15s,border-color .15s}
header.site nav.top a:hover{color:#16151A}
header.site nav.top a.active{color:#16151A;font-weight:700;border-color:#E6004C}
header.site nav.top a.ask{color:#E6004C;font-weight:700;border-bottom-color:#FFD3E1}
header.site nav.top a.ask:hover{border-bottom-color:#E6004C;color:#E6004C}
header.site .nav-cur{flex:none;display:inline-flex;align-items:center;padding:7px 14px;border-radius:999px;
  font-size:12.5px;font-weight:800;letter-spacing:-.03em;color:#FFFFFF;white-space:nowrap;
  background:#E6004C;border:1px solid #E6004C;box-shadow:0 2px 8px rgba(230,0,76,.22);
  transition:border-color .15s,background .15s,transform .15s,box-shadow .15s}
header.site .nav-cur:hover{border-color:#C90043;background:#C90043;color:#fff;transform:translateY(-1px);
  box-shadow:0 3px 10px rgba(201,0,67,.26)}
header.site .nav-cur.active,header.site .nav-cur[aria-current="page"]{background:#C90043;border-color:#C90043;
  box-shadow:0 0 0 2px #FFD3E1,0 2px 8px rgba(230,0,76,.22)}
header.site .nav-cur:focus-visible{outline:2px solid #E6004C;outline-offset:2px}
@media(max-width:640px){
  header.site .bar{height:52px;padding:0 15px;gap:10px;flex-wrap:nowrap}
  header.site .logo{gap:7px}
  header.site .logo .lg{height:26px}
  header.site nav.top{gap:9px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;
    -ms-overflow-style:none;min-width:0;padding:6px 0}
  header.site nav.top::-webkit-scrollbar{display:none}
  header.site nav.top a{font-size:11.5px;padding:4px 0;white-space:nowrap;flex:none;letter-spacing:-.03em}
  header.site .nav-cur{padding:6px 10px;font-size:11px;letter-spacing:-.03em}
  header.site nav.top .lbl-full{display:none}
  header.site nav.top .lbl-sm{display:inline}
  header.site nav.top a.hide-sm{display:none}
}
/* site-nav:END */"""

# 아카이브는 분류 레일(.rail)이 헤더 바로 아래에 붙어야 해서 실제 헤더 높이를 --hh 로 넘긴다.
# CSS 로는 헤더 높이가 폰트·줄바꿈에 따라 달라져 고정할 수 없다.
HH_SCRIPT = """<!-- site-nav:hh — 상단 헤더 실제 높이를 --hh 로 넘겨 아카이브 레일이 겹치지 않게 한다 -->
<script>
/* 상단 헤더 실제 높이를 --hh 로 넘겨 분류 레일(.rail)이 헤더 바로 아래에 붙게 한다. */
(function () {
  var h = document.querySelector('header.site');
  if (!h) { return; }
  function set() { document.documentElement.style.setProperty('--hh', h.offsetHeight + 'px'); }
  set();
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(set); }
  addEventListener('resize', set);
  addEventListener('orientationchange', set);
})();
</script>
"""

START = "<!-- site-nav:START (tools/site_nav.py 생성 · 직접 수정하지 말 것) -->"
END = "<!-- site-nav:END -->"


def style_block():
    """</head> 앞(페이지 <style> 바로 뒤)에 넣는 공통 헤더 CSS. 마커로 감싸 다시 돌려도 중복되지 않는다."""
    return ('%s\n<style id="site-nav-css">\n%s\n</style>\n%s' % (START, NAV_CSS, END))


def header_html(prefix, active=None, curation=False, insta_id=None, contact_modal=False):
    """공통 헤더 마크업.

    prefix: "index.html" 이 있는 곳까지의 상대 경로 ("" 또는 "./" 또는 "../")
    active: 활성 탭 키 — grid / calendar / stores / daiso / archive
    curation: 큐레이션 CTA 를 현재 페이지로 표시 (가이드 10편)
    insta_id: 인스타 링크에 붙일 id (메인은 "navInsta" 로 config 값을 반영)
    contact_modal: 메인의 문의 모달 버튼(id="btnContactTop")으로 만들지 여부
            False 면 서브페이지용 mailto 링크
    """
    if prefix and not prefix.endswith("/"):
        prefix += "/"
    if not prefix:
        prefix = "./"  # 루트 페이지도 ./ 로 통일해 생성 스크립트와 결과가 같게 한다
    lines = [
        '<header class="site">',
        '  <div class="bar">',
        '    <a class="logo" href="%sindex.html" aria-label="오늘의키티 홈">'
        '<img class="lg" src="%sassets/logo/todaykitty-logo-horizontal.png" alt="오늘의키티" '
        'width="121" height="30" decoding="async"></a>' % (prefix, prefix),
        '    <nav class="top" aria-label="주요 메뉴">',
    ]
    for key, full, short, path, extra in TABS:
        cls = (' class="active" aria-current="page"' if key == active
               else (' class="%s"' % extra if extra else ""))
        if key == active and extra:
            cls = ' class="%s active" aria-current="page"' % extra
        if extra and key in ("stores",):  # 좁은 화면에서 숨기는 탭은 라벨 하나로 둔다
            lines.append('      <a href="%s%s"%s>%s</a>' % (prefix, path, cls, full))
            continue
        lines.append(
            '      <a href="%s%s"%s><span class="lbl-full">%s</span>'
            '<span class="lbl-sm">%s</span></a>' % (prefix, path, cls, full, short))
    insta_cls = ' class="hide-sm"'
    insta_attr = ' id="%s"' % insta_id if insta_id else ""
    lines.append(
        '      <a href="%s"%s%s target="_blank" rel="noopener">'
        '<span class="lbl-full">인스타그램</span><span class="lbl-sm">인스타</span></a>'
        % (INSTAGRAM, insta_cls, insta_attr))
    if contact_modal:
        lines.append(
            '      <a href="#" class="ask" id="btnContactTop">'
            '<span class="lbl-full">광고·제휴 문의</span><span class="lbl-sm">문의</span></a>')
    else:
        lines.append(
            '      <a href="%s" class="ask"><span class="lbl-full">광고·제휴 문의</span>'
            '<span class="lbl-sm">문의</span></a>' % CONTACT_HREF)
    lines.append('    </nav>')
    cur_cls = ' class="nav-cur active"' if curation else ' class="nav-cur"'
    cur_aria = ' aria-current="page"' if curation else ''
    lines.append(
        '    <a%s href="%sindex.html#guide"%s aria-label="큐레이션 가이드 10편으로 이동">큐레이션</a>'
        % (cur_cls, prefix, cur_aria))
    lines.append('  </div>')
    lines.append('</header>')
    return "\n".join(lines) + "\n"
