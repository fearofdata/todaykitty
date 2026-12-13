#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""오늘의키티 아카이브(2026 헬로키티 연대기) 페이지를 만든다.

archive.json 이 원본이다. 이 스크립트는
  1) JSON 구조·날짜·분류·이미지 파일·출처 링크를 검증하고
  2) 월별·분류별 개수를 세어
  3) archive.html 을 통째로 다시 쓴다(카드는 정적으로 렌더, 필터·모달은 JS).

화면은 시안 A(월별 헤더 + 2열 컴팩트 도감형)를 따른다.
  - 월별 헤더: `12월 / 4점 · 최근순`
  - 2열 정사각 썸네일 그리드, 카드 아래 제목 2줄 + 날짜·분류
  - 상세는 모달(사진 갤러리·핵심 팩트·출처·관련 링크)

사용:
    python3 tools/build_archive.py            # 검증 + archive.html 생성
    python3 tools/build_archive.py --check    # 파일을 쓰지 않고 검증만
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_nav import HH_SCRIPT, header_html, style_block  # noqa: E402  전 페이지 공통 상단 헤더

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "archive.json"
OUT = HERE / "archive.html"
BASE = "https://todaykitty.kr/"
SITE = "오늘의키티"

CAT_LABEL = {"new": "새 키티 등장", "meme": "바이럴 밈", "collab": "오픈런·콜라보"}
CAT_SHORT = {"new": "새 키티", "meme": "밈", "collab": "콜라보"}

CSS = r"""
  :root{
    --paper:#FAF8F4; --card:#FFFDFA; --ink:#16130F; --ink2:#3B3630;
    --sub:#6E675E; --muted:#9A938A; --line:#E4DED3; --line2:#D3CABB;
    --rose:#E6004C; --hh:52px; --pad:16px;
  }
  *{box-sizing:border-box}
  html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
  body{margin:0;background:var(--paper);color:var(--ink);
    font-family:"Pretendard","Pretendard Variable",-apple-system,"Apple SD Gothic Neo","Noto Sans CJK KR",sans-serif;
    line-height:1.5;letter-spacing:-.01em;-webkit-font-smoothing:antialiased}
  a{color:inherit;text-decoration:none}
  button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
  h1,h2,h3{margin:0;letter-spacing:-.04em;word-break:keep-all}
  img{display:block;max-width:100%}
  ::selection{background:#F6D9E2;color:#7A0026}

  header.top{position:sticky;top:0;z-index:40;height:var(--hh);
    background:rgba(250,248,244,.96);backdrop-filter:blur(14px);
    border-bottom:1px solid var(--line)}
  .tb{height:100%;display:flex;align-items:center;gap:10px;padding:0 var(--pad);max-width:760px;margin:0 auto}
  .brand{font-size:15px;font-weight:900;letter-spacing:-.05em}
  .brand em{font-style:normal;color:var(--rose)}
  .crumb{margin-left:auto;display:flex;align-items:center;gap:8px;
    font-size:11px;color:var(--muted);font-weight:700;letter-spacing:.02em}
  .crumb i{display:block;width:1px;height:10px;background:var(--line2)}
  .crumb b{color:var(--ink2);font-weight:800}
  .crumb a{color:var(--sub)}
  .crumb a:hover{color:var(--ink)}

  main{padding:0 var(--pad) 40px;max-width:760px;margin:0 auto}

  .intro{padding:14px 0 10px}
  .eyebrow{margin:0 0 7px;font-size:10px;font-weight:800;letter-spacing:.2em;color:var(--rose)}
  .intro h1{font-size:26px;line-height:1.15;font-weight:900}
  .intro h1 .yr{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-weight:400;
    letter-spacing:-.02em;font-size:27px;color:var(--ink)}
  .intro .lead{margin:6px 0 0;font-size:12.5px;color:var(--sub);line-height:1.65}
  .stamp{display:flex;align-items:center;gap:8px;margin:9px 0 0;
    font-size:10.5px;color:var(--muted);font-weight:700;letter-spacing:.02em;flex-wrap:wrap}
  .stamp b{color:var(--ink2);font-weight:800;font-variant-numeric:tabular-nums}
  .stamp em{font-style:normal;color:var(--line2)}

  .rail{position:sticky;top:var(--hh);z-index:30;margin:0 calc(var(--pad) * -1);
    padding:9px var(--pad);background:rgba(250,248,244,.97);
    backdrop-filter:blur(12px);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
  .chips{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;max-width:760px;margin:0 auto}
  .chips::-webkit-scrollbar{display:none}
  .chip{flex:none;padding:6px 12px;border:1px solid var(--line2);border-radius:999px;
    background:var(--card);font-size:11.5px;font-weight:800;color:var(--sub);
    letter-spacing:-.02em;white-space:nowrap}
  .chip.on{background:var(--ink);border-color:var(--ink);color:#fff}
  .chip.on span{color:rgba(255,255,255,.55);font-weight:700;margin-left:4px;font-variant-numeric:tabular-nums}
  .chip span{color:var(--muted);font-weight:700;margin-left:4px;font-variant-numeric:tabular-nums}

  .mo{padding-top:27px}
  .mo:first-of-type{padding-top:15px}
  .mo-hd{display:flex;align-items:baseline;gap:8px;padding-bottom:9px;
    border-bottom:1px solid var(--ink);margin-bottom:13px}
  .mo-hd .n{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:23px;
    line-height:1;font-weight:400;letter-spacing:-.02em}
  .mo-hd .u{font-size:11.5px;font-weight:800;color:var(--ink2);margin-left:-3px}
  .mo-hd .c{margin-left:auto;font-size:10.5px;font-weight:800;color:var(--muted);
    letter-spacing:.06em;font-variant-numeric:tabular-nums}
  .mo-hd .c b{color:var(--ink2)}

  .grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:15px 11px}
  @media (min-width:640px){ .grid{grid-template-columns:repeat(3,minmax(0,1fr))} }

  .card{display:block}
  .ph{position:relative;aspect-ratio:1/1;overflow:hidden;background:#F0EBE1}
  .ph::after{content:"";position:absolute;inset:0;border:1px solid rgba(22,19,15,.09);pointer-events:none}
  .ph img{width:100%;height:100%;object-fit:cover;object-position:50% 42%;transition:transform .5s ease}
  .card:hover .ph img{transform:scale(1.02)}
  .ph .no{position:absolute;left:0;top:0;background:rgba(255,253,250,.94);
    border-right:1px solid var(--line);border-bottom:1px solid var(--line);
    padding:3px 6px 4px;font-family:"Iowan Old Style",Palatino,Georgia,serif;
    font-size:9.5px;letter-spacing:.08em;color:var(--sub);line-height:1}
  .card h3{margin:8px 0 0;font-size:12.8px;line-height:1.42;font-weight:800;letter-spacing:-.045em;
    display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .cm{margin:6px 0 0;display:flex;align-items:center;gap:6px;font-size:10px;font-weight:800;
    letter-spacing:.04em;color:var(--muted)}
  .cm .d{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:11px;
    letter-spacing:.02em;color:var(--rose)}
  .cm .k{padding-left:6px;border-left:1px solid var(--line2);color:var(--sub);font-weight:700}
  .cm .g{padding-left:6px;border-left:1px solid var(--line2);color:var(--muted);font-weight:700}

  .after{margin-top:26px;padding-top:18px;border-top:1px solid var(--line);
    display:flex;align-items:center;justify-content:space-between;
    font-size:11.5px;color:var(--muted);font-weight:700}
  .after b{color:var(--ink2);font-weight:800}
  .after .go{display:inline-flex;align-items:center;gap:6px;color:var(--rose);font-weight:800}
  .after .go i{display:block;width:16px;height:1px;background:var(--rose)}

  .empty{display:none;margin:34px 0;font-size:12.5px;color:var(--muted);text-align:center}
  .empty.show{display:block}

  footer.site{border-top:1px solid var(--line);margin-top:34px;padding:18px var(--pad) 34px;
    font-size:11px;color:var(--muted);line-height:1.7}
  footer.site .inn{max-width:760px;margin:0 auto}
  footer.site p{margin:0 0 4px}
  footer.site .disc{color:#A39A90;font-size:10.5px;margin-top:8px}
  footer.site a{text-decoration:underline;text-underline-offset:2px}

  /* ---------- 상세 모달 ---------- */
  .modal-wrap{position:fixed;inset:0;z-index:100;display:none}
  .modal-wrap.open{display:block}
  .modal-bg{position:absolute;inset:0;background:rgba(22,19,15,.46)}
  .modal{position:absolute;left:0;right:0;bottom:0;top:6vh;max-width:720px;margin:0 auto;
    background:var(--card);border-radius:18px 18px 0 0;overflow-y:auto;-webkit-overflow-scrolling:touch;
    box-shadow:0 -10px 40px rgba(0,0,0,.18)}
  @media (min-width:720px){ .modal{top:8vh;bottom:4vh;border-radius:18px} }
  .modal .x{position:sticky;top:0;float:right;margin:10px 10px 0 0;z-index:3;
    width:34px;height:34px;border-radius:50%;background:rgba(255,253,250,.94);border:1px solid var(--line);
    font-size:19px;line-height:30px;text-align:center;color:var(--ink2)}
  .m-media{position:relative;background:#F0EBE1}
  .m-media img{width:100%;height:44vh;object-fit:cover}
  .m-media .cr{position:absolute;right:10px;bottom:10px;background:rgba(255,253,250,.92);
    padding:3px 8px;border-radius:999px;font-size:9.5px;color:var(--muted);font-weight:700}
  .m-gal{display:flex;gap:8px;overflow-x:auto;padding:10px 14px 2px;-webkit-overflow-scrolling:touch;scrollbar-width:thin}
  .m-gal figure{margin:0;flex:0 0 auto;width:132px}
  .m-gal img{width:132px;height:132px;object-fit:cover;border:1px solid var(--line);background:var(--paper)}
  .m-gal figcaption{margin-top:4px;font-size:9.5px;color:var(--muted);line-height:1.4}
  .m-body{padding:14px 16px 20px}
  .m-meta{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px;font-size:10.5px;color:var(--muted);font-weight:700}
  .m-meta .date{font-family:"Iowan Old Style",Palatino,Georgia,serif;color:var(--rose);font-size:12px;letter-spacing:.02em}
  .m-body h2{margin:0 0 8px;font-size:19px;line-height:1.35;font-weight:900}
  .m-sum{margin:0 0 10px;font-size:12.5px;color:var(--ink2);line-height:1.7;font-weight:600}
  .m-doc{font-size:12.5px;color:var(--sub);line-height:1.8}
  .m-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;margin:14px 0 0;
    background:var(--line);border:1px solid var(--line)}
  .m-facts div{background:var(--card);padding:9px 10px}
  .m-facts dt{font-size:9.5px;letter-spacing:.08em;color:var(--muted);font-weight:800;margin:0 0 3px}
  .m-facts dd{margin:0;font-size:11.5px;color:var(--ink2);line-height:1.5;font-weight:600}
  .m-src{margin-top:14px}
  .m-src h3{font-size:10px;letter-spacing:.1em;color:var(--muted);font-weight:800;margin:0 0 6px}
  .m-src ul{list-style:none;margin:0;padding:0}
  .m-src li{margin:0 0 4px;font-size:11.5px}
  .m-src a{color:var(--ink2);text-decoration:underline;text-underline-offset:2px;word-break:break-all}
  .m-rel{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
  .m-rel a{display:inline-block;padding:6px 10px;border:1px solid var(--line2);border-radius:999px;
    font-size:11px;font-weight:800;color:var(--ink2)}
  .m-nav{position:sticky;bottom:0;display:flex;gap:8px;padding:10px 14px;
    background:rgba(255,253,250,.96);border-top:1px solid var(--line);backdrop-filter:blur(8px)}
  .m-nav button{flex:1;padding:10px;border:1px solid var(--line2);border-radius:10px;
    font-size:11.5px;font-weight:800;color:var(--ink2);background:var(--card)}
  .m-nav button:disabled{color:#C9C2B8;border-color:var(--line)}
"""

HTML = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="./favicon.ico">
<link rel="icon" type="image/png" sizes="192x192" href="./assets/logo/favicon-192.png">
<link rel="apple-touch-icon" href="./assets/logo/apple-touch-icon.png">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Q8MB34WJS9"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-Q8MB34WJS9');
</script>
<title>2026 헬로키티 연대기 | 오늘의키티 키티소식</title>
<meta name="description" content="2026년 1월부터 12월까지, 공식 발표와 보도로 날짜를 확인한 헬로키티 소식만 모았습니다.">
<link rel="canonical" href="https://todaykitty.kr/archive.html">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:title" content="2026 헬로키티 연대기">
<meta property="og:description" content="공식 발표와 보도로 날짜를 확인한 헬로키티 소식만 모았습니다.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://todaykitty.kr/archive.html">
<meta property="og:site_name" content="오늘의키티">
<meta property="og:locale" content="ko_KR">
<meta property="og:image" content="{{OG_IMAGE}}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="2026 헬로키티 연대기">
<meta name="twitter:description" content="공식 발표와 보도로 날짜를 확인한 헬로키티 소식만 모았습니다.">
<meta name="twitter:image" content="{{OG_IMAGE}}">
<meta name="theme-color" content="#FAF8F4">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{{CSS}}</style>
{{NAV}}
<script type="application/ld+json">
{{LD}}
</script>
</head>
<body>

{{HEADER}}

<main>
  <section class="intro">
    <p class="eyebrow">2026 HELLO KITTY ARCHIVE</p>
    <h1>헬로키티 <span class="yr">연대기</span></h1>
    <p class="lead">{{INTRO}}</p>
    <p class="stamp"><b>{{N}}점</b> <em>·</em> {{PERIOD}} <em>·</em> {{CHECK}}</p>
  </section>

  <nav class="rail" aria-label="분류">
    <div class="chips" role="group" aria-label="분류별 보기">
      {{CATS}}
    </div>
  </nav>

  <div id="blocks">
{{BLOCKS}}
  </div>

  <p class="empty" id="empty">이 조건에 해당하는 소식이 없습니다. 다른 분류를 골라 주세요.</p>

  <div class="after">
    <span>2026.01 — 12 <b>총 {{N}}점</b></span>
    <a class="go" href="./index.html#grid">신상 목록 <i></i></a>
  </div>
</main>

<footer class="site">
  <div class="inn">
    <p class="t">오늘의키티 · 헬로키티 신상 매거진</p>
    <p>{{NOTE}}</p>
    <p>© 2026 오늘의키티 · 개인이 운영하는 정보 페이지입니다. 산리오·각 브랜드와 공식 제휴 관계가 아닙니다.</p>
    <p class="disc">{{CREDITS}} 각 브랜드·매체의 저작물이며 사건 소개 목적으로만 사용합니다. 밈 이미지는 산리오 공식 이미지가 아닙니다.</p>
    <p>문의 <a href="mailto:todaykitty.kr@gmail.com">todaykitty.kr@gmail.com</a> · <a href="https://www.instagram.com/todaykitty.kr/" target="_blank" rel="noopener">@todaykitty.kr</a> · <a href="./privacy.html">개인정보처리방침</a></p>
  </div>
</footer>

<div class="modal-wrap" id="modal" aria-hidden="true">
  <div class="modal-bg" data-close="1"></div>
  <div class="modal" role="dialog" aria-modal="true" aria-labelledby="mTitle">
    <button class="x" type="button" data-close="1" aria-label="닫기">×</button>
    <div id="mInner"></div>
    <div class="m-nav">
      <button type="button" id="mPrev">← 이전</button>
      <button type="button" id="mNext">다음 →</button>
    </div>
  </div>
</div>

<script>
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  var blocks = Array.prototype.slice.call(document.querySelectorAll('.mo'));
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var emptyEl = document.getElementById('empty');
  var modal = document.getElementById('modal');
  var mInner = document.getElementById('mInner');
  var mPrev = document.getElementById('mPrev');
  var mNext = document.getElementById('mNext');
  var state = { cat: 'all' };
  var visible = cards.slice();
  var current = -1;
  var lastFocus = null;

  function apply(silent) {
    visible = [];
    cards.forEach(function (c) {
      var ok = state.cat === 'all' || c.getAttribute('data-cat') === state.cat;
      c.hidden = !ok;
      if (ok) { visible.push(c); }
    });
    blocks.forEach(function (b) {
      var shown = b.querySelectorAll('.card:not([hidden])').length;
      b.hidden = shown === 0;
      var cnt = b.querySelector('.c');
      if (cnt) {
        var total = parseInt(b.getAttribute('data-total'), 10) || 0;
        cnt.innerHTML = shown === total
          ? '<b>' + shown + '점</b>' + (b.getAttribute('data-first') === '1' ? ' · 최근순' : '')
          : '<b>' + shown + '점</b> / ' + total + '점';
      }
    });
    emptyEl.className = visible.length ? 'empty' : 'empty show';
    chips.forEach(function (b) {
      var on = b.getAttribute('data-cat') === state.cat;
      b.className = on ? 'chip on' : 'chip';
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (!silent && window.history && window.history.replaceState) {
      var h = state.cat === 'all' ? '' : '#c=' + state.cat;
      window.history.replaceState(null, '', h || (location.pathname + location.search));
    }
  }

  function openByCard(card) {
    var id = card.getAttribute('data-id');
    var tpl = document.querySelector('template[data-for="' + id + '"]');
    if (!tpl) { return; }
    lastFocus = document.activeElement;
    mInner.innerHTML = tpl.innerHTML;
    current = visible.indexOf(card);
    modal.className = 'modal-wrap open';
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    mPrev.disabled = current <= 0;
    mNext.disabled = current < 0 || current >= visible.length - 1;
    var box = modal.querySelector('.modal');
    if (box) { box.scrollTop = 0; }
    var x = modal.querySelector('.x');
    if (x) { x.focus(); }
    if (window.history && window.history.replaceState) {
      window.history.replaceState(null, '', '#p=' + id);
    }
  }

  function openById(id) {
    var card = document.querySelector('.card[data-id="' + id + '"]');
    if (!card) { return false; }
    if (card.hidden) { state.cat = 'all'; apply(true); }
    openByCard(card);
    return true;
  }

  function close() {
    modal.className = 'modal-wrap';
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    current = -1;
    apply(true);
    if (lastFocus && lastFocus.focus) { lastFocus.focus(); }
  }

  function step(dir) {
    var next = current + dir;
    if (next < 0 || next >= visible.length) { return; }
    openByCard(visible[next]);
  }

  chips.forEach(function (b) {
    b.addEventListener('click', function () {
      state.cat = b.getAttribute('data-cat');
      apply(false);
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  });
  cards.forEach(function (c) {
    c.addEventListener('click', function (ev) {
      ev.preventDefault();
      openByCard(c);
    });
  });
  mPrev.addEventListener('click', function () { step(-1); });
  mNext.addEventListener('click', function () { step(1); });
  modal.addEventListener('click', function (ev) {
    var t = ev.target;
    if (t && t.getAttribute && t.getAttribute('data-close')) { close(); }
  });
  document.addEventListener('keydown', function (ev) {
    if (modal.className.indexOf('open') === -1) { return; }
    if (ev.key === 'Escape') { close(); }
    if (ev.key === 'ArrowLeft') { step(-1); }
    if (ev.key === 'ArrowRight') { step(1); }
  });
  window.addEventListener('hashchange', function () { route(); });

  function route() {
    var h = location.hash.replace(/^#/, '');
    if (!h) { return; }
    var map = {};
    h.split('&').forEach(function (pair) {
      var kv = pair.split('=');
      if (kv.length === 2) { map[kv[0]] = decodeURIComponent(kv[1]); }
    });
    if (map.p) { if (!openById(map.p)) { close(); } return; }
    if (map.c) { state.cat = map.c; }
    apply(true);
  }

  apply(true);
  route();
})();
</script>
{{HH}}</body>
</html>
"""


def fail(msg: str) -> None:
    print("검증 실패 · " + msg)
    sys.exit(1)


def load():
    if not DATA.exists():
        fail("archive.json 이 없습니다")
    raw = DATA.read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        fail("archive.json 파싱 오류: %s (line %d)" % (e.msg, e.lineno))
    return data


def validate(data):
    for key in ("title", "year", "updated", "intro", "note", "categories", "items"):
        if key not in data:
            fail("archive.json 에 '%s' 가 없습니다" % key)
    if data["year"] != 2026:
        fail("연도는 2026 이어야 합니다 (현재 %r)" % data["year"])
    cats = [c["key"] for c in data["categories"]]
    if sorted(cats) != sorted(CAT_LABEL):
        fail("분류 키가 %r 입니다. 기대값 %r" % (cats, list(CAT_LABEL)))
    if not data["items"]:
        fail("아카이브 항목이 비어 있습니다")

    ids, dates, images = set(), [], set()
    for it in data["items"]:
        for key in ("id", "date", "date_label", "category", "title", "summary",
                    "docent", "image", "image_credit", "facts", "sources"):
            if key not in it or it[key] in ("", [], None):
                fail("%s: '%s' 가 비었습니다" % (it.get("id", "?"), key))
        if it["id"] in ids:
            fail("id 중복: %s" % it["id"])
        ids.add(it["id"])
        try:
            d = date.fromisoformat(it["date"])
        except ValueError:
            fail("%s: 날짜 형식이 아닙니다 (%s)" % (it["id"], it["date"]))
        if d.year != 2026:
            fail("%s: 2026년 사건만 수록합니다 (%s)" % (it["id"], it["date"]))
        if it["date_label"].replace(".", "-") != it["date"]:
            fail("%s: date_label 과 date 가 다릅니다" % it["id"])
        if it["id"][:10] != it["date"]:
            print("  참고 · id 앞 날짜와 date 가 다릅니다:", it["id"], it["date"])
        if it["category"] not in CAT_LABEL:
            fail("%s: 알 수 없는 분류 %s" % (it["id"], it["category"]))
        img = HERE / it["image"].lstrip("./")
        if not img.exists():
            fail("%s: 이미지 파일이 없습니다 %s" % (it["id"], it["image"]))
        images.add(it["image"])
        for g in it.get("gallery") or []:
            gf = HERE / g["file"].lstrip("./")
            if not gf.exists():
                fail("%s: 갤러리 이미지가 없습니다 %s" % (it["id"], g["file"]))
        if len(it["docent"]) < 80:
            fail("%s: 해설이 너무 짧습니다 (%d자)" % (it["id"], len(it["docent"])))
        for s in it["sources"]:
            if not re.match(r"^https?://", s.get("url", "")):
                fail("%s: 출처 URL 이 아닙니다 %r" % (it["id"], s.get("url")))
        for f in it["facts"]:
            if not (isinstance(f, list) and len(f) == 2 and all(f)):
                fail("%s: facts 형식은 [항목, 값] 입니다" % it["id"])
        dates.append(d)

    if len(images) != len(data["items"]):
        dup = [i for i, c in Counter(it["image"] for it in data["items"]).items() if c > 1]
        print("  참고 · 같은 이미지를 쓰는 항목:", ", ".join(dup) if dup else "없음")
    data["items"].sort(key=lambda x: x["date"], reverse=True)
    return data


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def render(data):
    items = data["items"]
    cats = Counter(i["category"] for i in items)
    n = len(items)
    first = min(i["date_label"] for i in items)
    last = max(i["date_label"] for i in items)
    latest = items[0]
    ver = data["updated"].replace("-", "")
    og_image = BASE + latest["image"].lstrip("./") + "?v=" + ver
    raw = []
    for i in items:
        c = (i.get("image_credit") or "").strip()
        if not c:
            continue
        c = c.split(":")[-1].strip() if c.count(":") == 1 and len(c.split(":")[0]) < 12 else c
        if c not in raw:
            raw.append(c)

    cat_chips = ['<button type="button" class="chip on" data-cat="all" aria-pressed="true">전체<span>%d</span></button>' % n]
    for c in data["categories"]:
        cat_chips.append(
            '<button type="button" class="chip" data-cat="%s" aria-pressed="false">%s<span>%d</span></button>'
            % (c["key"], esc(CAT_SHORT[c["key"]]), cats.get(c["key"], 0)))

    # 월별 블록 + 카드
    months = sorted({i["date"][5:7] for i in items}, reverse=True)
    blocks = []
    num = 0
    for idx, mm in enumerate(months):
        month_items = [i for i in items if i["date"][5:7] == mm]
        cards = []
        for it in month_items:
            num += 1
            gallery = it.get("gallery") or []
            gal_html = ""
            if gallery:
                gal_html = '<div class="m-gal">' + "".join(
                    '<figure><img src="%s?v=%s" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>'
                    % (esc(g["file"]), ver, esc(it["title"] + " 사진"), esc(g.get("credit", ""))) for g in gallery) + "</div>"
            rel = ""
            if it.get("related"):
                rel = ('<div class="m-rel">' + "".join(
                    '<a href="%s">%s</a>' % (esc(r["url"]), esc(r["label"])) for r in it["related"]) + "</div>")
            cards.append("""        <a class="card" href="#p={id}" data-id="{id}" data-cat="{cat}" aria-label="{title} 상세 보기">
          <div class="ph">
            <img src="{img}" alt="{alt}" loading="lazy" decoding="async" width="800" height="800"{fit}>
            <span class="no">No. {num}</span>
          </div>
          <h3>{title}</h3>
          <p class="cm"><span class="d">{md}</span><span class="k">{catshort}</span>{galcnt}</p>
        </a>
        <template data-for="{id}">
          <div class="m-media"><img src="{img}" alt="{alt}"><span class="cr">{credit}</span></div>
          {gal}
          <div class="m-body">
            <p class="m-meta"><span class="date">{dl}</span><span>{catlabel}</span>·<span>{place}</span></p>
            <h2 id="mTitle">{title}</h2>
            <p class="m-sum">{summary}</p>
            <div class="m-doc">{docent}</div>
            <dl class="m-facts">{facts}</dl>
            <div class="m-src"><h3>출처</h3><ul>{sources}</ul></div>
            {rel}
          </div>
        </template>""".format(
                id=esc(it["id"]), cat=it["category"], num="%03d" % num,
                title=esc(it["title"]), img=esc(it["image"] + "?v=" + ver),
                alt=esc(it["title"] + " 사진"),
                fit=' style="object-position:50% 50%"' if it.get("fit") == "mat" else "",
                credit=esc(it["image_credit"]), dl=esc(it["date_label"]),
                md=esc(it["date"][5:7] + "." + it["date"][8:10]),
                catshort=esc(CAT_SHORT[it["category"]]), catlabel=esc(CAT_LABEL[it["category"]]),
                galcnt=('<span class="g">사진 %d</span>' % (1 + len(gallery))) if gallery else "",
                summary=esc(it["summary"]), docent=esc(it["docent"]), place=esc(it.get("place", "")),
                facts="".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(k), esc(v)) for k, v in it["facts"]),
                sources="".join('<li><a href="%s" target="_blank" rel="noopener nofollow">%s</a></li>'
                                % (esc(s["url"]), esc(s["label"])) for s in it["sources"]),
                gal=gal_html, rel=rel))
        blocks.append("""  <section class="mo" data-month="{mm}" data-total="{total}" data-first="{isfirst}">
    <div class="mo-hd">
      <span class="n">{m}</span><span class="u">월</span>
      <span class="c"><b>{total}점</b>{rec}</span>
    </div>
    <div class="grid">
{cards}
    </div>
  </section>""".format(
            mm=mm, m=int(mm), total=len(month_items),
            isfirst="1" if idx == 0 else "0",
            rec=" · 최근순" if idx == 0 else "",
            cards="\n".join(cards)))

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": BASE + "archive.html#page",
                "url": BASE + "archive.html",
                "name": "2026 헬로키티 연대기",
                "description": data["intro"],
                "inLanguage": "ko-KR",
                "dateModified": data["updated"],
                "isPartOf": {"@type": "WebSite", "name": SITE, "url": BASE},
                "mainEntity": {"@id": BASE + "archive.html#list"},
            },
            {
                "@type": "ItemList",
                "@id": BASE + "archive.html#list",
                "numberOfItems": n,
                "itemListOrder": "https://schema.org/ItemListOrderDescending",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i,
                        "name": it["title"],
                        "url": BASE + "archive.html#p=" + it["id"],
                    }
                    for i, it in enumerate(items, 1)
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "오늘의키티", "item": BASE},
                    {"@type": "ListItem", "position": 2, "name": "2026 키티소식", "item": BASE + "archive.html"},
                ],
            },
        ],
    }

    repl = {
        "{{OG_IMAGE}}": esc(og_image),
        "{{CSS}}": CSS,
        "{{NAV}}": style_block(),
        "{{HH}}": HH_SCRIPT,
        "{{HEADER}}": header_html("", active="archive").strip(),
        "{{LD}}": json.dumps(ld, ensure_ascii=False, indent=1),
        "{{INTRO}}": esc(data["intro"]),
        "{{NOTE}}": esc(data["note"]),
        "{{PERIOD}}": esc(first[:7] + " — " + last[:7]),
        "{{CHECK}}": esc(data.get("checkline", data["updated"])),
        "{{N}}": str(n),
        "{{CATS}}": "".join(cat_chips),
        "{{BLOCKS}}": "\n".join(blocks),
        "{{CREDITS}}": esc("이미지 출처 · " + " · ".join(raw) + "."),
    }
    html = HTML
    for k, v in repl.items():
        html = html.replace(k, v)
    return html, n, Counter(i["date"][5:7] for i in items), cats


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    data = load()
    data = validate(data)
    html, n, months, cats = render(data)
    if "--check" in argv:
        print("검증 통과 · %d점" % n)
        return 0
    OUT.write_text(html, encoding="utf-8")
    print("아카이브 %d건 · %d개월" % (n, len([m for m in months if months[m]])))
    print("  월별:", ", ".join("%d월 %d" % (int(m), months[m]) for m in sorted(months, reverse=True)))
    print("  분류:", ", ".join("%s %d" % (CAT_LABEL[k], cats.get(k, 0)) for k in CAT_LABEL))
    print("archive.html 생성 · %d자" % len(html))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
