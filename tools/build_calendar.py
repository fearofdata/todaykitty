#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""신상 캘린더 전용 페이지(calendar.html)를 만든다.

- 날짜가 있는 일정(dday 가 upcoming·ongoing·until 인 항목)만 모은다.
  상시 판매(always)는 달력에서 빼고 전체 상품 목록으로 넘긴다.
- 페이지는 data.json 을 먼저 fetch 해서 그린다. fetch 가 막히는 환경(file://, 오프라인)을 위해
  같은 값의 스냅숏을 인라인으로 넣어 둔다 — 상품·일정이 늘면 이 스크립트를 다시 돌린다.
- 헤더는 tools/site_nav.py 공통 헤더(활성 탭: 신상 캘린더)를 그대로 쓴다.

    python3 tools/build_calendar.py            # calendar.html 생성
    python3 tools/build_calendar.py --check     # 생성 결과와 현재 파일 비교만
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tools"))
from site_nav import header_html, style_block  # noqa: E402

DATA = HERE / "data.json"
OUT = HERE / "calendar.html"
BASE = "https://todaykitty.kr/"
CONTACT_MAIL = "todaykitty.kr@gmail.com"
ICS = BASE + "kitty-releases.ics"

# 스냅숏에 남길 필드 (페이지가 실제로 그리는 값만)
SNAP_FIELDS = ("id", "title", "date", "date_label", "image", "imageCredit", "store",
               "price", "category", "content_type", "sale_method", "sale_note", "badge", "dday")


def scheduled(items):
    out = []
    for it in items:
        d = it.get("dday") or {}
        t = d.get("type")
        if not t or t == "always":
            continue
        if not d.get("from") and not d.get("to"):
            continue
        out.append({k: it[k] for k in SNAP_FIELDS if k in it})
    return out


def events(snap):
    """(날짜, 종류, 항목) 목록 — 화면 JS 와 같은 규칙. noscript·JSON-LD 도 이 값을 쓴다."""
    out = []
    for it in snap:
        d = it.get("dday") or {}
        frm, to = d.get("from"), d.get("to")
        if frm:
            out.append((frm, "open" if d.get("type") == "upcoming" else "start", it))
        if to:
            out.append((to, "end", it))
        if not frm and not to and it.get("date"):
            out.append((it["date"], "start", it))
    # 팬덤 '화제' 글이 같은 날 같은 상품 일정과 겹치면 상품 쪽만 남긴다(화면과 같은 규칙)
    seen = {(d, k) for d, k, it in out if it.get("content_type") != "fandom"}
    out = [e for e in out if e[2].get("content_type") != "fandom" or (e[0], e[1]) not in seen]
    out.sort(key=lambda e: (e[0], 0 if e[1] != "end" else 1, e[2].get("title", "")))
    return out


def item_url(it):
    return BASE + "items/" + it["id"] + ".html"


def noscript_html(snap, ref):
    rows = events(snap)
    by_month: dict[str, list] = {}
    for date, kind, it in rows:
        by_month.setdefault(date[:7], []).append((date, kind, it))
    parts = ['<noscript>',
             '<section class="nojs" aria-label="일정 목록 (스크립트 없이 보기)">',
             '<h2>일정 목록 — %s 확인 기준 %d건</h2>' % (ref.replace("-", "."), len(snap)),
             '<p class="nojs-lead">스크립트 없이 보는 일정 목록입니다.</p>']
    for m in sorted(by_month):
        y, mm = m.split("-")
        parts.append("<h3>%s년 %s월</h3><ul>" % (y, mm))
        for date, kind, it in by_month[m]:
            label = {"open": "발매·재입고", "start": "시작·출시", "end": "마감"}[kind]
            parts.append('<li><a href="items/%s.html">%s</a><span class="nojs-d">%s</span>'
                         '<span class="nojs-k">%s</span><span class="nojs-s">%s</span></li>'
                         % (it["id"], it["title"].replace("&", "&amp;").replace("<", "&lt;"),
                            date[5:].replace("-", "."), label,
                            (it.get("store") or "").replace("&", "&amp;")))
        parts.append("</ul>")
    parts.append("</section></noscript>")
    return "\n".join(parts)


def ld_json(snap, ref):
    rows = [(d, k, it) for d, k, it in events(snap) if d >= ref][:12]
    items = []
    for i, (date, kind, it) in enumerate(rows, 1):
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": it["title"] + (" 마감" if kind == "end" else ""),
            "url": item_url(it),
            "description": "%s %s · %s" % (date.replace("-", "."),
                                           {"open": "발매·재입고", "start": "시작·출시", "end": "마감"}[kind],
                                           it.get("store") or ""),
        })
    graph = [
        {"@context": "https://schema.org", "@type": "ItemList",
         "name": "오늘의키티 신상 캘린더 — 다가오는 발매·재입고·마감 일정",
         "itemListElement": items},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "오늘의키티", "item": BASE},
             {"@type": "ListItem", "position": 2, "name": "신상 캘린더", "item": BASE + "calendar.html"},
         ]},
    ]
    return "\n".join('<script type="application/ld+json">\n%s\n</script>'
                     % json.dumps(b, ensure_ascii=False, indent=1) for b in graph)


CSS = r"""
:root{--bg:#FFFFFF;--cream:#FFF7FA;--soft:#FAFAFB;--line:#EFEFF2;--line-2:#E3E3E9;
  --ink:#16151A;--ink-2:#33323B;--sub:#6C6A77;--muted:#9B99A5;
  --rose:#E6004C;--rose-soft:#FFF2F6;--rose-line:#FFD3E1;--max:1220px;--radius:14px}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);line-height:1.55;letter-spacing:-.005em;
  font-family:"Pretendard","Pretendard Variable",-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
  -webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
::selection{background:#FFE2EC;color:#A8003A}
h1,h2,h3{letter-spacing:-.03em}
.wrap{max-width:var(--max);margin:0 auto;padding:0 24px}

/* 상단 요약 */
.chead{padding:30px 0 0}
.chead .kick{display:inline-flex;align-items:center;gap:7px;margin:0 0 10px;font-size:10.5px;
  font-weight:800;letter-spacing:.13em;color:var(--muted)}
.chead .kick::before{content:"";width:5px;height:5px;background:var(--rose);border-radius:50%}
.chead h1{margin:0;font-size:27px;line-height:1.3;font-weight:900;letter-spacing:-.035em}
.chead .cnt{margin:10px 0 0;font-size:13.5px;color:var(--ink-2);font-weight:700;font-variant-numeric:tabular-nums}

/* 월 이동·보기 전환·구독 */
.calbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:18px 0 16px;
  border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0}
.mnav{display:flex;align-items:center;gap:4px}
.mnav button{width:30px;height:30px;border-radius:8px;border:1px solid var(--line-2);background:#fff;
  color:var(--sub);font-size:15px;line-height:1;display:grid;place-items:center;transition:.14s}
.mnav button:hover{color:var(--ink);border-color:#D3D2D9}
.mnav button:focus-visible{outline:2px solid var(--rose-line);outline-offset:1px}
.mnav .lbl{font-size:15px;font-weight:900;letter-spacing:-.02em;min-width:96px;text-align:center;
  font-variant-numeric:tabular-nums}
.mnav .today{width:auto;padding:0 10px;font-size:12px;font-weight:800;color:var(--sub)}
.tools{margin-left:auto;display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:5px;padding:7px 12px;border-radius:8px;border:1px solid var(--line-2);
  background:#fff;color:var(--ink-2);font-size:12px;font-weight:800;letter-spacing:-.02em;transition:.14s;white-space:nowrap}
.btn:hover{border-color:#D3D2D9;color:var(--ink)}
.btn[aria-pressed="true"]{background:var(--rose-soft);border-color:var(--rose-line);color:var(--rose)}
.btn.solid{background:var(--rose);border-color:var(--rose);color:#fff}
.btn.solid:hover{background:#C90043;border-color:#C90043;color:#fff}
.ghelp{position:relative}
.ghelp summary{list-style:none;cursor:pointer}
.ghelp summary::-webkit-details-marker{display:none}
.ghelp .panel{position:absolute;right:0;top:calc(100% + 8px);z-index:30;width:290px;padding:14px 15px;
  border:1px solid var(--line);border-radius:12px;background:#fff;box-shadow:0 18px 40px rgba(22,21,26,.12);
  font-size:12px;color:var(--sub);line-height:1.7}
.ghelp .panel b{color:var(--ink)}
.ghelp .panel ol{margin:8px 0 10px;padding-left:18px}
.ghelp .panel li{margin:0 0 3px}
.ghelp .panel code{font-size:11px;background:var(--soft);border:1px solid var(--line);border-radius:5px;padding:1px 4px}

/* 본문: 달력 + 선택일 상세 */
.calwrap{display:grid;grid-template-columns:minmax(0,1fr) 344px;gap:22px;align-items:start;padding-bottom:8px}
.board{border:1px solid var(--line);border-radius:var(--radius);background:#fff;padding:14px 14px 16px}
.dow{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;margin:0 0 6px}
.dow span{text-align:center;font-size:10.5px;font-weight:800;letter-spacing:.04em;color:var(--muted);padding:3px 0}
.dow span:first-child{color:#C24B6E}
.dow span:last-child{color:#3C77A8}
.grid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.cell{position:relative;display:flex;flex-direction:column;gap:4px;min-height:124px;padding:6px 7px 7px;
  border:1px solid var(--line);border-radius:10px;background:#fff;text-align:left;transition:border-color .14s,background .14s}
.cell.out{background:#FCFCFD;border-color:#F4F4F6}
.cell.out .dn,.cell.out .chips{opacity:.42}
.cell.has{cursor:pointer}
.cell.has:hover{border-color:#E7DCE1;background:#FFFCFD}
.cell.today{border-color:var(--rose-line);background:var(--rose-soft)}
.cell.sel{border-color:var(--rose);box-shadow:inset 0 0 0 1px var(--rose)}
.cell .dn{display:flex;align-items:center;gap:5px;font-size:12px;font-weight:800;color:var(--ink-2);
  font-variant-numeric:tabular-nums;line-height:1.2}
.cell.today .dn{color:var(--rose)}
.cell .dn .now{margin-left:auto;font-size:9px;font-weight:800;letter-spacing:.02em;color:var(--rose);
  background:#fff;border:1px solid var(--rose-line);border-radius:5px;padding:0 4px}
.cell .chips{display:flex;flex-direction:column;gap:3px;min-width:0}
.chip{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;max-width:100%;padding:2px 5px;
  border-radius:5px;font-size:10.5px;font-weight:600;line-height:1.45;overflow:hidden;
  color:var(--ink-2);background:var(--soft);border:1px solid transparent;transition:.12s}
.chip:hover{border-color:var(--rose-line);color:var(--ink)}
.chip .dd{font-weight:900;color:var(--rose);margin-right:4px;font-variant-numeric:tabular-nums}
.chip.open{background:var(--rose-soft)}
.chip.end{background:#F6F6F8;color:var(--sub)}
.chip.end .dd{color:#7B7887}
.chip.more{background:none;border:0;color:var(--muted);font-size:10px;font-weight:700;padding:0 5px}
.cell .mchips{display:none}

/* 선택일 상세(PC) */
.side{position:sticky;top:82px;border:1px solid var(--line);border-radius:var(--radius);background:#fff;padding:16px 16px 18px}
.side .sh{display:flex;align-items:baseline;gap:8px;margin:0 0 12px}
.side .sh h2{margin:0;font-size:15px;font-weight:900;letter-spacing:-.03em}
.side .sh .n{font-size:11.5px;color:var(--muted);font-weight:700}
.side .sh .ar{margin-left:auto;font-size:11px;color:var(--muted)}
.side .sitem{padding:12px 0;border-top:1px solid var(--line)}
.side .sitem:first-of-type{border-top:0;padding-top:0}
.sitem .top{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:0 0 7px}
.sitem .tag{font-size:10px;font-weight:900;letter-spacing:-.01em;border-radius:5px;padding:2px 6px;
  background:var(--rose-soft);color:var(--rose);border:1px solid var(--rose-line);font-variant-numeric:tabular-nums}
.sitem .tag.end{background:#F6F6F8;color:var(--sub);border-color:var(--line-2)}
.sitem .tag.start{background:#F4F8FC;color:#3C77A8;border-color:#DCE9F4}
.sitem .cat{font-size:10.5px;color:var(--muted);font-weight:700}
.sitem .body{display:flex;gap:11px;align-items:flex-start}
.sitem .body > div{flex:1 1 auto;min-width:0}
.sitem .th{width:58px;height:58px;border-radius:9px;flex:none;overflow:hidden;border:1px solid var(--line);background:var(--soft)}
.sitem .th img{width:100%;height:100%;object-fit:cover;display:block}
.sitem h3{margin:0 0 3px;font-size:13px;line-height:1.45;letter-spacing:-.02em;font-weight:800;word-break:keep-all}
.sitem h3 a:hover{color:var(--rose)}
.sitem .meta{margin:0;font-size:11.5px;color:var(--sub);line-height:1.6}
.sitem .meta b{color:var(--ink-2);font-weight:800}
.sitem .acts{display:flex;gap:6px;flex-wrap:wrap;margin:9px 0 0}
.sitem .ab{font-size:11px;font-weight:700;color:var(--sub);border:1px solid var(--line-2);border-radius:6px;
  padding:4px 8px;transition:bordercolor .14s,color .14s}
.sitem .ab:hover{color:var(--ink);border-color:#D3D2D9}
.sitem .ab.rose{color:var(--rose);border-color:var(--rose-line);background:var(--rose-soft)}
.side .none{margin:0;font-size:12px;color:var(--muted);line-height:1.7}
.side .nextline{margin:12px 0 0;font-size:11.5px;color:var(--sub);line-height:1.65;
  border-top:1px solid var(--line);padding-top:11px}
.side .nextline a{color:var(--rose);font-weight:800}

/* 일자별 타임라인 */
.listsec{margin:30px 0 0}
.listsec .lhead{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:0 0 14px}
.listsec h2{margin:0;font-size:17px;font-weight:900;letter-spacing:-.03em}
.grp{margin:0 0 18px;scroll-margin-top:78px}
.grp .gh{display:flex;align-items:center;gap:8px;margin:0 0 8px}
.grp .gd{font-size:13px;font-weight:900;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.grp .gd b{font-weight:800;color:var(--muted);font-size:11.5px;margin-left:3px}
.grp .gn{font-size:10.5px;font-weight:800;color:var(--muted)}
.grp.today .gd{color:var(--rose)}
.grp .gb{height:1px;flex:1;background:var(--line)}
.row{display:flex;gap:12px;align-items:flex-start;padding:11px 12px;border:1px solid var(--line);
  border-radius:11px;background:#fff;margin:0 0 7px}
.row:hover{border-color:#E7DCE1}
.row .th{width:62px;height:62px;border-radius:9px;flex:none;overflow:hidden;border:1px solid var(--line);background:var(--soft)}
.row .th img{width:100%;height:100%;object-fit:cover;display:block}
.row .info{flex:1 1 auto;min-width:0}
.row .top{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:0 0 3px}
.row .tag{font-size:10px;font-weight:900;border-radius:5px;padding:2px 6px;font-variant-numeric:tabular-nums;
  background:var(--rose-soft);color:var(--rose);border:1px solid var(--rose-line)}
.row .tag.end{background:#F6F6F8;color:var(--sub);border-color:var(--line-2)}
.row .tag.start{background:#F4F8FC;color:#3C77A8;border-color:#DCE9F4}
.row .cat{font-size:10.5px;color:var(--muted);font-weight:700}
.row h3{margin:0;font-size:13.5px;line-height:1.45;font-weight:800;letter-spacing:-.02em;word-break:keep-all}
.row h3 a:hover{color:var(--rose)}
.row .sub{margin:3px 0 0;font-size:11.5px;color:var(--sub);line-height:1.6}
.row .acts{display:flex;gap:5px;flex:none;align-self:center}
.row .ab{font-size:11px;font-weight:700;color:var(--sub);border:1px solid var(--line-2);border-radius:6px;
  padding:4px 8px;white-space:nowrap;transition:.14s}
.row .ab:hover{color:var(--ink);border-color:#D3D2D9}
.row .ab.rose{color:var(--rose);border-color:var(--rose-line);background:var(--rose-soft)}
.listsec .none{margin:0;padding:24px;text-align:center;border:1px dashed var(--line-2);border-radius:12px;
  font-size:12.5px;color:var(--muted)}

/* 스크립트 없이 보는 목록 */
.nojs{max-width:var(--max);margin:26px auto 0;padding:20px 22px;border:1px solid var(--line);border-radius:var(--radius)}
.nojs h2{margin:0 0 6px;font-size:15px}
.nojs-lead{margin:0 0 12px;font-size:12px;color:var(--sub);line-height:1.7}
.nojs h3{margin:16px 0 6px;font-size:11.5px;font-weight:800;color:var(--rose);letter-spacing:.04em}
.nojs ul{list-style:none;margin:0;padding:0}
.nojs li{display:flex;gap:8px;flex-wrap:wrap;align-items:baseline;padding:6px 0;border-bottom:1px solid var(--line);font-size:12.5px}
.nojs li a{font-weight:700}
.nojs-d{font-variant-numeric:tabular-nums;color:var(--ink-2);font-weight:800}
.nojs-k{font-size:11px;color:var(--rose)}
.nojs-s{font-size:11px;color:var(--muted)}

/* 푸터 */
footer.site{border-top:1px solid var(--line);background:var(--cream);margin-top:34px}
.foot{max-width:var(--max);margin:0 auto;padding:30px 24px 40px;font-size:12px;color:var(--sub);line-height:1.75}
.foot .t{margin:0 0 6px;color:var(--ink);font-weight:800;letter-spacing:-.01em}
.foot p{margin:0 0 7px}
.foot .disc{margin-top:12px;font-size:10.5px;color:#8C8A96}
.foot a{color:var(--sub);border-bottom:1px solid var(--line-2)}
.foot a:hover{color:var(--rose);border-color:var(--rose-line)}

@media(max-width:900px){
  .calwrap{grid-template-columns:1fr;gap:0}
  .side{display:block;position:static;margin:10px 0 0;padding:14px 14px 16px}
  .side .sh{margin:0 0 10px}
  .board{padding:10px 9px 12px}
  .dow{gap:3px}
  .grid{gap:4px}
  .cell{min-height:46px;padding:4px 2px 5px;border-radius:7px;align-items:center;justify-content:flex-start;gap:3px}
  .cell .dn{font-size:11.5px}
  .cell .dn .now{display:none}
  .cell .chips{display:none}
  /* 점 대신 짧은 키워드 미니 칩 — 한 줄에 하나씩, 넘치면 …로 잘린다 */
  .cell .mchips{display:flex;flex-direction:column;align-items:center;gap:2px;width:100%;min-width:0}
  .mchip{display:block;max-width:100%;padding:0 2px;border-radius:3px;font-size:9px;line-height:1.35;
    font-weight:800;letter-spacing:-.03em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
    color:var(--rose);background:var(--rose-soft)}
  .mchip.end{color:#7B7887;background:#F2F2F5}
  .mchip.more{color:var(--muted);background:none;font-weight:800}
  .cell.sel .mchips,.cell.today .mchips{opacity:1}
  .cell.has{cursor:pointer}
  .chead h1{font-size:22px}
  .chead p.cnt{font-size:12.5px}
  .tools{width:100%;margin-left:0}
  .row{align-items:flex-start;padding:10px;flex-wrap:wrap}
  .row .th{width:56px;height:56px}
  .row .info{flex:1 1 150px}
  .row .acts{width:100%;margin-top:8px}
  .row .ab{flex:1;text-align:center}
  .row .tag{white-space:nowrap}
  .ghelp .panel{right:auto;left:0;width:min(290px,calc(100vw - 40px))}
}
@media(max-width:420px){
  .wrap{padding:0 15px}
  .cell{min-height:44px;padding:3px 2px}
  .mnav .lbl{min-width:82px;font-size:14px}
}
@media(max-width:360px){
  .mchip{font-size:8.5px;letter-spacing:-.04em;padding:0 1px}
}
"""


def build():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    ref = data.get("updated") or dt.date.today().isoformat()
    snap = scheduled(data["items"])
    # 히어로 한 줄 요약은 그 달 달력·타임라인에 오르는 일정 수와 같은 값으로 적는다(예: 2026.12 · 20건)
    ref_month = ref[:7]
    month_rows = sum(1 for date, _, _ in events(snap) if date[:7] == ref_month)
    nav = header_html("", active="calendar")
    css = CSS
    ns = noscript_html(snap, ref)
    ld = ld_json(snap, ref)
    snap_js = json.dumps({"updated": ref, "items": snap}, ensure_ascii=False, separators=(",", ":"))

    html = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="./favicon.ico">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Q8MB34WJS9"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-Q8MB34WJS9');
</script>
<title>신상 캘린더 · 헬로키티 발매·재입고·팝업 일정 (2026년 12월)</title>
<meta name="description" content="헬로키티·산리오 신상 발매, 세븐일레븐 재입고, 팝업 마감을 월간 달력과 일자별 일정으로 한 화면에서 봅니다. 구글 캘린더·캘린더 구독(.ics)으로 알림도 받습니다.">
<link rel="canonical" href="__BASE__calendar.html">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:title" content="신상 캘린더 · 헬로키티 발매·재입고·팝업 일정">
<meta property="og:description" content="발매·재입고·팝업 마감을 월간 달력과 일자별 일정으로. 오늘의키티 신상 캘린더.">
<meta property="og:type" content="website">
<meta property="og:url" content="__BASE__calendar.html">
<meta property="og:site_name" content="오늘의키티">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>
__CSS__
</style>
__NAVCSS__
__LD__
</head>
<body>

__NAV__

<main class="wrap">
  <section class="chead" aria-label="신상 캘린더 요약">
    <p class="kick">신상 캘린더</p>
    <h1>발매 · 재입고 · 마감</h1>
    <p class="cnt" id="calCount">__REFLINE__</p>
  </section>

  <div class="calbar">
    <div class="mnav" role="group" aria-label="월 이동">
      <button type="button" id="mPrev" aria-label="이전 달">‹</button>
      <span class="lbl" id="mLbl" aria-live="polite">—</span>
      <button type="button" id="mNext" aria-label="다음 달">›</button>
      <button type="button" class="today" id="mToday">오늘</button>
    </div>
    <div class="tools">
      <button type="button" class="btn" id="allBtn" aria-pressed="false">전체 예정 보기</button>
      <a class="btn solid" href="webcal://todaykitty.kr/kitty-releases.ics">캘린더 구독</a>
      <details class="ghelp">
        <summary class="btn">구글 캘린더</summary>
        <div class="panel">
          <b>구글 캘린더에 넣는 방법</b>
          <ol>
            <li>구글 캘린더 PC 화면에서 <b>다른 캘린더 +</b></li>
            <li><b>URL로 추가</b> 선택</li>
            <li><code>webcal://todaykitty.kr/kitty-releases.ics</code> 붙여넣기</li>
          </ol>
          안 되면 <a href="kitty-releases.ics" style="color:#E6004C;font-weight:700">kitty-releases.ics</a> 파일을
          내려받아 가져오기 하세요. 일정 칸의 <b>마감·발매</b> 버튼으로 한 건씩 추가할 수도 있습니다.
        </div>
      </details>
    </div>
  </div>

  <div class="calwrap">
    <section class="board" aria-label="월간 달력">
      <div class="dow" aria-hidden="true"><span>일</span><span>월</span><span>화</span><span>수</span><span>목</span><span>금</span><span>토</span></div>
      <div class="grid" id="calGrid"></div>
    </section>

    <aside class="side" id="calSide" aria-live="polite">
      <div class="sh"><h2 id="sideTitle">오늘 일정</h2><span class="n" id="sideCount"></span></div>
      <div id="sideBody"><p class="none">불러오는 중…</p></div>
    </aside>
  </div>

  <section class="listsec" aria-label="일자별 일정">
    <div class="lhead">
      <h2 id="listTitle">일자별 일정</h2>
      <span class="gn" id="listCount" style="font-size:11px;font-weight:800;color:var(--muted)"></span>
    </div>
    <div id="calList"></div>
  </section>

__NOSCRIPT__
</main>

<footer class="site">
  <div class="foot">
    <p class="t">오늘의키티 · 헬로키티 신상 매거진</p>
    <p>일정은 data.json 의 확인 날짜·공지 기준입니다. 바뀐 일정이나 틀린 날짜는 메일로 알려주시면 고치거나 내립니다.</p>
    <p>© 2026 오늘의키티 · 개인이 운영하는 정보 페이지입니다. 산리오·각 브랜드와 공식 제휴 관계가 아닙니다.</p>
    <p class="disc">이미지 출처 · 코리아세븐·산리오코리아·산리오 재팬·베리시·KREAM·무신사·올리브영·다이소몰·스타벅스 코리아·CASETiFY·네이버 크리에이터샵 등. 각 브랜드의 저작물이며 상품 소개 목적으로만 사용합니다.</p>
    <p>문의 <a href="mailto:__MAIL__">__MAIL__</a> ·
      <a href="https://www.instagram.com/todaykitty.kr/" target="_blank" rel="noopener">@todaykitty.kr</a> ·
      <a href="./privacy.html">개인정보처리방침</a> ·
      <a href="index.html">전체 상품</a> ·
      <a href="archive.html">키티소식</a></p>
  </div>
</footer>

<script id="cal-snap" type="application/json">__SNAP__</script>
<script>
(function () {
  "use strict";

  var SNAP = {};
  try { SNAP = JSON.parse(document.getElementById("cal-snap").textContent || "{}"); } catch (e) { SNAP = {}; }

  var state = { y: 0, m: 0, sel: "", all: false, items: [] };
  var DOW = "일월화수목금토";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function todayLocal() { var d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }
  function parseD(s) {
    var p = String(s || "").split("-").map(Number);
    if (p.length !== 3 || !p[0]) return null;
    return new Date(p[0], p[1] - 1, p[2]);
  }
  function diffDays(a, b) { return Math.round((a.getTime() - b.getTime()) / 86400000); }
  function ymd(d) { return d.getFullYear() + pad2(d.getMonth() + 1) + pad2(d.getDate()); }
  function isoOf(d) { return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate()); }

  /* ---------- 일정 만들기 ----------
     dday 가 upcoming → 발매·재입고 예정(open), ongoing·until → 시작(start)과 마감(end).
     상시 판매(always)는 날짜 일정이 아니므로 뺀다. */
  function buildEvents(items) {
    var out = [];
    items.forEach(function (it, ord) {
      var d = it.dday || {}, frm = d.from, to = d.to;
      if (!frm && !to) return;
      if (frm) out.push({ it: it, ord: ord, date: frm, kind: (d.type === "upcoming" ? "open" : "start"), lbl: d.label || "" });
      if (to) out.push({ it: it, ord: ord, date: to, kind: "end", lbl: "" });
    });
    /* 같은 날 같은 종류의 일정이 팬덤 '화제' 글과 상품에 겹치면 상품 쪽만 남긴다
       (예: 산리오캐릭터즈 헬로키티 다이어리 2차 재입고 = 세븐일레븐 키티 다이어리 재입고 소식) */
    var seen = {};
    out.forEach(function (e) { if (e.it.content_type !== "fandom") seen[e.date + "|" + e.kind] = 1; });
    out = out.filter(function (e) {
      return e.it.content_type !== "fandom" || !seen[e.date + "|" + e.kind];
    });
    out.sort(function (a, b) {
      if (a.date !== b.date) return a.date < b.date ? -1 : 1;
      var ka = a.kind === "end" ? 1 : 0, kb = b.kind === "end" ? 1 : 0;
      if (ka !== kb) return ka - kb;
      return a.ord - b.ord;
    });
    return out;
  }

  function byDate(evs) {
    var map = {};
    evs.forEach(function (e) { (map[e.date] = map[e.date] || []).push(e); });
    return map;
  }

  function tagFor(e) {
    var t = todayLocal(), left = diffDays(parseD(e.date), t);
    if (e.kind === "end") {
      if (left < 0) return { t: "종료", tone: "end" };
      if (left === 0) return { t: "오늘 마감", tone: "end" };
      return { t: "마감 D-" + left, tone: "end" };
    }
    if (left > 0) return { t: (e.lbl ? e.lbl + " " : "") + "D-" + left, tone: "open" };
    if (left === 0) return { t: (e.lbl ? e.lbl + " " : "") + "오늘", tone: "open" };
    return { t: (e.lbl ? e.lbl + " " : "") + "시작", tone: "start" };
  }

  /* 칸 앞에 붙는 짧은 D-day — 좁은 칸에서는 이름 자리를 지키려고 '2차' 같은 꼬리표를 뺀다
     (전체 표기는 오른쪽 상세·아래 일정에서 본다). 지난 시작 일정은 이름만 쓴다. */
  function chipTag(e) {
    var left = diffDays(parseD(e.date), todayLocal());
    if (e.kind === "end") {
      if (left < 0) return "종료";
      if (left === 0) return "오늘 마감";
      return "마감 D-" + left;
    }
    if (left < 0) return "";
    if (left === 0) return "오늘";
    return "D-" + left;
  }

  /* 칸 안에 들어갈 짧은 이름 — 콜라보 앞 브랜드는 한 토큰만 떼고 18자에서 자른다 */
  function shortName(it) {
    var t = String(it.title || "").replace(/\s*[X×]\s*/g, " ");
    var brand = /^(산리오캐릭터즈|산리오|스타벅스|세븐일레븐|베리시|CASETiFY|무신사|올리브영|다이소|유니클로|Urban|9090girl|파파존스)$/;
    var parts = t.split(/\s+/).filter(Boolean);
    if (parts.length > 1 && brand.test(parts[0])) parts = parts.slice(1);
    var s = parts.join(" ") || String(it.store || "신상");
    return s.length > 18 ? s.slice(0, 17).replace(/\s+$/, "") + "…" : s;
  }

  /* 모바일 칸에 넣는 3~4글자 키워드 — 상품마다 알아보는 말로 고정하고, 새 상품은 제목에서 뽑는다 */
  var MINI = {
    "global-9090girl-kitty-2nd": "9090", "seven-wreath-set": "리스", "seven-tree-cushion": "트리쿠션",
    "seven-keyring-set": "키링", "seven-diary": "다이어리", "seven-tiramisu": "티라미수",
    "sb-dante-tumbler": "텀블러", "oy-esnature-toner": "토너", "cu-star-jelly": "젤리",
    "oy-loreal-shampoo-hello-kitty": "샴푸", "oy-loreal-hairpack-hello-kitty": "헤어팩",
    "cm29-kentroyal-oral-care": "구강케어", "cm29-kentroyal-toothpaste": "치약",
    "gs25-tmoney-sanrio-card": "교통카드", "papajohns-hangyodon-set": "한교동",
    "popup-verish-hello-kitty": "팝업", "verish-hk-bralette": "브라렛", "verish-hk-pushup-bra": "푸시업",
    "verish-hk-charm-bralette-set": "참세트", "verish-hk-boyshort": "보이쇼츠", "verish-hk-brief": "브리프",
    "verish-hk-slip": "슬립", "verish-hk-loungewear-set": "라운지", "verish-hk-cardigan-set": "가디건",
    "verish-hk-pajama-set": "파자마", "verish-hk-bratop-set": "브라탑", "verish-hk-bratop": "브라탑",
    "verish-hk-shorts-set": "쇼츠", "verish-hk-towel-robe": "로브", "verish-hk-pouch": "파우치",
    "verish-hk-gift": "사은품", "popup-sanrio-question-shop": "물음표",
    "fandom-starbucks-openrun-guide": "오픈런", "fandom-seven-diary-restock": "다이어리",
    "global-mezzo-piano-sanrio": "미조피아", "global-ojaga-leather": "OJAGA",
    "global-avail-sanrio": "아베일", "casetify-hello-kitty-y2k": "Y2K",
    "urban-sophistication-hello-kitty": "어반", "uniqlo-ut-hello-kitty": "UT"
  };
  function miniName(it) {
    if (MINI[it.id]) return MINI[it.id];
    var parts = String(it.title || "").replace(/\s*[X×]\s*/g, " ").split(/\s+/).filter(Boolean);
    var stop = /^(헬로키티|산리오캐릭터즈|산리오|스타벅스|세븐일레븐|베리시|유니클로|다이소|올리브영|무신사|CASETiFY|파파존스|컬렉션|기획|세트|1차|2차|2종|신작|굿즈)$/;
    var cand = parts.filter(function (p) { return !stop.test(p); });
    var s = (cand.length ? cand[cand.length - 1] : String(it.store || "신상")).replace(/[(\[]/g, "").trim();
    return s.length > 4 ? s.slice(0, 4) : s;
  }

  function metaOf(it) {
    var bits = [];
    if (it.price) bits.push(it.price);
    if (it.store) bits.push(it.store);
    if (it.date_label) bits.push(it.date_label);
    return bits.join(" · ");
  }

  function thumbOf(it) {
    if (!it.image) return '<span class="th" aria-hidden="true"></span>';
    return '<span class="th"><img src="' + esc(it.image) + '" alt="" loading="lazy" decoding="async"></span>';
  }

  /* 구글 캘린더 종일 일정 링크 (그날 하루) */
  function gcalLink(e) {
    var d = parseD(e.date);
    var end = new Date(d.getTime() + 86400000);
    var text = e.it.title + (e.kind === "end" ? " 마감" : "");
    var det = [e.it.date_label, e.it.sale_note].filter(Boolean).join(" · ") + " · todaykitty.kr";
    return "https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + encodeURIComponent(text) +
      "&dates=" + ymd(d) + "/" + ymd(end) +
      "&details=" + encodeURIComponent(det) +
      (e.it.store ? "&location=" + encodeURIComponent(e.it.store) : "");
  }
  function itemHref(it) { return "items/" + encodeURIComponent(it.id) + ".html"; }

  /* ---------- 달력 ---------- */
  function monthKey() { return state.y + "-" + pad2(state.m + 1); }

  function monthEvents(map) {
    var pre = monthKey(), out = {};
    Object.keys(map).forEach(function (k) { if (k.indexOf(pre) === 0) out[k] = map[k]; });
    return out;
  }

  function renderGrid(map) {
    var grid = document.getElementById("calGrid");
    if (!grid) return;
    var t = todayLocal();
    var y = state.y, m = state.m;
    var first = new Date(y, m, 1), startDow = first.getDay();
    var daysIn = new Date(y, m + 1, 0).getDate();
    var prevDays = new Date(y, m, 0).getDate();
    var html = "", cells = [], i;

    for (i = 0; i < startDow; i++) {
      var pd = prevDays - startDow + 1 + i;
      cells.push({ d: pd, out: true, date: isoOf(new Date(y, m - 1, pd)) });
    }
    for (i = 1; i <= daysIn; i++) cells.push({ d: i, out: false, date: y + "-" + pad2(m + 1) + "-" + pad2(i) });
    var tail = (7 - (cells.length % 7)) % 7;
    for (i = 1; i <= tail; i++) cells.push({ d: i, out: true, date: isoOf(new Date(y, m + 1, i)) });

    cells.forEach(function (c) {
      var evs = (!c.out && map[c.date]) ? map[c.date] : [];
      var isToday = t.getFullYear() === y && t.getMonth() === m && t.getDate() === c.d && !c.out;
      var cls = "cell" + (c.out ? " out" : "") + (evs.length ? " has" : "") +
        (isToday ? " today" : "") + (state.sel === c.date ? " sel" : "");
      var chips = "";
      if (evs.length) {
        chips = evs.slice(0, 3).map(function (e) {
          var dd = chipTag(e);
          return '<a class="chip ' + e.kind + '" href="' + itemHref(e.it) + '" title="' + esc(e.it.title) + '">' +
            (dd ? '<span class="dd">' + esc(dd) + "</span>" : "") + esc(shortName(e.it)) + "</a>";
        }).join("");
        if (evs.length > 3) chips += '<span class="chip more">+' + (evs.length - 3) + "</span>";
      }
      /* 모바일 칸 — 점 대신 짧은 키워드. 2건까지는 그대로, 3건 이상은 1건 + '+N' */
      var mchips = "";
      if (evs.length) {
        var show = evs.length > 2 ? evs.slice(0, 1) : evs;
        mchips = '<span class="mchips" aria-hidden="true">' + show.map(function (e) {
          return '<span class="mchip ' + e.kind + '">' + esc(miniName(e.it)) + "</span>";
        }).join("") + (evs.length > 2 ? '<span class="mchip more">+' + (evs.length - 1) + "</span>" : "") + "</span>";
      }
      var aria = (c.out ? "" : (m + 1) + "월 " + c.d + "일") +
        (evs.length ? " · 일정 " + evs.length + "건 (" + evs.map(function (e) { return e.it.title; }).join(", ") + ")" : " · 일정 없음");
      html += '<div class="' + cls + '" data-date="' + c.date + '" data-out="' + (c.out ? "1" : "0") + '"' +
        (c.out ? ' aria-hidden="true"' : ' role="button" tabindex="0" aria-label="' + esc(aria) + '"') + '>' +
        '<span class="dn">' + c.d + (isToday ? '<span class="now">오늘</span>' : "") + "</span>" +
        mchips + '<span class="chips">' + chips + "</span></div>";
    });
    grid.innerHTML = html;
  }

  /* ---------- 오른쪽: 선택한 날 상세 ---------- */
  function renderSide(map) {
    var title = document.getElementById("sideTitle");
    var cnt = document.getElementById("sideCount");
    var body = document.getElementById("sideBody");
    if (!body) return;
    var evs = map[state.sel] || [];
    var d = parseD(state.sel);
    var label = d ? (d.getMonth() + 1) + "월 " + d.getDate() + "일 (" + DOW.charAt(d.getDay()) + ")" : "오늘 일정";
    /* 보이는 달 밖 날짜를 골랐을 때는 그 카드가 '이 달 일정'이 아님을 제목에서 밝힌다 */
    if (d && (d.getFullYear() !== state.y || d.getMonth() !== state.m)) label = "다음 일정 · " + label;
    if (title) title.textContent = label;
    if (cnt) cnt.textContent = evs.length ? evs.length + "건" : "";
    if (!evs.length) {
      var t = todayLocal(), next = null;
      Object.keys(map).sort().some(function (k) {
        if (k >= state.sel && map[k].length) { next = { k: k, e: map[k][0] }; return true; }
        return false;
      });
      body.innerHTML = '<p class="none">이 날은 일정이 없습니다.</p>' +
        (next ? '<p class="nextline">다음 일정 · <a href="#d-' + next.k + '">' +
          next.k.slice(5).replace("-", ".") + " " + esc(shortName(next.e.it)) + "</a></p>" : "");
      return;
    }
    body.innerHTML = evs.map(function (e) {
      var tg = tagFor(e);
      return '<div class="sitem">' +
        '<div class="top"><span class="tag ' + tg.tone + '">' + esc(tg.t) + "</span>" +
        '<span class="cat">' + esc(e.it.store || "") + "</span></div>" +
        '<div class="body">' + thumbOf(e.it) +
        "<div><h3><a href=\"" + itemHref(e.it) + "\">" + esc(e.it.title) + "</a></h3>" +
        '<p class="meta">' + esc(metaOf(e.it)) + "</p></div></div>" +
        '<div class="acts"><a class="ab rose" href="' + itemHref(e.it) + '">상세 보기</a>' +
        '<a class="ab" href="' + esc(gcalLink(e)) + '" target="_blank" rel="noopener">구글 캘린더</a></div>' +
        "</div>";
    }).join("");
  }

  /* ---------- 아래: 일자별 타임라인 ---------- */
  function renderList(evs) {
    var box = document.getElementById("calList");
    var ttl = document.getElementById("listTitle");
    var cnt = document.getElementById("listCount");
    if (!box) return;
    var t = todayLocal(), tkey = t.getFullYear() + "-" + pad2(t.getMonth() + 1) + "-" + pad2(t.getDate());
    var todayIso = tkey;
    var rows = evs.filter(function (e) {
      if (state.all) return e.date >= todayIso;
      return e.date.indexOf(monthKey()) === 0;
    });
    if (ttl) ttl.textContent = state.all ? "다가오는 일정 전체" : (state.m + 1) + "월 일자별 일정";
    if (cnt) cnt.textContent = rows.length ? rows.length + "건" : "";
    if (!rows.length) {
      box.innerHTML = '<p class="none">' + (state.all ? "남은 일정 없음" : "이 달 일정 없음") + "</p>";
      return;
    }
    var groups = {}, order = [];
    rows.forEach(function (e) {
      if (!groups[e.date]) { groups[e.date] = []; order.push(e.date); }
      groups[e.date].push(e);
    });
    box.innerHTML = order.map(function (k) {
      var d = parseD(k), evs2 = groups[k];
      var head = '<div class="grp' + (k === todayIso ? " today" : "") + '" id="d-' + k + '">' +
        '<div class="gh"><span class="gd">' + (d.getMonth() + 1) + "." + d.getDate() +
        "<b>" + DOW.charAt(d.getDay()) + "요일</b></span>" +
        '<span class="gn">' + evs2.length + "건</span><span class=\"gb\"></span></div>" +
        evs2.map(function (e) {
          var tg = tagFor(e);
          return '<div class="row">' + thumbOf(e.it) +
            '<div class="info"><div class="top"><span class="tag ' + tg.tone + '">' + esc(tg.t) + "</span>" +
            '<span class="cat">' + esc(e.it.store || "") + "</span></div>" +
            "<h3><a href=\"" + itemHref(e.it) + "\">" + esc(e.it.title) + "</a></h3>" +
            '<p class="sub">' + esc(metaOf(e.it)) + "</p></div>" +
            '<div class="acts"><a class="ab rose" href="' + itemHref(e.it) + '">상세</a>' +
            '<a class="ab" href="' + esc(gcalLink(e)) + '" target="_blank" rel="noopener">구글 캘린더</a></div>' +
            "</div>";
        }).join("") + "</div>";
      return head;
    }).join("");
  }

  function renderHeader(map) {
    var lbl = document.getElementById("mLbl");
    var cnt = document.getElementById("calCount");
    if (lbl) lbl.textContent = state.y + "." + pad2(state.m + 1);
    var mev = monthEvents(map);
    var n = 0;
    Object.keys(mev).forEach(function (k) { n += mev[k].length; });
    if (cnt) {
      cnt.textContent = state.y + "." + pad2(state.m + 1) + " · " + n + "건";
    }
  }

  function renderAll() {
    var map = byDate(buildEvents(state.items));
    renderHeader(map);
    renderGrid(map);
    renderSide(map);
    renderList(buildEvents(state.items));
  }

  /* ---------- 선택·이동 ---------- */
  function pickDefault(map) {
    var t = todayLocal(), tk = t.getFullYear() + "-" + pad2(t.getMonth() + 1) + "-" + pad2(t.getDate());
    if (map[tk]) return tk;
    var next = Object.keys(map).sort().filter(function (k) { return k >= tk; })[0];
    if (next) return next;
    var pre = monthKey() + "-";
    return Object.keys(map).sort().filter(function (k) { return k.indexOf(pre) === 0; })[0] || tk;
  }

  function selectDate(key, mobile) {
    var map = byDate(buildEvents(state.items));
    state.sel = key;
    renderGrid(map);
    renderSide(map);
    /* 모바일: 달력 바로 아래 선택일 상세 카드가 화면 밖이면 그 카드까지만 살짝 올린다 */
    if (mobile) {
      var side = document.getElementById("calSide");
      if (side && side.scrollIntoView) side.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }
  }

  function setMonth(y, m) {
    var d = new Date(y, m, 1);
    state.y = d.getFullYear();
    state.m = d.getMonth();
    var map = byDate(buildEvents(state.items));
    state.sel = pickDefault(map) || state.sel;
    renderAll();
  }

  /* ---------- 이벤트 ---------- */
  var gridEl = document.getElementById("calGrid");
  if (gridEl) {
    gridEl.addEventListener("click", function (e) {
      var chip = e.target.closest ? e.target.closest("a.chip") : null;
      if (chip) return;                    /* 일정 칸은 상품 상세로 바로 이동 */
      var cell = e.target.closest ? e.target.closest(".cell[data-date]") : null;
      if (!cell) return;
      var key = cell.getAttribute("data-date");
      if (cell.getAttribute("data-out") === "1") {
        var d = parseD(key);
        setMonth(d.getFullYear(), d.getMonth());
        return;
      }
      selectDate(key, window.matchMedia && window.matchMedia("(max-width:900px)").matches);
    });
    gridEl.addEventListener("keydown", function (e) {
      if (e.key !== "Enter" && e.key !== " ") return;
      var cell = e.target.closest ? e.target.closest(".cell[data-date]") : null;
      if (!cell || cell.getAttribute("data-out") === "1") return;
      e.preventDefault();
      selectDate(cell.getAttribute("data-date"), false);
    });
  }

  var prevBtn = document.getElementById("mPrev");
  var nextBtn = document.getElementById("mNext");
  var todayBtn = document.getElementById("mToday");
  var allBtn = document.getElementById("allBtn");
  if (prevBtn) prevBtn.addEventListener("click", function () { setMonth(state.y, state.m - 1); });
  if (nextBtn) nextBtn.addEventListener("click", function () { setMonth(state.y, state.m + 1); });
  if (todayBtn) todayBtn.addEventListener("click", function () {
    var t = todayLocal();
    setMonth(t.getFullYear(), t.getMonth());
    var map = byDate(buildEvents(state.items));
    selectDate(pickDefault(map), false);
  });
  if (allBtn) allBtn.addEventListener("click", function () {
    state.all = !state.all;
    allBtn.setAttribute("aria-pressed", state.all ? "true" : "false");
    renderList(buildEvents(state.items));
    var sec = document.querySelector(".listsec");
    if (state.all && sec && sec.scrollIntoView) sec.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  /* ---------- 데이터 ---------- */
  function boot(data) {
    state.items = (data && data.items) || [];
    var t = todayLocal();
    state.y = t.getFullYear();
    state.m = t.getMonth();
    var map = byDate(buildEvents(state.items));
    var pre = monthKey() + "-";
    if (!Object.keys(map).some(function (k) { return k.indexOf(pre) === 0; })) {
      var keys = Object.keys(map).sort();
      if (keys.length) {
        var p = keys[keys.length - 1].split("-").map(Number);
        state.y = p[0]; state.m = p[1] - 1;
      }
    }
    state.sel = pickDefault(map);
    renderAll();
  }

  var canFetch = !!(window.fetch && location.protocol !== "file:");
  if (!canFetch) {
    boot(SNAP);
  } else {
    fetch("data.json", { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .catch(function () { return null; })
      .then(function (j) { boot((j && j.items && j.items.length) ? j : SNAP); });
  }
})();
</script>
</body>
</html>
"""

    html = (html.replace("__CSS__", css)
                .replace("__NAVCSS__", style_block())
                .replace("__NAV__", nav.strip())
                .replace("__LD__", ld)
                .replace("__NOSCRIPT__", ns)
                .replace("__SNAP__", snap_js)
                .replace("__BASE__", BASE)
                .replace("__MAIL__", CONTACT_MAIL)
                .replace("__REFLINE__", "%s · %d건" % (ref_month.replace("-", "."), month_rows)))
    return html, snap


def main():
    check = "--check" in sys.argv
    html, snap = build()
    if check:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        print("calendar.html:", "최신" if cur == html else "차이 있음")
        return 0 if cur == html else 1
    OUT.write_text(html, encoding="utf-8")
    print("calendar.html 생성 완료 · 일정 %d건 · %.1fKB" % (len(snap), len(html.encode("utf-8")) / 1024))
    return 0


if __name__ == "__main__":
    sys.exit(main())
