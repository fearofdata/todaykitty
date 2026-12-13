#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""오늘의키티 아카이브(2026 헬로키티 연대기·밈 박물관) 페이지를 만든다.

archive.json 이 원본이다. 이 스크립트는
  1) JSON 구조·날짜·분류·이미지 파일·출처 링크를 검증하고
  2) 월별·분류별 개수를 세어
  3) archive.html 을 통째로 다시 쓴다(카드는 정적으로 렌더, 필터·모달은 JS).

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

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "archive.json"
OUT = HERE / "archive.html"
BASE = "https://todaykitty.kr/"
SITE = "오늘의키티"

CSS = r"""
  :root{
    --paper:#FAF8F4; --paper2:#F2EDE4; --card:#FFFDFA;
    --ink:#16130F; --ink2:#3B3630; --sub:#6E675E; --muted:#9A938A;
    --line:#E5DFD4; --line2:#D5CCBE;
    --rose:#B00036; --rose-dp:#8A002A; --rose-soft:#FBEDF1;
    --max:1180px; --hh:57px;
  }
  *{box-sizing:border-box}
  html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
  body{margin:0;background:var(--paper);color:var(--ink);
    font-family:"Pretendard","Pretendard Variable",-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
    line-height:1.55;-webkit-font-smoothing:antialiased;letter-spacing:-.005em}
  a{color:inherit;text-decoration:none}
  button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
  h1,h2,h3,h4{letter-spacing:-.035em;margin:0}
  img{max-width:100%;display:block}
  ::selection{background:#F6D9E2;color:#7A0026}

  header.site{position:sticky;top:0;z-index:40;background:rgba(250,248,244,.94);
    backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
  .bar{max-width:var(--max);margin:0 auto;padding:13px 24px;display:flex;align-items:center;gap:20px}
  .logo{display:flex;align-items:center;flex:none}
  .logo img{height:29px;width:auto}
  nav.top{margin-left:auto;display:flex;align-items:center;gap:18px;flex-wrap:wrap}
  nav.top a{font-size:13.5px;color:var(--sub);padding:6px 0;border-bottom:2px solid transparent;transition:.15s}
  nav.top a:hover{color:var(--ink)}
  nav.top a.active{color:var(--ink);font-weight:800;border-color:var(--rose)}
  nav.top .cur{color:var(--rose);font-weight:700;border-bottom-color:#F0C3D1}
  nav.top .sm{display:none}

  main{max-width:var(--max);margin:0 auto;padding:0 24px}

  /* ---------- 전시장 입구 ---------- */
  .hero{padding:64px 0 34px;border-bottom:1px solid var(--line)}
  .hall{display:flex;align-items:center;gap:14px;font-size:11px;letter-spacing:.2em;
    color:var(--rose);font-weight:800;text-transform:uppercase}
  .hall::after{content:"";height:1px;flex:1;background:var(--line2)}
  .hero h1{margin:22px 0 0;font-size:clamp(34px,6vw,68px);line-height:1.02;font-weight:900}
  .hero h1 .yr{display:block;font-family:"Iowan Old Style",Palatino,"Palatino Linotype","AppleMyungjo",Georgia,serif;
    font-weight:400;font-size:clamp(64px,13vw,150px);letter-spacing:-.05em;line-height:.82;color:var(--ink)}
  .hero h1 .ttl{display:block;margin-top:10px;font-size:clamp(28px,4.4vw,52px);letter-spacing:-.055em}
  .hero h1 .ttl em{font-style:normal;color:var(--rose)}
  .hero .lead{margin:20px 0 0;max-width:660px;color:var(--sub);font-size:15px;line-height:1.85}
  .ticket{list-style:none;display:flex;flex-wrap:wrap;gap:0;margin:26px 0 0;padding:0;
    border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
  .ticket li{flex:1 1 180px;padding:14px 18px 14px 0;border-right:1px solid var(--line)}
  .ticket li:last-child{border-right:0}
  .ticket li:not(:first-child){padding-left:18px}
  .ticket .k{display:block;font-size:10.5px;letter-spacing:.16em;color:var(--muted);font-weight:800;margin-bottom:5px}
  .ticket .v{font-size:14px;font-weight:700;color:var(--ink2)}

  /* ---------- 관람 안내 ---------- */
  .guide{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-bottom:1px solid var(--line)}
  .guide div{padding:26px 24px 26px 0;border-right:1px solid var(--line)}
  .guide div:last-child{border-right:0;padding-right:0}
  .guide div:not(:first-child){padding-left:24px}
  .guide .no{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:12px;color:var(--rose);letter-spacing:.1em}
  .guide h3{font-size:14.5px;margin:6px 0 8px;font-weight:800}
  .guide p{margin:0;font-size:12.5px;color:var(--sub);line-height:1.75}

  /* ---------- 필터 레일 ---------- */
  .rail{position:sticky;top:var(--hh);z-index:30;background:rgba(250,248,244,.96);
    backdrop-filter:blur(12px);border-bottom:1px solid var(--line);margin:0 -24px;padding:0 24px}
  .rail-in{max-width:var(--max);margin:0 auto;padding:14px 0 12px}
  .months{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;-ms-overflow-style:none;
    border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:10px}
  .months::-webkit-scrollbar{display:none}
  .months button{flex:none;display:inline-flex;align-items:baseline;gap:5px;padding:7px 11px;border-radius:6px;
    font-size:12.5px;font-weight:700;color:var(--sub);white-space:nowrap;transition:.14s}
  .months button b{font-size:10.5px;font-weight:700;color:var(--muted);font-variant-numeric:tabular-nums}
  .months button:hover{background:var(--paper2);color:var(--ink)}
  .months button[aria-pressed="true"]{background:var(--ink);color:#fff}
  .months button[aria-pressed="true"] b{color:rgba(255,255,255,.62)}
  .months button:focus-visible{outline:2px solid var(--rose);outline-offset:2px}
  .cats{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  .cats .lab{font-size:10.5px;letter-spacing:.16em;color:var(--muted);font-weight:800;margin-right:4px}
  .chips{display:flex;gap:6px;flex-wrap:wrap}
  .chips button{padding:6px 11px;border:1px solid var(--line2);border-radius:999px;background:var(--card);
    font-size:12px;font-weight:700;color:var(--sub);transition:.14s;white-space:nowrap}
  .chips button:hover{border-color:#BEB3A2;color:var(--ink)}
  .chips button[aria-pressed="true"]{border-color:var(--rose);background:var(--rose-soft);color:var(--rose)}
  .chips button:focus-visible{outline:2px solid var(--rose);outline-offset:2px}
  .count{margin:0 0 0 auto;font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums}
  .count b{color:var(--ink);font-weight:800}

  /* ---------- 전시실 ---------- */
  .room{padding:38px 0 10px;display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
  .room h2{font-size:13px;font-weight:800;letter-spacing:.14em;color:var(--ink)}
  .room .sub{font-size:12px;color:var(--muted)}
  #gallery{scroll-margin-top:calc(var(--hh) + 118px)}
  .gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:34px 26px;padding:26px 0 20px}
  .card{display:flex;flex-direction:column;background:transparent;border:0;padding:0;text-align:left;
    color:inherit;scroll-margin-top:calc(var(--hh) + 120px)}
  .card[hidden]{display:none}
  .card:focus-visible{outline:2px solid var(--rose);outline-offset:4px}
  .ph{position:relative;overflow:hidden;background:var(--paper2);aspect-ratio:4/5}
  .ph::after{content:"";position:absolute;inset:0;border:1px solid rgba(22,19,15,.07);pointer-events:none}
  .ph img{width:100%;height:100%;object-fit:cover;transition:transform .55s ease,filter .3s}
  .ph.mat{background:#F1ECE2}
  .ph.mat img{object-fit:contain;outline:1px solid rgba(22,19,15,.08);outline-offset:-1px}
  .card:hover .ph img{transform:scale(1.025)}
  .card .no{position:absolute;left:0;bottom:0;background:rgba(255,253,250,.94);border-top:1px solid var(--line);
    border-right:1px solid var(--line);padding:5px 9px;font-size:10px;letter-spacing:.1em;color:var(--sub);
    font-family:"Iowan Old Style",Palatino,Georgia,serif}
  .label{padding:14px 2px 0}
  .meta{display:flex;align-items:center;gap:8px;font-size:10.5px;letter-spacing:.06em;color:var(--muted);font-weight:800}
  .meta .date{color:var(--rose);font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:12px;letter-spacing:.04em}
  .meta .cat{border-left:1px solid var(--line2);padding-left:8px}
  .card h3{margin:8px 0 0;font-size:17px;line-height:1.4;font-weight:800;letter-spacing:-.035em}
  .card .sum{margin:7px 0 0;font-size:12.8px;line-height:1.7;color:var(--sub);
    display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
  .card .more{margin:11px 0 0;font-size:11.5px;font-weight:800;color:var(--ink2);
    display:inline-flex;align-items:center;gap:6px}
  .card .more i{display:block;width:14px;height:1px;background:var(--rose);transition:width .2s}
  .card:hover .more i{width:24px}
  .empty{display:none;padding:70px 0 60px;text-align:center;color:var(--muted);font-size:13.5px}
  .empty.show{display:block}

  /* ---------- 큐레이터 노트 ---------- */
  .closing{margin:56px 0 0;border-top:1px solid var(--line);padding:40px 0 60px;
    display:grid;grid-template-columns:1.25fr .75fr;gap:44px}
  .closing .k{font-size:10.5px;letter-spacing:.18em;color:var(--rose);font-weight:800}
  .closing h2{font-size:clamp(22px,2.6vw,30px);margin:10px 0 14px;font-weight:900;letter-spacing:-.045em}
  .closing p{margin:0 0 12px;font-size:13.5px;line-height:1.9;color:var(--sub)}
  .closing .rule{height:1px;background:var(--line);margin:22px 0}
  .next{display:flex;flex-direction:column;justify-content:flex-start;gap:10px}
  .next a{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:14px 16px;
    border:1px solid var(--line2);background:var(--card);font-size:13px;font-weight:700;transition:.15s}
  .next a:hover{border-color:var(--rose);color:var(--rose)}
  .next a span{color:var(--muted);font-weight:600;font-size:11.5px}

  /* ---------- 상세 모달 ---------- */
  .modal-wrap{position:fixed;inset:0;z-index:100;display:none}
  .modal-wrap.open{display:block}
  .modal-bg{position:absolute;inset:0;background:rgba(22,19,15,.55);backdrop-filter:blur(3px)}
  .modal{position:relative;max-width:900px;margin:0 auto;top:50%;transform:translateY(-50%);
    background:var(--card);border:1px solid var(--line);max-height:calc(100vh - 36px);overflow:auto;
    box-shadow:0 30px 80px rgba(22,19,15,.28);animation:up .18s ease}
  @keyframes up{from{opacity:0;transform:translateY(-47%)}to{opacity:1;transform:translateY(-50%)}}
  .x{position:absolute;right:10px;top:10px;z-index:3;width:36px;height:36px;border-radius:50%;
    background:rgba(255,253,250,.94);border:1px solid var(--line);font-size:20px;line-height:1;
    display:grid;place-items:center;color:var(--ink2)}
  .x:hover{background:#fff;color:var(--rose)}
  .m-media{position:relative;background:var(--paper2);max-height:52vh;overflow:hidden}
  .m-media img{width:100%;height:52vh;object-fit:cover}
  .m-gal{display:flex;gap:10px;overflow-x:auto;padding:12px 22px 2px;-webkit-overflow-scrolling:touch;scrollbar-width:thin}
  .m-gal figure{margin:0;flex:0 0 auto;width:186px}
  .m-gal img{width:186px;height:186px;object-fit:cover;border-radius:12px;background:var(--paper2);border:1px solid var(--line)}
  .m-gal figcaption{margin-top:6px;font-size:11px;color:var(--muted);line-height:1.4}
  .m-media.mat{background:#F1ECE2}
  .m-media.mat img{object-fit:contain}
  .m-media .cr{position:absolute;right:0;bottom:0;background:rgba(22,19,15,.62);color:#fff;
    font-size:10px;padding:4px 8px;letter-spacing:.04em}
  .m-body{padding:26px 30px 30px}
  .m-meta{display:flex;align-items:center;gap:9px;margin:0 0 8px;font-size:10.5px;letter-spacing:.08em;
    color:var(--muted);font-weight:800}
  .m-meta .date{color:var(--rose);font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:12.5px}
  .m-body h2{font-size:clamp(21px,2.6vw,27px);line-height:1.34;font-weight:900;letter-spacing:-.045em}
  .m-sum{margin:12px 0 0;font-size:14px;color:var(--ink2);line-height:1.75;font-weight:600}
  .m-doc{margin:18px 0 0;font-size:14px;line-height:1.95;color:var(--sub);letter-spacing:-.003em}
  .m-facts{margin:22px 0 0;padding:0;border-top:1px solid var(--line)}
  .m-facts div{display:grid;grid-template-columns:104px 1fr;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}
  .m-facts dt{font-size:11.5px;color:var(--muted);font-weight:800;letter-spacing:.02em}
  .m-facts dd{margin:0;font-size:12.8px;color:var(--ink2);line-height:1.65}
  .m-src{margin:22px 0 0}
  .m-src h3{font-size:10.5px;letter-spacing:.16em;color:var(--muted);font-weight:800;margin:0 0 8px}
  .m-src ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}
  .m-src a{font-size:12.5px;color:var(--rose);text-decoration:underline;text-underline-offset:3px;
    text-decoration-color:#E9BFCD;word-break:break-all}
  .m-src a:hover{text-decoration-color:var(--rose)}
  .m-rel{margin:16px 0 0;display:flex;gap:8px;flex-wrap:wrap}
  .m-rel a{font-size:12px;font-weight:700;border:1px solid var(--line2);padding:7px 11px;color:var(--ink2)}
  .m-rel a:hover{border-color:var(--rose);color:var(--rose)}
  .m-nav{display:flex;justify-content:space-between;gap:10px;padding:14px 30px 22px;
    border-top:1px solid var(--line);margin-top:6px}
  .m-nav button{font-size:12px;font-weight:800;color:var(--sub);padding:8px 2px}
  .m-nav button:hover{color:var(--rose)}
  .m-nav button[disabled]{opacity:.32;cursor:default}

  /* ---------- 푸터 ---------- */
  footer.site{border-top:1px solid var(--line);background:var(--paper2);margin-top:0}
  .foot{max-width:var(--max);margin:0 auto;padding:34px 24px 46px;font-size:12.5px;color:var(--sub)}
  .foot p{margin:0 0 9px;line-height:1.75}
  .foot .t{color:var(--ink);font-weight:800;font-size:12px;letter-spacing:.06em;margin-bottom:12px}
  .foot a{color:var(--sub);text-decoration:underline;text-underline-offset:2px;text-decoration-color:var(--line2)}
  .foot a:hover{color:var(--rose)}
  .foot .disc{margin-top:14px;font-size:11px;color:#8D877D;max-width:760px;line-height:1.7}

  @media (max-width:980px){
    nav.top{gap:12px}
    nav.top .full{display:none}
    nav.top .sm{display:inline}
    .gallery{grid-template-columns:repeat(2,minmax(0,1fr))}
    .guide{grid-template-columns:1fr}
    .guide div{border-right:0;border-bottom:1px solid var(--line);padding:20px 0!important}
    .guide div:last-child{border-bottom:0}
    .closing{grid-template-columns:1fr;gap:26px}
  }
  @media (max-width:640px){
    :root{--hh:53px}
    .bar{padding:11px 16px;gap:10px}
    .logo img{height:25px}
    nav.top{gap:7px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;min-width:0;padding:4px 2px 4px 0}
    nav.top::-webkit-scrollbar{display:none}
    nav.top a{font-size:11.5px;white-space:nowrap;flex:none;letter-spacing:-.03em}
    nav.top a.hide-sm{display:none}
    main{padding:0 16px}
    .guide{display:flex;gap:16px;padding:12px 0;border-bottom:1px solid var(--line);
      overflow-x:auto;scrollbar-width:none}
    .guide::-webkit-scrollbar{display:none}
    .guide div{border:0;padding:0!important;flex:none}
    .guide .no{display:none}
    .guide h3{font-size:11.5px;margin:0;white-space:nowrap;color:var(--ink2)}
    .guide p{display:none}
    .hero{padding:34px 0 22px}
    .hero h1{margin-top:16px}
    .hero h1 .yr{font-size:clamp(58px,22vw,96px)}
    .hero h1 .ttl{font-size:26px;margin-top:6px}
    .hero .lead{font-size:13.5px;line-height:1.8;margin-top:14px}
    .ticket{margin-top:18px}
    .ticket li{flex:1 1 50%;padding:10px 10px 10px 0;border-right:0}
    .ticket li:nth-child(2){border-right:0;padding-left:12px}
    .ticket li:nth-child(3){flex-basis:100%;border-top:1px solid var(--line);padding-left:0}
    .ticket .v{font-size:12.5px}
    .rail{margin:0 -16px;padding:0 16px}
    .rail-in{padding:10px 0}
    .months{padding-bottom:8px;margin-bottom:8px}
    .months button{padding:6px 8px;font-size:12px}
    .cats .lab{display:none}
    .count{margin-left:0;flex-basis:100%;font-size:11.5px;padding-top:2px}
    .room{padding:22px 0 0}
    .gallery{grid-template-columns:1fr;gap:26px;padding:16px 0 8px}
    .card h3{font-size:16.5px}
    .card .sum{-webkit-line-clamp:4;font-size:13px}
    .closing{margin-top:34px;padding:28px 0 40px}
    .m-media,.m-media img{height:40vh}
    .m-body{padding:20px 18px 24px}
    .m-facts div{grid-template-columns:88px 1fr}
    .m-nav{padding:0 18px 20px}
    .x{right:8px;top:8px}
  }
  @media (prefers-reduced-motion:reduce){
    html{scroll-behavior:auto}
    *{animation:none!important;transition:none!important}
  }
"""

CAT_LABEL = {"new": "새 키티 등장", "meme": "바이럴 밈", "collab": "오픈런·콜라보"}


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
    months = Counter(i["date"][5:7] for i in items)
    cats = Counter(i["category"] for i in items)
    n = len(items)
    first = min(i["date_label"] for i in items)
    last = max(i["date_label"] for i in items)
    latest = items[0]
    og_image = BASE + latest["image"].lstrip("./")

    month_buttons = ['<button type="button" data-month="all" aria-pressed="true">전체 <b>%d</b></button>' % n]
    for m in range(12, 0, -1):
        mm = "%02d" % m
        month_buttons.append(
            '<button type="button" data-month="%s" aria-pressed="false">%d월 <b>%d</b></button>'
            % (mm, m, months.get(mm, 0)))

    cat_buttons = ['<button type="button" data-cat="all" aria-pressed="true">전체</button>']
    for c in data["categories"]:
        cat_buttons.append(
            '<button type="button" data-cat="%s" aria-pressed="false">%s <b>%d</b></button>'
            % (c["key"], esc(c["label"]), cats.get(c["key"], 0)))

    guide = []
    for c in data["categories"]:
        guide.append(
            '<div><span class="no">%s</span><h3>%s</h3><p>%s</p></div>'
            % (esc(c["key"].upper()), esc(c["label"]), esc(c["desc"])))

    cards = []
    for idx, it in enumerate(items, 1):
        num = "%03d" % idx
        rel = ""
        if it.get("related"):
            rel = ('<div class="m-rel">' + "".join(
                '<a href="%s">%s</a>' % (esc(r["url"]), esc(r["label"])) for r in it["related"]) + "</div>")
        fit = it.get("fit", "cover")
        mat = " mat" if fit == "mat" else ""
        gallery = it.get("gallery") or []
        gal_html = ""
        if gallery:
            gal_html = '<div class="m-gal">' + "".join(
                '<figure><img src="%s" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>'
                % (esc(g["file"]), esc(it["title"] + " 사진"), esc(g.get("credit", ""))) for g in gallery) + "</div>"
            more_txt = "사진 %d장 · 해설" % (1 + len(gallery))
        else:
            more_txt = "해설 읽기"
        cards.append("""      <a class="card" href="#p={id}" data-id="{id}" data-month="{month}" data-cat="{cat}" aria-label="{title} 상세 해설 보기">
            <div class="ph{mat}">
              <img src="{img}" alt="{alt}" loading="lazy" decoding="async" width="800" height="1000">
              <span class="no">No. {num}</span>
            </div>
            <div class="label">
              <p class="meta"><span class="date">{dl}</span><span class="cat">{catlabel}</span></p>
              <h3>{title}</h3>
              <p class="sum">{summary}</p>
              <span class="more">{more}<i></i></span>
            </div>
          </a>
          <template data-for="{id}">
            <div class="m-media{mat}"><img src="{img}" alt="{alt}"><span class="cr">{credit}</span></div>
            {gal}
            <div class="m-body">
              <p class="m-meta"><span class="date">{dl}</span><span>{catlabel}</span><span>·</span><span>{place}</span></p>
              <h2>{title}</h2>
              <p class="m-sum">{summary}</p>
              <div class="m-doc">{docent}</div>
              <dl class="m-facts">{facts}</dl>
              <div class="m-src"><h3>출처</h3><ul>{sources}</ul></div>
              {rel}
            </div>
          </template>""".format(
                id=esc(it["id"]), month=it["date"][5:7], cat=it["category"], mat=mat,
                title=esc(it["title"]), img=esc(it["image"]), alt=esc(it["title"] + " 사진"),
                credit=esc(it["image_credit"]), num=num, dl=esc(it["date_label"]), more=more_txt, gal=gal_html,
                catlabel=CAT_LABEL[it["category"]], summary=esc(it["summary"]),
                docent=esc(it["docent"]), place=esc(it.get("place", "")),
                facts="".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(k), esc(v)) for k, v in it["facts"]),
                sources="".join('<li><a href="%s" target="_blank" rel="noopener nofollow">%s</a></li>'
                                % (esc(s["url"]), esc(s["label"])) for s in it["sources"]),
                rel=rel))

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": BASE + "archive.html#page",
                "url": BASE + "archive.html",
                "name": "2026 헬로키티 아카이브",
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
                    {"@type": "ListItem", "position": 2, "name": "2026 아카이브", "item": BASE + "archive.html"},
                ],
            },
        ],
    }
    ld_json = json.dumps(ld, ensure_ascii=False, indent=1)

    html = """<!DOCTYPE html>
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
<title>2026 헬로키티 아카이브 | 오늘의키티</title>
<meta name="description" content="2026년 1월부터 12월까지, 날짜와 출처를 확인한 헬로키티 소식 모음. 팝업·한정판·밈을 월별로 정리했습니다.">
<link rel="canonical" href="https://todaykitty.kr/archive.html">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:title" content="2026 헬로키티 아카이브">
<meta property="og:description" content="2026년 헬로키티 소식 모음. 공식 발표와 보도로 날짜를 확인한 사건만 실었습니다.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://todaykitty.kr/archive.html">
<meta property="og:site_name" content="오늘의키티">
<meta property="og:locale" content="ko_KR">
<meta property="og:image" content="{{OG_IMAGE}}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="2026 헬로키티 아카이브">
<meta name="twitter:description" content="2026년 헬로키티 소식 모음. 월별 정리 · 출처 표기.">
<meta name="twitter:image" content="{{OG_IMAGE}}">
<meta name="theme-color" content="#FAF8F4">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{{CSS}}</style>
<script type="application/ld+json">
{{LD}}
</script>
</head>
<body>
<header class="site">
  <div class="bar">
    <a class="logo" href="./index.html" aria-label="오늘의키티 홈">
      <img src="./assets/logo/todaykitty-logo-horizontal.png" alt="오늘의키티" width="121" height="29" decoding="async">
    </a>
    <nav class="top" aria-label="주요 메뉴">
      <a href="./index.html#grid"><span class="full">신상 목록</span><span class="sm">상품</span></a>
      <a href="./index.html#calendar"><span class="full">신상 캘린더</span><span class="sm">캘린더</span></a>
      <a class="hide-sm" href="./index.html#stores">판매처</a>
      <a class="active" href="./archive.html" aria-current="page">아카이브</a>
      <a href="https://www.instagram.com/todaykitty.kr/" target="_blank" rel="noopener"><span class="full">인스타그램</span><span class="sm">인스타</span></a>
      <a class="hide-sm" href="mailto:todaykitty.kr@gmail.com"><span class="full">광고·제휴 문의</span><span class="sm">문의</span></a>
      <a class="cur" href="./guides/verish.html">큐레이션</a>
    </nav>
  </div>
</header>

<main>
  <section class="hero">
    <p class="hall">Archive · Hello Kitty</p>
    <h1><span class="yr">2026</span><span class="ttl">키티 <em>연대기</em></span></h1>
    <p class="lead">{{INTRO}}</p>
    <ul class="ticket">
      <li><span class="k">기간</span><span class="v">{{PERIOD}}</span></li>
      <li><span class="k">수록</span><span class="v">{{N}}건</span></li>
      <li><span class="k">확인</span><span class="v">{{CHECK}}</span></li>
    </ul>
  </section>

  <section class="guide" aria-label="분류 안내">
    {{GUIDE}}
  </section>

  <div class="rail" id="rail">
    <div class="rail-in">
      <div class="months" role="group" aria-label="월별 보기">
        {{MONTHS}}
      </div>
      <div class="cats">
        <span class="lab">분류</span>
        <div class="chips" role="group" aria-label="분류별 보기">
          {{CATS}}
        </div>
        <p class="count" id="count" aria-live="polite">전체 <b>{{N}}</b>건</p>
      </div>
    </div>
  </div>

  <section id="gallery">
    <div class="room">
      <h2 id="roomTitle">2026 전체</h2>
      <span class="sub" id="roomSub">최근 사건부터</span>
    </div>
    <div class="gallery" id="grid">
{{CARDS}}
    </div>
    <p class="empty" id="empty">이 조건에 해당하는 소식이 없습니다. 다른 월이나 분류를 골라 주세요.</p>
  </section>

  <section class="closing">
    <div>
      <p class="k">기록 기준</p>
      <h2>날짜와 출처를 확인한 소식만</h2>
      <p>{{NOTE}}</p>
    </div>
    <div class="next">
      <a href="./index.html#grid">신상 목록 <span>전체 보기 →</span></a>
      <a href="./guides/popup.html">이번 달 팝업 <span>보기 →</span></a>
      <a href="./index.html#calendar">발매 캘린더 <span>보기 →</span></a>
      <a href="mailto:todaykitty.kr@gmail.com">정정·제보 <span>메일 →</span></a>
    </div>
  </section>
</main>

<footer class="site">
  <div class="foot">
    <p class="t">오늘의키티 · 헬로키티 신상 매거진</p>
    <p>2026 헬로키티 아카이브. 2026년 1~12월 소식 중 날짜와 출처를 확인한 것만 실었습니다.</p>
    <p>© 2026 오늘의키티 · 개인이 운영하는 정보 페이지입니다. 산리오·각 브랜드와 공식 제휴 관계가 아닙니다.</p>
    <p class="disc">이미지 출처 · CJ온스타일 · 티머니 · 산리오 · 리카리카 · 레이브 · 유니클로 · 헤럴드경제 · 스포츠서울 · 젠티 · 스파오 · CASETiFY · 소니코리아 · aeae · 켄트로얄 · 젤라또 피케 · 연합뉴스 · 스타벅스 코리아 · 베리시 · 9090girl · 인스타그램 @prom.pudding. 각 브랜드·매체의 저작물이며 사건 소개 목적으로만 사용합니다. 밈 이미지는 산리오 공식 이미지가 아닙니다.</p>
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
  var grid = document.getElementById('grid');
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var monthBtns = Array.prototype.slice.call(document.querySelectorAll('.months button'));
  var catBtns = Array.prototype.slice.call(document.querySelectorAll('.chips button'));
  var countEl = document.getElementById('count');
  var roomTitle = document.getElementById('roomTitle');
  var roomSub = document.getElementById('roomSub');
  var emptyEl = document.getElementById('empty');
  var modal = document.getElementById('modal');
  var mInner = document.getElementById('mInner');
  var mPrev = document.getElementById('mPrev');
  var mNext = document.getElementById('mNext');
  var state = { month: 'all', cat: 'all' };
  var visible = cards.slice();
  var current = -1;
  var lastFocus = null;

  function catName(key) {
    var map = { all: '전체', new: '새 키티 등장', meme: '바이럴 밈', collab: '오픈런·콜라보' };
    return map[key] || key;
  }

  function apply(silent) {
    visible = [];
    var i, c;
    for (i = 0; i < cards.length; i++) {
      c = cards[i];
      var okMonth = state.month === 'all' || c.getAttribute('data-month') === state.month;
      var okCat = state.cat === 'all' || c.getAttribute('data-cat') === state.cat;
      if (okMonth && okCat) {
        c.hidden = false;
        visible.push(c);
      } else {
        c.hidden = true;
      }
    }
    countEl.innerHTML = '전체 <b>' + visible.length + '</b>건';
    emptyEl.className = visible.length ? 'empty' : 'empty show';
    var mLabel = state.month === 'all' ? '2026 전체' : parseInt(state.month, 10) + '월';
    roomTitle.textContent = state.cat === 'all'
      ? mLabel
      : mLabel + " · " + catName(state.cat);
    roomSub.textContent = visible.length ? '최근 날짜부터' : '조건에 맞는 소식 없음';
    monthBtns.forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-month') === state.month ? 'true' : 'false');
    });
    catBtns.forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-cat') === state.cat ? 'true' : 'false');
    });
    if (!silent) {
      var h = [];
      if (state.month !== 'all') { h.push('m=' + state.month); }
      if (state.cat !== 'all') { h.push('c=' + state.cat); }
      if (window.history && window.history.replaceState) {
        window.history.replaceState(null, '', h.length ? '#' + h.join('&') : location.pathname + location.search);
      }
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
    if (card.hidden) {
      state.month = 'all'; state.cat = 'all'; apply(true);
    }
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

  monthBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      state.month = b.getAttribute('data-month');
      apply(false);
    });
  });
  catBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      state.cat = b.getAttribute('data-cat');
      apply(false);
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
    if (map.p) {
      if (!openById(map.p)) { close(); }
      return;
    }
    if (map.m) { state.month = map.m; }
    if (map.c) { state.cat = map.c; }
    apply(true);
  }

  apply(true);
  route();
})();
</script>
</body>
</html>
"""
    repl = {
        "{{OG_IMAGE}}": esc(og_image), "{{CSS}}": CSS, "{{LD}}": ld_json,
        "{{INTRO}}": esc(data["intro"]), "{{NOTE}}": esc(data["note"]),
        "{{PERIOD}}": esc(first[:7] + " — " + last[:7]), "{{N}}": str(n),
        "{{CHECK}}": esc(data["checkline"]), "{{GUIDE}}": "".join(guide),
        "{{MONTHS}}": "".join(month_buttons), "{{CATS}}": "".join(cat_buttons),
        "{{CARDS}}": "\n".join(cards),
    }
    for key, val in repl.items():
        html = html.replace(key, val)
    if "{{" in html:
        fail("치환되지 않은 템플릿 토큰이 있습니다")
    return html, n, months, cats


def main():
    check_only = "--check" in sys.argv
    data = load()
    data = validate(data)
    html, n, months, cats = render(data)
    print("아카이브 %d건 · %d개월" % (n, len([m for m in months if months[m]])))
    print("  월별:", ", ".join("%d월 %d" % (int(m), months[m]) for m in sorted(months, reverse=True)))
    print("  분류:", ", ".join("%s %d" % (CAT_LABEL[k], cats[k]) for k in CAT_LABEL))
    if check_only:
        old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        print("archive.html 반영 상태:", "최신" if old == html else "차이 있음")
        return 0 if old == html else 1
    OUT.write_text(html, encoding="utf-8")
    print("archive.html 생성 · %d자" % len(html))
    return 0


if __name__ == "__main__":
    sys.exit(main())
