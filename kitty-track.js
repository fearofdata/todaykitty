/* ============================================================================
   오늘의키티 · 클릭 트래킹 공통 모듈 (index.html / analytics.html 공용)
   ----------------------------------------------------------------------------
   저장 위치 : localStorage["kitty_click_stats"]  (최근 4,000건 유지)
   기록 필드 : id(상품 id) · item(상품명) · store(아이템 판매처) · vendor(클릭한
              판매처/채널 키 — coupang·naver·oliveyoung·musinsa·kream 등)
              · vendorLabel · kind(channel/affiliate/source/banner/
              inquiry) · linkKind(direct_affiliate/template_affiliate/
              search_fallback/channel_direct) · page · stage · url · ts(밀리초) · day(YYYY-MM-DD)

   공개 훅
   · window.trackClick(record)  : 페이지 어디서든 호출 가능한 기록 함수
   · window.KITTY_TRACK_HOOK(r) : 정의해 두면 record마다 자동 호출됩니다.
                                  별도 서버·도구로 보낼 때 여기에 붙이세요.

   GA4 (측정 ID G-Q8MB34WJS9 · 스트림 '오늘의키티')
   페이지 <head>의 gtag.js 스니펫이 window.gtag 를 만들면 아래가 자동 전송됩니다.
   · kitty_store_click   (channel, channel_label, item_id, item_title, link_kind, guide)
   · kitty_item_view     (item_id, item_title, category, content_type)
   · kitty_filter_change (category)
   · kitty_item_page_view (item_id, item_title, category, page_type) — 상품 상세(/items/*.html)
     정적 페이지가 열릴 때 한 번. 모달의 kitty_item_view 와 섞지 않으려고 이름을 따로 둡니다.
   링크 클릭은 trackClick() 한 번이면 자동, 나머지는 window.KITTY_GA 로 호출.

   가이드 페이지(guides/*.html) — 페이지 자동 트래킹
   <body data-kitty-page data-guide-title="..."> 로 표시한 페이지만 아래가 붙습니다.
   · a[data-track] · a.cta 클릭을 자동 기록 (data-vendor·data-vendor-label·data-kind
     ·data-link-kind·data-item·data-item-title 를 읽고, 없으면 URL로 판매처 추정)
   · data-guide-title 은 기록·GA 의 guide 파라미터로 들어가 '어느 가이드가 클릭을
     만들었는지' 를 구분합니다.

   상품 상세(items/*.html) — 같은 자동 트래킹
   <body data-kitty-page data-item="상품 id" data-item-title="..." data-item-category="...">
   · 링크에 data-item 이 없으면 <body> 의 상품 id·이름을 씁니다(판매처 목록 링크 등).
   · 페이지가 열릴 때 kitty_item_page_view 를 한 번 보냅니다(page_type: item).
   index.html 은 자체 핸들러(trackAnchor)로 기록하므로 여기서는 body 표시가 있을 때만
   붙습니다(중복 기록 방지). 다른 페이지에서 붙이려면 KITTY_TRACK.bindPage() 를 호출.

   link_kind (2026-12-12 고정 · 상품별 제휴 직링크가 수익 정산의 기준)
   · direct_affiliate   data.json 아이템의 affiliate_links[판매처] 개별 직링크
   · template_affiliate affiliate-config.js 의 linkTemplate(채널 공통 제휴 링크)
   · search_fallback    제휴 코드 없이 판매처 검색으로 나간 링크
   · channel_direct     판매처 자체 링크(재고·예약 확인처 등)
   호출부가 rec.linkKind 로 직접 넘기면 그 값을 쓰고, 없으면 kind 에서 추정합니다.
   ========================================================================== */
(function (w) {
  "use strict";

  var KEY = "kitty_click_stats";
  var MAX = 4000;

  var HOSTS = [
    { re: /(^|\.)coupang\.com$/i,                     key: "coupang",     label: "쿠팡(파트너스)" },
    { re: /(^|\.)coupang\.partners|partners\.coupang/i, key: "coupang",     label: "쿠팡(파트너스)" },
    { re: /(^|\.)brandconnect\.naver\.com$/i,          key: "naver",       label: "네이버 브랜드커넥트" },
    { re: /(^|\.)naver\.com$/i,                        key: "naver",       label: "네이버 쇼핑" },
    { re: /(^|\.)oliveyoung\.co\.kr$/i,                key: "oliveyoung",  label: "올리브영" },
    { re: /(^|\.)musinsa\.com$/i,                      key: "musinsa",     label: "무신사" },
    { re: /(^|\.)kream\.co\.kr$/i,                     key: "kream",       label: "크림(KREAM)" },
    { re: /(^|\.)29cm\.co\.kr$/i,                      key: "29cm",        label: "29CM" },
    { re: /(^|\.)a-bly\.com$/i,                        key: "ably",        label: "에이블리" },
    { re: /(^|\.)gift\.kakao\.com$/i,                  key: "kakaogift",   label: "카카오 선물하기" },
    { re: /(^|\.)ozip\.me$/i,                          key: "ohou",        label: "오늘의집" },
    { re: /(^|\.)ohou\.se$/i,                          key: "ohou",        label: "오늘의집" },
    { re: /(^|\.)kyobobook\.co\.kr$/i,                 key: "kyobo",       label: "교보문고" },
    { re: /(^|\.)gmarket\.co\.kr$/i,                   key: "gmarket",     label: "G마켓" },
    { re: /(^|\.)klook\.com$/i,                        key: "klook",       label: "클룩(Klook)" },
    { re: /(^|\.)lpweb\.kr$/i,                         key: "linkprice",   label: "링크프라이스" },
    { re: /(^|\.)sanrio\.co\.jp$/i,                    key: "sanrio_jp",   label: "산리오 재팬" },
    { re: /(^|\.)prtimes\.jp$/i,                       key: "prtimes",     label: "PR TIMES(공식 보도)" },
    { re: /(^|\.)casetify\.com$/i,                     key: "casetify",    label: "CASETiFY" },
    { re: /(^|\.)sanriokorea\.co\.kr$/i,               key: "sanrio",      label: "산리오 코리아" },
    { re: /(^|\.)10x10\.co\.kr$/i,                     key: "tenbyten",    label: "텐바이텐" },
    { re: /(^|\.)7-eleven\.co\.kr$/i,                  key: "seveneleven", label: "세븐일레븐" },
    { re: /(^|\.)starbucks\.co\.kr$/i,                 key: "starbucks",   label: "스타벅스" },
    { re: /(^|\.)daisomall\.co\.kr$/i,                 key: "daiso",       label: "다이소" },
    { re: /(^|\.)bgfretail\.com$/i,                    key: "cu",          label: "CU" },
    { re: /(^|\.)gs25\.com$/i,                         key: "cvs",         label: "편의점 앱" },
    { re: /(^|\.)instagram\.com$|(^|\.)ig\.me$/i,      key: "instagram",   label: "인스타그램" }
  ];

  var STORE_KEYS = {
    "세븐일레븐": "seveneleven", "스타벅스": "starbucks", "올리브영": "oliveyoung",
    "다이소": "daiso", "CU": "cu", "쿠팡": "coupang", "네이버": "naver",
    "네이버 쇼핑": "naver", "무신사": "musinsa", "크림": "kream", "크림(KREAM)": "kream",
    "29CM": "29cm", "에이블리": "ably", "카카오 선물하기": "kakaogift",
    "산리오 코리아": "sanrio", "텐바이텐": "tenbyten", "편의점 앱": "cvs", "GS25": "cvs"
  };

  /* ---------- GA4 브리지 ---------------------------------------------------
     window.gtag 가 있을 때만 이벤트를 보냅니다. gtag.js 가 차단·미로드면 조용히
     건너뛰고, 클릭 기록(localStorage)은 그대로 남습니다.
     link_kind 정리: affiliate(제휴·수수료 링크) / official(원문·공식 보도)
                     / direct(판매처 직통·재고 확인처)
  ------------------------------------------------------------------------ */
  var GA_EVENT = {
    store: "kitty_store_click",
    view: "kitty_item_view",
    pageView: "kitty_item_page_view",
    filter: "kitty_filter_change"
  };
  /* 실제로 GA4로 보낼 클릭 종류 (문의·복사 같은 내부 액션은 제외) */
  var GA_LINK_KINDS = { affiliate: 1, channel: 1, source: 1, banner: 1, link: 1 };

  /* link_kind 값 — index.html 의 data-link-kind 가 이 값을 그대로 넘긴다 */
  var LINK_KIND_VALUES = { direct_affiliate: 1, template_affiliate: 1, search_fallback: 1, channel_direct: 1 };

  function hasGtag() { return typeof w.gtag === "function"; }

  function sendEvent(name, params) {
    if (!hasGtag()) return false;
    try { w.gtag("event", name, params || {}); return true; } catch (e) { return false; }
  }

  function linkKindOf(kind) {
    var k = String(kind || "").toLowerCase();
    if (LINK_KIND_VALUES[k]) return k;
    if (k === "affiliate") return "affiliate";
    if (k === "source" || k === "official") return "official";
    return "direct";
  }

  function gaStoreClick(r) {
    if (!r) return false;
    var p = {
      channel: String(r.vendor || "direct"),
      channel_label: String(r.vendorLabel || r.vendor || "기타"),
      item_id: String(r.id || "-"),
      item_title: String(r.item || ""),
      link_kind: String(r.linkKind || linkKindOf(r.kind))
    };
    if (r.guide) p.guide = String(r.guide);
    return sendEvent(GA_EVENT.store, p);
  }

  function gaItemView(it) {
    if (!it) return false;
    return sendEvent(GA_EVENT.view, {
      item_id: String(it.id || "-"),
      item_title: String(it.title || ""),
      category: String(it.category || ""),
      content_type: String(it.content_type || "sale")
    });
  }

  function gaFilterChange(category) {
    return sendEvent(GA_EVENT.filter, { category: String(category || "전체") });
  }

  /* 상품 상세(/items/*.html)처럼 한 페이지가 상품 하나인 경우의 조회 이벤트 */
  function gaItemPageView(p) {
    if (!p || !p.id) return false;
    return sendEvent(GA_EVENT.pageView, {
      item_id: String(p.id),
      item_title: String(p.title || ""),
      category: String(p.category || ""),
      page_type: "item"
    });
  }

  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function ymd(d) {
    d = d instanceof Date ? d : new Date(d);
    return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate());
  }

  function readAll() {
    try {
      var raw = w.localStorage.getItem(KEY);
      var list = raw ? JSON.parse(raw) : [];
      return Array.isArray(list) ? list : [];
    } catch (e) { return []; }
  }
  function writeAll(list) {
    try { w.localStorage.setItem(KEY, JSON.stringify(list.slice(-MAX))); } catch (e) {}
  }

  /* 링크프라이스(lpweb.kr)는 m= 파라미터로 실제 머천트를 넘긴다 */
  var LPWEB_MERCHANTS = {
    gmarket: { key: "gmarket", label: "G마켓" },
    kbbook:  { key: "kyobo",   label: "교보문고" },
    klook:   { key: "klook",   label: "클룩(Klook)" }
  };

  /* URL 문자열을 host·query 로 나눈다 (new URL 없이도 동작) */
  function splitUrl(s) {
    var m = /^https?:\/\/([^\/?#]+)([^#]*)/i.exec(String(s || ""));
    if (!m) return { host: "", search: "" };
    var rest = m[2] || "";
    var q = rest.indexOf("?");
    return {
      host: m[1].replace(/:\d+$/, "").toLowerCase(),
      search: q > -1 ? rest.slice(q) : ""
    };
  }

  /* URL(또는 판매처명)로 클릭한 채널 키를 추정한다 */
  function detectVendor(urlOrName) {
    var s = String(urlOrName || "");
    if (!s) return { key: "official", label: "원문·공식" };
    if (STORE_KEYS[s]) return { key: STORE_KEYS[s], label: s };
    var host = "";
    var search = "";
    if (/^https?:/i.test(s)) {
      var parts = splitUrl(s);
      host = parts.host;
      search = parts.search;
    } else { host = s.toLowerCase(); }
    for (var i = 0; i < HOSTS.length; i++) {
      if (!HOSTS[i].re.test(host)) continue;
      if (HOSTS[i].key === "linkprice") {
        var m = /[?&]m=([^&]+)/i.exec(search);
        var mer = m ? LPWEB_MERCHANTS[decodeURIComponent(m[1]).toLowerCase()] : null;
        if (mer) return { key: mer.key, label: mer.label };
      }
      return { key: HOSTS[i].key, label: HOSTS[i].label };
    }
    return { key: "official", label: "원문·공식" };
  }

  function vendorForStore(name) {
    var k = STORE_KEYS[String(name || "").trim()];
    return k ? { key: k, label: name } : null;
  }

  function track(rec) {
    rec = rec || {};
    var now = new Date();
    var detected = rec.vendor ? { key: rec.vendor, label: rec.vendorLabel || rec.vendor } : detectVendor(rec.url || "");
    var r = {
      id: String(rec.itemId || rec.id || "-"),
      item: String(rec.itemTitle || rec.item || ""),
      store: String(rec.store || ""),
      vendor: String(detected.key || "official"),
      vendorLabel: String(rec.vendorLabel || detected.label || "기타"),
      kind: String(rec.kind || "link"),
      linkKind: String(rec.linkKind || ""),
      guide: String(rec.guide || ""),
      page: String(rec.page || (w.location.pathname.split("/").pop() || "index.html")),
      stage: rec.stage ? String(rec.stage) : "",
      url: rec.url ? String(rec.url).slice(0, 500) : "",
      ts: now.getTime(),
      day: ymd(now)
    };
    var list = readAll();
    list.push(r);
    writeAll(list);
    if (GA_LINK_KINDS[r.kind]) gaStoreClick(r);
    try { if (typeof w.KITTY_TRACK_HOOK === "function") w.KITTY_TRACK_HOOK(r); } catch (e) {}
    return r;
  }

  function summary(filter) {
    var list = readAll();
    if (filter && filter.since) list = list.filter(function (r) { return r.ts >= filter.since; });
    list.sort(function (a, b) { return a.ts - b.ts; });

    var byVendor = {}, byItem = {}, byDay = {}, byKind = {};
    list.forEach(function (r) {
      var v = byVendor[r.vendor];
      if (!v) { v = byVendor[r.vendor] = { key: r.vendor, label: r.vendorLabel || r.vendor, clicks: 0, first: r.ts, last: r.ts }; }
      v.clicks++;
      if (r.vendorLabel) v.label = r.vendorLabel;
      if (r.ts < v.first) v.first = r.ts;
      if (r.ts > v.last) v.last = r.ts;

      var it = byItem[r.id];
      if (!it) { it = byItem[r.id] = { id: r.id, title: r.item || r.id, store: r.store || "", clicks: 0, vendors: {}, last: r.ts }; }
      it.clicks++;
      if (r.item) it.title = r.item;
      if (r.store) it.store = r.store;
      if (r.ts > it.last) it.last = r.ts;
      it.vendors[r.vendor] = (it.vendors[r.vendor] || 0) + 1;

      var day = r.day || ymd(r.ts);
      byDay[day] = (byDay[day] || 0) + 1;
      byKind[r.kind] = (byKind[r.kind] || 0) + 1;
    });

    return {
      total: list.length,
      today: byDay[ymd(new Date())] || 0,
      byVendor: byVendor, byItem: byItem, byDay: byDay, byKind: byKind,
      list: list
    };
  }

  function clear() { writeAll([]); }

  /* 테스트용 클릭 시뮬레이션 ------------------------------------------------- */
  function seed(opts) {
    opts = opts || {};
    var items = (opts.items || []).filter(Boolean);
    if (!items.length) return 0;
    var count = opts.count || 80;
    var days = opts.days || 7;
    var weights = opts.vendors || [
      { key: "coupang", label: "쿠팡(파트너스)", w: 5 },
      { key: "naver", label: "네이버 쇼핑", w: 3 },
      { key: "oliveyoung", label: "올리브영", w: 2 },
      { key: "musinsa", label: "무신사", w: 2 },
      { key: "kream", label: "크림(KREAM)", w: 1 },
      { key: "29cm", label: "29CM", w: 2 },
      { key: "ably", label: "에이블리", w: 2 },
      { key: "kakaogift", label: "카카오 선물하기", w: 2 },
      { key: "sanrio", label: "산리오 코리아", w: 1 },
      { key: "tenbyten", label: "텐바이텐", w: 1 },
      { key: "seveneleven", label: "세븐일레븐", w: 2 },
      { key: "starbucks", label: "스타벅스", w: 2 },
      { key: "daiso", label: "다이소", w: 1 },
      { key: "cu", label: "CU", w: 1 },
      { key: "official", label: "원문·공식", w: 3 }
    ];
    var bag = [];
    weights.forEach(function (v) { for (var i = 0; i < v.w; i++) bag.push(v); });

    var now = Date.now();
    var made = [];
    for (var i = 0; i < count; i++) {
      var it = items[Math.floor(Math.random() * items.length)];
      var vv = bag[Math.floor(Math.random() * bag.length)];
      // 최근일수록 촘촘하게: 0~1 난수를 제곱해 과거로 밀어 넣는다
      var back = Math.pow(Math.random(), 1.8) * days * 86400000;
      var ts = Math.floor(now - back);
      var d = new Date(ts);
      made.push({
        id: String(it.id), item: String(it.title || it.id), store: String(it.store || ""),
        vendor: vv.key, vendorLabel: vv.label,
        kind: (vv.key === "coupang" || vv.key === "naver" || vv.key === "oliveyoung" || vv.key === "musinsa" || vv.key === "kream" || vv.key === "29cm" || vv.key === "ably" || vv.key === "kakaogift") ? "affiliate" : "channel",
        page: "index.html", stage: "", url: "", ts: ts, day: ymd(d)
      });
    }
    writeAll(readAll().concat(made));
    return made.length;
  }

  /* ---------- 가이드 페이지 자동 트래킹 -------------------------------------
     <body data-kitty-page data-guide-title="..."> 가 있는 페이지만 붙습니다.
     index.html 은 자체 trackAnchor 로 기록하므로 여기서 잡지 않습니다(중복 방지).
  ------------------------------------------------------------------------ */
  var AUTO_SELECTOR = "a[data-track],a.cta";

  function attr(a, name) {
    if (!a || !a.getAttribute) return "";
    return a.getAttribute(name) || "";
  }

  function guideTitle() {
    var b = w.document && w.document.body;
    return b && b.getAttribute ? String(b.getAttribute("data-guide-title") || "") : "";
  }

  /* <body> 에 붙은 페이지 식별자 — 상품 상세는 data-item, 가이드는 data-guide-title */
  function pageInfo() {
    var b = w.document && w.document.body;
    function g(n) { return b && b.getAttribute ? String(b.getAttribute(n) || "") : ""; }
    return { id: g("data-item"), title: g("data-item-title"),
             category: g("data-item-category"), guide: g("data-guide-title") };
  }

  function anchorUrl(a) {
    var href = attr(a, "href");
    if (href) return href;
    return a && a.href ? String(a.href) : "";
  }

  function trackAnchorEl(a) {
    if (!a) return null;
    var href = anchorUrl(a);
    if (!href || href.charAt(0) === "#" || /^(mailto|tel):/i.test(href)) return null;
    var vendor = attr(a, "data-vendor");
    var label = attr(a, "data-vendor-label");
    if (!vendor) {
      var det = detectVendor(a && a.href ? a.href : href);
      vendor = det.key; label = det.label;
    }
    return track({
      itemId: attr(a, "data-item") || pageInfo().id || "-",
      itemTitle: attr(a, "data-item-title") || pageInfo().title,
      store: attr(a, "data-store"),
      vendor: vendor,
      vendorLabel: label,
      kind: attr(a, "data-kind") || "link",
      linkKind: attr(a, "data-link-kind"),
      guide: guideTitle(),
      url: a && a.href ? a.href : href
    });
  }

  function bindPage() {
    if (bindPage.done) return;
    bindPage.done = true;
    w.document.addEventListener("click", function (e) {
      var t = e && e.target;
      if (!t || !t.closest) return;
      var a = t.closest(AUTO_SELECTOR);
      if (a) trackAnchorEl(a);
    }, true);
  }

  function autoBind() {
    var b = w.document && w.document.body;
    if (b && b.hasAttribute && b.hasAttribute("data-kitty-page")) {
      bindPage();
      /* 상품 상세는 페이지 자체가 상품 1건 → 열릴 때 조회 이벤트 1회 */
      var p = pageInfo();
      if (p.id) gaItemPageView(p);
    }
  }

  w.KITTY_TRACK = {
    key: KEY,
    read: readAll,
    write: writeAll,
    clear: clear,
    track: track,
    bindPage: bindPage,
    trackAnchor: trackAnchorEl,
    summary: summary,
    seed: seed,
    detectVendor: detectVendor,
    vendorForStore: vendorForStore,
    ymd: ymd
  };
  w.KITTY_GA = {
    events: GA_EVENT,
    ready: hasGtag,
    send: sendEvent,
    storeClick: gaStoreClick,
    itemView: gaItemView,
    itemPageView: gaItemPageView,
    filterChange: gaFilterChange,
    linkKindOf: linkKindOf
  };
  if (typeof w.trackClick !== "function") w.trackClick = track;

  if (w.document) {
    if (w.document.readyState === "loading") w.document.addEventListener("DOMContentLoaded", autoBind);
    else autoBind();
  }
})(window);
