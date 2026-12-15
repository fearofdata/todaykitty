/* ============================================================================
   오늘의키티 · '키티와 나의 궁합' 계산 모듈 (chemi.html 전용)
   ----------------------------------------------------------------------------
   서버 호출 없이 브라우저에서 계산합니다. 비용 0원, 외부 라이브러리 없음.
   · 만세력: 양/음력 변환, 60갑자 연·월·일·시주, 오행(목화토금수)
   · 절기: 12절(소한~대설) 입절 시각(KST) 표를 쓰고, 월주는 절입 기준으로 바꿉니다
   · 케미: 사용자 원국과 키티 원국(병오)의 오행·지지 관계로 점수와 유형을 계산

   데이터 블록(CHEMI-DATA)은 tools/build_chemi.py 가 tools/chemi_data.json 에서
   채웁니다. 직접 고치지 말고 `python3 tools/build_chemi.py` 를 다시 돌리세요.
   표 원본: lunar-javascript 1.6.12 (6tail). 이 파일로 옮겨 적은 뒤
   양력·음력 전 날짜(1919~2030) 변환과 24절기 입절 시각을 원본과 대조했습니다.
   KASI 24절기 입춘 2024-02-04 17:27 / 2025-02-03 23:10 / 2026-02-04 05:02 KST 일치.

   검증(2026-12-15)
   · 1974-11-01 → 갑인 · 갑술 · 병오 (키티 공식 프로필)
   · 양력·음력 전 날짜(1919~2030) 변환 대조, 사주 표본 4,000건 대조 — 모두 일치
   ========================================================================== */
(function (root) {
  "use strict";

  /* ==== CHEMI-DATA:START (tools/build_chemi.py 생성) ==== */
  /* 원본: lunar-javascript 1.6.12 (lunar.js, 6tail) — 음력·24절기 표를 이 파일로 옮겨 적고 KST(+9h)로 보정
     검증: KASI 24절기 입춘 2024-02-04 17:27 / 2025-02-03 23:10 / 2026-02-04 05:02 KST 일치
     범위: 음력 1919~2030 · 절기 1919~2030 (4144자) */
  var DATA = {"lunarY0":1919,"lny0":"1919-02-01","lunar":[37623,37600,84320,92517,54432,55936,87732,22208,76512,42466,37600,51910,108864,119968,54581,46496,22208,69075,75200,102839,103072,108864,110934,92832,44352,84852,19360,75168,107874,86688,92839,55616,92832,42677,39744,84832,35571,42336,86856,119456,54592,89414,87712,38592,87492,84704,42176,124099,111264,46759,44352,77216,39845,38304,84384,108964,107680,109224,92800,93504,76630,76640,37728,86756,84320,91370,54432,55936,89734,87744,76512,38373,37600,51552,59715,119968,54952,46464,87744,77221,75200,103104,111268,108864,111776,60066,44352,87911,19360,75168,103781,86688,92480,95556,88736,43945,38720,84832,41718,42336,86624,62116,54592,88736,46754,38592,85446,84416,107712,120005,109152,46400],"termY0":1919,"termPack":"06drwrox2qxl0y5tynnyxcyw1yk6y15xgfwze06nhwrlx2pxl0y5wynryxhyw3yk5y12xgcwzd05tawrmx2pxl0y5vynpyxeyw0yk3y11xgbwzd062twrpx2sxl0y5vynpyxfyw4yk5y13xgcwze06cqwrmx2oxkyy5synoyxgyw6yk9y16xgdwzd06miwrkx2mxkxy5tynoyxfyw7ykay16xgdwzc05s5wrkx2nxkyy5wynqyxhyw6yk9y17xgfwze0626wrkx2mxkuy5qynmyxcyw2yk8y19xgjwzj06bxwrlx2kxksy5nynkyxdyw5ykay1axgiwzh06ljwrlx2lxkuy5oynmyxfyw8ykay18xggwzf05rawrnx2nxkvy5pynjyx9yw1yk7y17xggwzh060rwrox2qxkwy5qynjyxayw1yk7y19xgjwzj06akwrlx2lxkuy5qynkyxcyw3yk8y1axgjwzi06k9wrkx2kxkty5pynlyxcyw4yk7y17xggwzg05pnwrmx2mxkvy5synnyxfyw6yk7y17xgfwzg05zgwrox2mxkuy5nyniyxbyw4yk8y19xgiwzi0692wrnx2lxksy5myniyxcyw6ykcy1cxgiwzf06inwrix2kxkuy5qynmyxfyw9ykey1bxgjwzf05okwrix2ixkty5qynkyxbyw3ykay1cxgkwzj05y7wrkx2jxkry5mynkyxcyw6ykby1dxgnwzm0684wrix2gxkny5kynjyxeyw9ykfy1fxgnwzl06i0wrkx2gxkny5hyngyxcyw7ykey1dxglwzj05ngwrmx2kxkry5lynhyxcyw7ykey1exgmwzk05xewrnx2kxkry5jyneyx7yw2ykcy1gxgpwzo0677wrlx2jxkoy5iyneyx8yw4ykcy1fxgpwzm06grwrkx2hxkqy5mynjyxdyw7ykdy1dxgmwzl05mmwrlx2jxkqy5lyngyxayw2yk9y1bxglwzm05w4wrox2lxkqy5iyngyxayw5ykby1exgmwzl065uwrkx2ixkoy5jyngyxdyw9ykgy1gxgnwzk06fowrix2gxkny5jyngyxbyw7ykfy1fxgnwzj05l5wrix2gxkpy5lyniyxdyw7ykfy1hxgpwzl05v3wrix2exkly5hyneyxayw6ykfy1ixgswzq064uwrjx2exkiy5cyncyx9yw7ykhy1ixgrwzn06eawrjx2exkky5fyneyxdywaykjy1ixgqwzm05k2wrkx2gxkny5fyncyx7yw4ykey1hxgrwzo05tlwrmx2ixkmy5fynbyx6yw4ykfy1jxguwzp063cwrix2dxkky5fyndyxbyw8ykiy1kxgtwzq06d6wrix2cxkjy5fyneyxayw6ykfy1hxgqwzo05imwrlx2fxkly5fynfyxbyw8ykgy1ixgqwzo05sgwrlx2gxkjy5dynbyx9yw8ykiy1kxgtwzq062awrkx2fxkiy5cyn9yx8yw8ykky1mxgswzn06buwrhx2dxkky5fyneyxcywbykly1oxgtwzo05hvwrfx2dxkjy5fyndyx9yw5ykhy1mxgvwzs05rnwrix2cxkhy5bynayx8yw7ykhy1nxgxwzu061ewrix29xkey59ynayxcywbykny1oxgwwzt06bawrjx2bxkey59yn9yx8yw8ykjy1nxgtwzq05gqwrkx2fxkiy5byn8yx7yw8ykjy1nxgwwzr05qiwrkx2dxkhy5ayn8yx5yw6ykjy1pxgywzv060cwrjx2bxkfy58yn7yx5yw6ykjy1nxgwwzs069qwrhx2bxkfy5bynbyxbyw9ykky1nxgvwzr05fhwrix2cxkgy5byn9yx9yw6ykhy1mxguwzs05p2wrkx2cxkgy58yn6yx7yw7ykky1oxgwwzr05ylwrgx2axkdy58yn9yxaywdykqy1txgywzr068iwrex28xkdy58yn9yx9yw9ykny1rxgxwzs05e1wrfx29xkdy58yn9yx8ywaykmy1sxh1wzu05nwwrgx27xkay55yn6yx7ywaykoy1uxh3wzz05xuwrhx27xk8y51yn3yx5ywaykoy1txh1wzv0679wrix29xkay54yn5yx8ywbykqy1uxh1wzu05d3wrix2bxkey56yn4yx4yw6ykmy1sxh2wzx05mvwrkx2bxkdy56yn2yx2yw5ykky1txh3wzy05wkwrgx28xkay55yn6yx8ywaykpy1uxh3wzx066hwrgx27xkby55yn8yx8yw9ykky1qxgzwzv05c1wrix2axkcy56yn6yx7yw9ykmy1rxgywzv05lrwrix2axkay53yn4yx7ywbykqy1uxh2wzw05vnwrhx27xk9y53yn3yx5ywbykqy1vxh1wzu0655wrex26xk9y55yn6yx8ywdyksy1xxh3wzu05azwrdx24xkay55yn5yx7yw9ykpy1wxh4wzz05kswrgx24xk6y51yn1yx5yw9ykpy1wxh6x0005udwrfx22xk2y4yyn1yx8yweykvy20xh6wzy0644wrfx24xk4y4zyn1yx6ywbyksy1xxh4wzx059mwrhx27xk8y50ymzyx2yw9ykqy1xxh7wzz05j9wrhx25xk6y4yymzyx2ywaykry21xhax0205t4wrgx24xk5y4yymzyx3yw8ykqy1yxh7x00062lwrfx24xk5y50yn1yx6ywbykry1xxh6wzz0589wrgx26xk6y51yn1yx5ywaykqy1wxh6x0005i0wrjx27xk6y4yymzyx2yw9ykry1yxh7wzz05rmwrfx23xk4y4yyn0yx7ywfykxy22xh9wzy061jwrdx22xk4y50yn3yx7ywdykty21xh8wzz057cwrex22xk4y4zyn2yx4ywbykty20xhax0205h6wrfx20xk0y4uymyyx5yweykwy24xhcx0605r5wrgx21xjzy4symwyx4ywdykwy22xhax01060pwrfx23xk1y4uymxyx3ywdykwy23xhax01056dwrgx23xk4y4xymxyx1yw9ykuy23xhcx0405g8wrgx24xk2y4vymwywzyw7yksy22xhdx0405pswrdx20xjzy4uymyyx4ywcykwy25xhcx0405zjwrdx20xjzy4vyn0yx5ywdykty20xhax020553wrgx22xk1y4vymxyx3ywaykuy20xh9x0305enwrgx22xjzy4rymuyx2yweykyy26xhex0405ogwrex20xjzy4rymvyx3ywdykyy26xhdx0205y1wrbx1zxjzy4tymxyx3ywdykyy27xhex03053qwrcx1yxjyy4tymwyx2ywcykxy26xhgx0805dlwrfx1yxjxy4pymtyx1ywbykwy25xhhx0705n7wrex1xxjuy4nymsyx3ywfyl1y29xhgx0605wwwrex1zxjxy4qymuyx3yweykyy27xhex05052mwrfx22xjzy4symtyx0yw9ykwy27xhfx0705ccwrfx1zxjxy4oymsyx0ywbykzy2bxhjx0905m9wrdx1yxjvy4qymtyx2ywdykzy27xhgx0605vwwrex1yxjwy4qymvyx2yweykyy26xhfx05051kwrex1zxjwy4qymuyx2ywdykzy27xhgx0705bdwrgx1zxjxy4oymsyx1ywdykzy29xhhx0605l3wrbx1wxjty4oymryx3ywgyl4y2dxhix0605uuwr9x1uxjty4pymvyx4ywgyl2y2bxhjx07050nwrcx1vxjty4oymtyx1ywdykzy2axhkx0a05aewrdx1txjoy4iymoyx0ywfyl3y2exhnx0d05k5wrex1txjpy4iymnyx1ywgyl4y2dxhkx0905tpwrex1wxjry4kymoywyywdyl2y2dxhkx0904z9wrdx1xxjuy4kymnywxywbyl0y2dxhnx0d058zwrfx1xxjty4lymnywxywaykyy2cxhnx0c05imwrcx1uxjpy4kympywzyweyl1y2dxhmx0b05s7wrcx1uxjqy4lymsyx2ywfyl1y2axhjx0a04xuwrfx1xxjsy4mymqyx0yweyl0y2axhjx09057iwrex1vxjqy4hymmywzywgyl6y2gxhox0a"};
  /* ==== CHEMI-DATA:END ==== */

  /* ---------- 기본 표 ---------------------------------------------------- */
  var STEM = "갑을병정무기경신임계";
  var BRANCH = "자축인묘진사오미신유술해";
  var STEM_H = "甲乙丙丁戊己庚辛壬癸";
  var BRANCH_H = "子丑寅卯辰巳午未申酉戌亥";
  var OH = ["목", "화", "토", "금", "수"];
  var OH_H = ["木", "火", "土", "金", "水"];
  var STEM_OH = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4];
  /* 자축인묘진사오미신유술해 → 수 토 목 목 토 화 화 토 금 금 토 수 */
  var BRANCH_OH = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4];
  /* 천간 색 — 갑을 푸른 · 병정 붉은 · 무기 황금 · 경신 하얀 · 임계 검은 */
  var STEM_COLOR = ["푸른", "푸른", "붉은", "붉은", "황금", "황금", "하얀", "하얀", "검은", "검은"];
  /* 지지 동물 — 자 쥐 · 축 소 · 인 호랑이 · 묘 토끼 · 진 용 · 사 뱀 · 오 말 · 미 양 · 신 원숭이 · 유 닭 · 술 개 · 해 돼지 */
  var BRANCH_ANIMAL = ["쥐", "소", "호랑이", "토끼", "용", "뱀", "말", "양", "원숭이", "닭", "개", "돼지"];
  /* 오행 표시색 — 목 청록 · 화 로즈 · 토 황금 · 금 실버 · 수 남청 (막대·게이지용) */
  var OH_HEX = ["#4F8B72", "#E6004C", "#C08A1E", "#98A0AC", "#3F6C8E"];
  /* 12절: 소한 입춘 경칩 청명 입하 망종 소서 입추 백로 한로 입동 대설 */
  var TERM_NAMES = ["소한", "입춘", "경칩", "청명", "입하", "망종", "소서", "입추", "백로", "한로", "입동", "대설"];
  /* 12절이 여는 월지: 축 인 묘 진 사 오 미 신 유 술 해 자 */
  var TERM_BRANCH = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0];

  /* ---------- 날짜 기초 -------------------------------------------------- */
  /* 그레고리력 → 율리우스적일(정수). 일주 계산 기준. */
  function jdn(y, m, d) {
    var a = Math.floor((14 - m) / 12), yy = y + 4800 - a, mm = m + 12 * a - 3;
    return d + Math.floor((153 * mm + 2) / 5) + 365 * yy + Math.floor(yy / 4)
      - Math.floor(yy / 100) + Math.floor(yy / 400) - 32045;
  }
  function fromJdn(n) {
    var a = n + 32044, b = Math.floor((4 * a + 3) / 146097), c = a - Math.floor(146097 * b / 4);
    var d = Math.floor((4 * c + 3) / 1461), e = c - Math.floor(1461 * d / 4), f = Math.floor((5 * e + 2) / 153);
    return { d: e - Math.floor((153 * f + 2) / 5) + 1, m: f + 3 - 12 * Math.floor(f / 10), y: 100 * b + d - 4800 + Math.floor(f / 10) };
  }
  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  /* 벽시계 시각(한국 기준)을 분 단위 스탬프로. 기기 시간대와 무관하게 Date.UTC 로 계산한다. */
  function stamp(y, m, d, h, mi) { return Math.floor(Date.UTC(y, m - 1, d, h || 0, mi || 0) / 60000); }
  function nowKst() {
    var t = new Date(Date.now() + 9 * 3600 * 1000);
    return { y: t.getUTCFullYear(), m: t.getUTCMonth() + 1, d: t.getUTCDate(), h: t.getUTCHours(), mi: t.getUTCMinutes(), w: t.getUTCDay() };
  }

  /* ---------- 음력 표 ---------------------------------------------------- */
  /* 한 해 = (월 길이 12비트 << 5) | (윤달 길이 1비트 << 4) | 윤달 번호(0=없음) */
  function lunarYear(y) {
    var i = y - DATA.lunarY0;
    if (i < 0 || i >= DATA.lunar.length) return null;
    var p = DATA.lunar[i], leap = p & 15, lb = (p >> 4) & 1, months = [];
    for (var k = 0; k < 12; k++) months.push((p >> (5 + 11 - k)) & 1 ? 30 : 29);
    return { months: months, leap: leap, leapDays: leap ? (lb ? 30 : 29) : 0 };
  }
  function daysInLunarYear(y) {
    var L = lunarYear(y);
    if (!L) return 0;
    var n = L.leapDays;
    for (var i = 0; i < 12; i++) n += L.months[i];
    return n;
  }
  var lnyCache = {};
  /* 음력 연도 y 의 정월 초하루 = 율리우스적일 */
  function lnyJdn(y) {
    if (lnyCache[y] != null) return lnyCache[y];
    if (y === DATA.lunarY0) {
      var p = DATA.lny0.split("-").map(Number);
      lnyCache[y] = jdn(p[0], p[1], p[2]);
      return lnyCache[y];
    }
    var v = lnyJdn(y - 1) + daysInLunarYear(y - 1);
    lnyCache[y] = v;
    return v;
  }
  function lunarMonths(y) {
    /* 실제 순서대로 (윤달 포함) — {m, leap, days, startJdn} */
    var L = lunarYear(y), out = [], cur = lnyJdn(y);
    for (var m = 1; m <= 12; m++) {
      out.push({ m: m, leap: false, days: L.months[m - 1], start: cur });
      cur += L.months[m - 1];
      if (L.leap === m) { out.push({ m: m, leap: true, days: L.leapDays, start: cur }); cur += L.leapDays; }
    }
    return out;
  }
  function solarToLunar(y, m, d) {
    var j = jdn(y, m, d), ly = DATA.lunarY0;
    while (ly + 1 - DATA.lunarY0 < DATA.lunar.length && lnyJdn(ly + 1) <= j) ly++;
    while (ly > DATA.lunarY0 && lnyJdn(ly) > j) ly--;
    var list = lunarMonths(ly);
    for (var i = 0; i < list.length; i++) {
      if (j < list[i].start + list[i].days) {
        return { y: ly, m: list[i].m, d: j - list[i].start + 1, leap: list[i].leap };
      }
    }
    return null;
  }
  function lunarToSolar(y, m, d, leap) {
    var L = lunarYear(y);
    if (!L || m < 1 || m > 12 || d < 1 || d > 30) return null;
    if (leap && L.leap !== m) return null;
    var list = lunarMonths(y), pick = null;
    for (var i = 0; i < list.length; i++) {
      if (list[i].m === m && list[i].leap === !!leap) { pick = list[i]; break; }
    }
    if (!pick || d > pick.days) return null;
    var o = fromJdn(pick.start + d - 1);
    return { y: o.y, m: o.m, d: o.d };
  }
  function lunarLeapMonth(y) {
    var L = lunarYear(y);
    return L ? L.leap : 0;
  }

  /* ---------- 12절 입절 시각 (KST) -------------------------------------- */
  /* 연도별 37자: 소한이 그 해 1월 1일에서 몇 분 뒤인지(4자) + 이후 11개 간격(3자씩) base36 */
  var termCache = {};
  function b36(s) { return parseInt(s, 36); }
  function termsOfYear(y) {
    if (termCache[y]) return termCache[y];
    var i = y - DATA.termY0, n = 37;
    if (i < 0 || (i + 1) * n > DATA.termPack.length) return null;
    var pack = DATA.termPack.substr(i * n, n);
    var base = stamp(y, 1, 1, 0, 0), cur = base + b36(pack.substr(0, 4)), out = [cur];
    for (var k = 0; k < 11; k++) {
      cur += b36(pack.substr(4 + k * 3, 3));
      out.push(cur);
    }
    termCache[y] = out;
    return out;
  }
  /* 해당 시각이 속한 '절'의 월지와 월간을 찾는다 */
  function monthPillar(st, yearStem) {
    var i, terms = termsOfYear(currentSolarYear(st)), idx = -1;
    if (terms) { for (i = 11; i >= 0; i--) { if (st >= terms[i]) { idx = i; break; } } }
    if (idx < 0) idx = 11; /* 1월 1~4일: 전해 대설이 연 자월 */
    var branch = TERM_BRANCH[idx];
    var stem = (yearStem * 2 + 2 + ((idx + 11) % 12)) % 10;
    return { stem: stem, branch: branch, term: TERM_NAMES[idx], idx: idx };
  }
  function currentSolarYear(st) { return new Date(st * 60000).getUTCFullYear(); }

  /* ---------- 사주(8자) -------------------------------------------------- */
  function pil(stem, branch) {
    var colorName = STEM_COLOR[stem], animal = BRANCH_ANIMAL[branch];
    var text = STEM.charAt(stem) + BRANCH.charAt(branch);
    var textH = STEM_H.charAt(stem) + BRANCH_H.charAt(branch);
    return {
      stem: stem, branch: branch,
      stemH: STEM_H.charAt(stem), branchH: BRANCH_H.charAt(branch),
      text: text, textH: textH,
      ganji: text + "(" + textH + ")",
      color: colorName, colorHex: OH_HEX[STEM_OH[stem]],
      animal: animal,
      name: colorName + " " + animal,              /* 황금 원숭이 */
      label: text + "(" + textH + ") · " + colorName + " " + animal   /* 무신(戊申) · 황금 원숭이 */
    };
  }
  /* hasTime=false 면 시주 없이 3주로 계산한다. 시각은 한국 기준 벽시계. */
  function eightChar(y, m, d, h, mi, hasTime) {
    if (!(y > 1900 && y < 2100)) return null;
    var st = stamp(y, m, d, h || 0, mi || 0);
    var ipe = termsOfYear(y) ? termsOfYear(y)[1] : null;
    if (ipe == null) return null;
    var yy = st < ipe ? y - 1 : y;                 /* 연주는 입춘 기준 */
    var yi = ((yy - 4) % 60 + 60) % 60;
    var yearP = pil(yi % 10, yi % 12);
    var mp = monthPillar(st, yi % 10);
    var monthP = pil(mp.stem, mp.branch);
    var jd = jdn(y, m, d);
    var lateJa = hasTime && (h * 60 + mi) >= 23 * 60 + 30;   /* 23:30 넘으면 다음 날 일주 */
    if (lateJa) jd += 1;
    var di = ((jd + 49) % 60 + 60) % 60;
    var dayP = pil(di % 10, di % 12);
    var hourP = null;
    if (hasTime) {
      var hb = Math.floor((h * 60 + mi + 30) / 120) % 12;    /* 자시 23:30~01:29 */
      hourP = pil(((di % 5) * 2 + hb) % 10, hb);
    }
    var counts = [0, 0, 0, 0, 0];
    [yearP, monthP, dayP, hourP].forEach(function (p) {
      if (!p) return;
      counts[STEM_OH[p.stem]]++;
      counts[BRANCH_OH[p.branch]]++;
    });
    return {
      year: yearP, month: monthP, day: dayP, hour: hourP,
      solarYear: yy, term: mp.term, hasTime: !!hasTime,
      counts: counts,
      dayMaster: { oh: STEM_OH[dayP.stem], idx: dayP.stem }
    };
  }

  /* ---------- 오행 ------------------------------------------------------- */
  function ohangSummary(counts) {
    var total = 0, zeros = [], min = 99, i;
    for (i = 0; i < 5; i++) { total += counts[i]; if (counts[i] === 0) zeros.push(i); if (counts[i] < min) min = counts[i]; }
    var lacking = zeros.length ? zeros : [counts.indexOf(min)];
    /* 같은 값이면 수 → 금 → 목 → 화 → 토 순으로 먼저 (키티 원국이 비어 있는 순서) */
    var order = [4, 3, 0, 1, 2];
    lacking.sort(function (a, b) { return order.indexOf(a) - order.indexOf(b); });
    return { total: total, zeros: zeros, lacking: lacking, min: min };
  }
  /* 오행 밸런스 — 막대 비율과 강한 기운·비어 있는 기운을 함께 돌려준다 */
  function balanceOf(counts) {
    var max = 0, i, strong = [], weak = [], total = 0;
    for (i = 0; i < 5; i++) { total += counts[i]; if (counts[i] > max) max = counts[i]; }
    for (i = 0; i < 5; i++) if (counts[i] === max && max > 0) strong.push(i);
    var lack = ohangSummary(counts);
    weak = lack.zeros.length ? lack.zeros : [counts.indexOf(lack.min)];
    return {
      counts: counts, max: max || 1, total: total,
      strong: strong, weak: weak,
      strongNames: strong.map(function (k) { return OH[k]; }),
      weakNames: weak.map(function (k) { return OH[k]; }),
      pct: function (i) { return Math.round(counts[i] / (max || 1) * 100); }
    };
  }

  /* ---------- 키티 원국 -------------------------------------------------- */
  /* 헬로키티 공식 프로필: 1974년 11월 1일생, 출생 시간 미상 → 3주로 본다. */
  var KITTY = { y: 1974, m: 11, d: 1, dayText: "병오" };
  var kittyCache = null;
  function kittyChart() {
    if (kittyCache) return kittyCache;
    kittyCache = eightChar(KITTY.y, KITTY.m, KITTY.d, 0, 0, false);
    kittyCache.lunar = solarToLunar(KITTY.y, KITTY.m, KITTY.d);
    return kittyCache;
  }

  /* ---------- 키티의 오늘 ------------------------------------------------ */
  /* 일진의 천간 오행별 문구. 지지가 키티 일지(오)와 맺는 관계는 따로 한 줄 덧붙인다. */
  var DAY_TEXT = {
    0: { /* 목 */ tone: "새로 시작하는 날", color: "리프 그린 · 크림 화이트", keys: ["#새시작", "#다이어리", "#산책"],
      lines: ["하고 싶던 걸 하나 꺼내기 좋은 날이에요. 큰 결심보다 작은 시작 하나면 충분해요.",
              "책상 위에 새 노트를 펴 두는 것만으로도 기분이 금방 올라가요."] },
    1: { /* 화 */ tone: "기운이 활짝 피는 날", color: "애플 레드 · 크림 화이트", keys: ["#홈카페", "#무드등", "#포근함"],
      lines: ["원래 밝은 기운이 오늘 더 또렷해지는 날이에요. 사람을 만나거나 사진을 남기기 좋아요.",
              "다만 저녁에는 불빛을 낮추고 따뜻한 차로 마무리하면 기분이 오래가요."] },
    2: { /* 토 */ tone: "정리와 수납이 잘 되는 날", color: "버터 옐로 · 코코아", keys: ["#정리", "#수납", "#포근함"],
      lines: ["손이 잘 따라주는 날이라 서랍 하나 정리하기 딱 좋아요. 미뤄 둔 집안일이 술술 풀려요.",
              "간식은 조금만, 물은 자주 마시면 하루가 가볍게 지나가요."] },
    3: { /* 금 */ tone: "결정이 또렷해지는 날", color: "실버 · 화이트", keys: ["#정리", "#계획", "#취향"],
      lines: ["사고가 또렷해서 고르고 정하기 좋은 날이에요. 사고 싶던 물건도 오늘은 기준이 분명해져요.",
              "대신 마음은 조금 딱딱해지기 쉬우니, 좋아하는 노래를 틀어 두면 좋아요."] },
    4: { /* 수 */ tone: "차분하게 가라앉는 날", color: "아이스 블루 · 실버", keys: ["#휴식", "#독서", "#물한잔"],
      lines: ["차분한 물 기운이 도는 날이에요. 바쁘게 움직이기보다 잠깐 앉아 쉬어가기 좋아요.",
              "따뜻한 물 한 잔과 정리된 책상이면 기분이 금방 살아나요."] }
  };
  /* 오늘 지지가 키티의 오(午)와 맺는 관계 — 겁주지 않고 행동 팁으로 쓴다. */
  var DAY_LINK = {
    7: "오늘 지지는 미(未), 키티의 오(午)와 손을 잡는 날이라 마무리가 잘 풀려요.",
    2: "오늘 지지 인(寅)이 키티의 오(午)와 불 기운을 같이 키우는 날이라 텐션이 조금 올라가요.",
    10: "오늘 지지 술(戌)이 키티의 오(午)와 불 기운을 같이 키우는 날이에요.",
    0: "오늘 지지 자(子)는 키티의 오(午)와 부딪히는 쪽이라 일정은 하나씩만 잡는 게 좋아요.",
    6: "오늘 지지도 오(午)라 같은 생각이 반복되기 쉬워요. 한 번 더 확인하면 좋아요.",
    1: "오늘 지지 축(丑)은 키티의 오(午)와 살짝 어긋나는 날이라 말은 천천히 꺼내면 좋아요."
  };
  function todayInfo(opt) {
    /* 표시용 일진은 '그 날짜'의 일주를 쓴다 — 자정에 정확히 바뀌도록 12시 기준으로 계산.
       (23:30~24:00 은 만세력에서 다음 날 일주가 되지만, 날짜 라벨과 맞추기 위해 낮 12시로 본다) */
    var t0 = (opt && opt.now) || nowKst();
    var t = { y: t0.y, m: t0.m, d: t0.d, w: t0.w, h: 12, mi: 0 };
    var ec = eightChar(t.y, t.m, t.d, t.h, t.mi, true);
    if (!ec) return null;
    var g = ec.day, stemOh = STEM_OH[g.stem], text = DAY_TEXT[stemOh];
    var v = (jdn(t.y, t.m, t.d) % 2);   /* 하루 걸러 문구가 바뀐다 */
    var week = "일월화수목금토".charAt(t.w);
    return {
      date: t, iso: t.y + "-" + pad2(t.m) + "-" + pad2(t.d), week: week,
      ganji: g.ganji, ganjiText: g.text, ganjiH: g.textH,
      stemOh: stemOh, stemOhName: OH[stemOh],
      branch: g.branch, link: DAY_LINK[g.branch] || "",
      tone: text.tone, color: text.color, keys: text.keys,
      line: text.lines[v],
      line2: text.lines[(v + 1) % 2],
      summary: text.tone + " · " + OH[stemOh] + " 기운이 도는 " + t.m + "월 " + t.d + "일"
    };
  }

  /* ---------- 나와의 케미 ------------------------------------------------ */
  /* 일간 오행이 키티 일간(병·화)과 맺는 관계 */
  var DAY_MASTER_REL = {
    0: { d: 14, key: "목생화", line: "당신의 목 기운이 키티의 불을 살려주는 자리" },
    1: { d: 12, key: "비화", line: "같은 불 기운끼리 톤이 잘 맞는 자리" },
    2: { d: 9, key: "화생토", line: "키티의 불이 당신의 토로 흘러가는 자리" },
    3: { d: 8, key: "화극금", line: "키티의 불이 당신의 쇠를 다듬는 자리" },
    4: { d: 6, key: "수극화", line: "당신의 물 기운이 키티의 불을 식히는 자리" }
  };
  /* 사용자 일지가 키티 일지(오)와 맺는 관계 */
  var DAY_BRANCH_REL = {
    7: { d: 12, key: "육합", line: "일지가 미(未)로 오(午)와 육합" },
    2: { d: 9, key: "반합", line: "일지가 인(寅)으로 오(午)와 반합" },
    10: { d: 9, key: "반합", line: "일지가 술(戌)으로 오(午)와 반합" },
    0: { d: -14, key: "충", line: "일지가 자(子)로 오(午)와 충" },
    6: { d: -5, key: "자형", line: "일지가 오(午)로 같은 자리" },
    1: { d: -6, key: "원진", line: "일지가 축(丑)으로 오(午)와 어긋남" }
  };
  /* 띠(연지) 관계 */
  var YEAR_BRANCH_REL = {
    6: { d: 6, key: "삼합", line: "띠가 오(午)로 삼합" },
    10: { d: 6, key: "삼합", line: "띠가 술(戌)로 삼합" },
    11: { d: 6, key: "육합", line: "띠가 해(亥)로 육합" },
    8: { d: -6, key: "충", line: "띠가 신(申)으로 충" },
    5: { d: -4, key: "형", line: "띠가 사(巳)로 형" }
  };
  /* 키티 원국이 비어 있는 수·금을 사용자가 채워 주는지 */
  function coverBonus(counts) {
    var b = 0, why = [];
    if (counts[4] > 0) { b += 6; why.push("수"); }
    if (counts[3] > 0) { b += 5; why.push("금"); }
    return { bonus: b, why: why };
  }
  var TYPES = [
    { min: 90, name: "한 시간이 금방 가는, 애플 파이 티타임", tag: "말이 잘 통하는 다정한 조합",
      point: ["키티의 밝은 불 기운과 당신의 기운이 서로를 살려주는 자리예요.",
              "같이 있으면 말수가 늘고, 사소한 이야기도 오래 기억에 남아요."],
      good: ["당신이 중심을 잡아주면 키티의 아이디어가 현실이 돼요.",
             "취향이 비슷해서 같이 고르는 일이 즐거워요."],
      care: ["텐션 차이가 큰 날엔 서로 답답할 수 있어요.",
             "중요한 이야기는 하루 여유를 두고 가볍게 꺼내 보세요."] },
    { min: 85, name: "리본을 나눠 매는 사이", tag: "서로 챙기는 게 자연스러운 조합",
      point: ["키티의 따뜻한 기운이 당신의 하루를 부드럽게 감싸주는 자리예요.",
              "작은 선물이나 메모가 유난히 잘 통해요."],
      good: ["당신의 차분함이 키티의 속도를 편하게 만들어 줘요.",
             "같이 계획을 세우면 실제로 끝까지 가는 편이에요."],
      care: ["서로 챙기다 보면 할 말을 미룰 때가 있어요.",
             "고마운 건 그때 바로 말해 주는 게 좋아요."] },
    { min: 78, name: "단골 홈카페 손님", tag: "편하게 오래 곁에 두는 조합",
      point: ["키티의 불 기운과 당신의 기운이 무난하게 이어지는 자리예요.",
              "특별한 이벤트보다 매일의 루틴이 잘 맞아요."],
      good: ["같은 시간에 같은 걸 좋아하는 편이라 약속이 편해요.",
             "당신이 준비한 자리에 키티가 잘 어울려 줘요."],
      care: ["익숙해지면 표현이 줄어들 수 있어요.",
             "가끔은 먼저 안부를 건네면 관계가 훨씬 부드러워져요."] },
    { min: 70, name: "쿠키 굽는 오후", tag: "천천히 알아갈수록 좋은 조합",
      point: ["서로 다른 기운이 섞여서 처음엔 속도를 맞추는 시간이 필요해요.",
              "대신 한 번 맞으면 오래 가는 편이에요."],
      good: ["당신의 생활 패턴이 키티에게 안정을 줘요.",
             "서로 다른 취향이 오히려 이야깃거리가 돼요."],
      care: ["말의 속도가 다를 수 있으니 결론을 서두르지 마세요.",
             "기분이 상했을 때는 그날 안에 가볍게 풀어 두는 게 좋아요."] },
    { min: 62, name: "천천히 익어가는 사이", tag: "알아갈 시간이 필요한 조합",
      point: ["키티의 불 기운과 당신의 기운이 방향이 조금 달라요.",
              "그래서 서로의 생활 방식을 이해하는 데 시간이 걸려요."],
      good: ["당신이 가진 기준이 키티에게 좋은 균형이 돼요.",
             "무리하지 않고 한 걸음씩 가까워지는 편이에요."],
      care: ["약속 시간이나 연락 속도는 미리 정해 두면 편해요.",
             "서운한 건 쌓아 두지 말고 그 자리에서 짧게 말해 주세요."] },
    { min: 0, name: "서로의 속도를 배우는 중", tag: "다르기에 더 알아볼 수 있는 조합",
      point: ["키티의 기운과 당신의 기운이 서로 다른 쪽을 향하고 있어요.",
              "그래서 같은 일을 봐도 느끼는 지점이 달라요."],
      good: ["당신이 보는 각도가 키티에게 새로운 시야가 돼요.",
             "서로의 방식이 다르다는 걸 알면 훨씬 편해져요."],
      care: ["같이 결정할 일은 기준을 하나씩 맞춰 보세요.",
             "감정이 올라온 날은 결론을 미루는 게 좋아요."] }
  ];
  function typeOf(score) {
    for (var i = 0; i < TYPES.length; i++) if (score >= TYPES[i].min) return TYPES[i];
    return TYPES[TYPES.length - 1];
  }
  /* ---------- 오늘의 케미 (방문자 + 키티 + 오늘 일진) ---------------------
     고정 궁합(원국 관계)에 오늘 일진을 더해 점수·관계명·한 줄 조언·럭키템이 매일 바뀐다.
     · 기본 궁합 base  : 일간 오행 관계 + 일지·연지 관계 + 비어 있는 수·금 보완
     · 오늘의 결 daily : 오늘 일진과 키티(오)·방문자 일지가 맺는 관계
     · 점수 = base + daily (-9 ~ +9), 42~97 사이로 자른다
  ------------------------------------------------------------------------ */
  /* 오늘 기운이 오행별로 만드는 관계명 — 오늘의 일진 천간 오행 × 케미 온도(up/mid/down) */
  var DAILY_NAME = {
    0: { /* 목 */
      up: { tag: "시작하기 좋은 기운이 도는 하루", names: ["새 노트 펼치는 날", "첫 장을 넘기는 오후"] },
      mid: { tag: "차분하게 정돈되는 하루", names: ["리본 정리하는 오후", "책장 정리하는 날"] },
      down: { tag: "속도를 조금 늦추는 하루", names: ["책갈피 접힌 페이지", "미뤄 둔 페이지"] }
    },
    1: { /* 화 */
      up: { tag: "말이 술술 풀리는 하루", names: ["애플 파이 티타임", "따뜻한 오븐 앞"] },
      mid: { tag: "무난하게 편안한 하루", names: ["홍차 한 잔 나누는 오후", "컵 두 개 놓인 식탁"] },
      down: { tag: "조금 담백하게 가는 하루", names: ["설탕 줄인 쿠키", "불 낮춘 오후"] }
    },
    2: { /* 토 */
      up: { tag: "손발이 잘 맞는 하루", names: ["쿠키 반죽처럼 뭉치는 날", "밀대 밀며 맞춰가는 날"] },
      mid: { tag: "집 안 일이 잘 풀리는 하루", names: ["식탁 정리하는 오후", "서랍 맞추는 오후"] },
      down: { tag: "살짝 엉키는 하루", names: ["밀가루 묻은 손", "반죽이 질척한 날"] }
    },
    3: { /* 금 */
      up: { tag: "약속이 또렷해지는 하루", names: ["리본 매듭 단단한 날", "약속이 또렷한 오후"] },
      mid: { tag: "취향이 맞아가는 하루", names: ["소품 진열하는 오후", "진열장 맞추는 날"] },
      down: { tag: "말이 조금 날카로운 하루", names: ["삐뚤어진 매듭", "말이 날 선 오후"] }
    },
    4: { /* 수 */
      up: { tag: "마음이 잔잔하게 통하는 하루", names: ["비 오는 날의 피아노", "빗소리 맞춰 걷는 날"] },
      mid: { tag: "조용히 곁에 있는 하루", names: ["창가에 앉은 오후", "조용한 곁자리"] },
      down: { tag: "감정이 가라앉는 하루", names: ["젖은 우산 접는 날", "안개 낀 오후"] }
    }
  };
  /* 오늘 기운을 받아 주는 오행 — 화가 강한 날은 물, 목은 쇠 … */
  var BALANCE = { 0: 3, 1: 4, 2: 0, 3: 1, 4: 2 };
  /* 오늘 일진 지지와 키티 일지(오)의 관계 */
  function branchLink(a, b) {
    /* a, b: 지지 인덱스. 육합·삼합·충·형·해·원진만 본다 */
    var key = a + "-" + b;
    var PAIRS = {
      "7-6": 4, "6-7": 4,          /* 오미 육합 */
      "2-6": 3, "6-2": 3,          /* 인오 반합 */
      "10-6": 3, "6-10": 3,        /* 오술 반합 */
      "0-6": -5, "6-0": -5,        /* 자오 충 */
      "6-6": -2,                   /* 오오 자형 */
      "1-6": -2, "6-1": -2         /* 축오 원진 */
    };
    return PAIRS[key] || 0;
  }
  var STEM_REL = { same: 2, gives: 3, takes: 1, over: 0, beaten: -3 };
  /* today 오행 → user 오행 관계: gives(오늘이 나를 생) / takes(내가 오늘을 생) / over(내가 오늘을 극) / beaten(오늘이 나를 극) */
  function stemRelation(todayOh, mineOh) {
    var gens = { 0: 1, 1: 2, 2: 3, 3: 4, 4: 0 };   /* 목생화 화생토 토생금 금생수 수생목 */
    var beats = { 0: 2, 1: 3, 2: 4, 3: 0, 4: 1 };  /* 목극토 화극금 토극수 금극목 수극화 */
    if (todayOh === mineOh) return "same";
    if (gens[todayOh] === mineOh) return "gives";
    if (gens[mineOh] === todayOh) return "takes";
    if (beats[todayOh] === mineOh) return "beaten";
    return "over";
  }
  function adviceOf(delta, today, kittyLink, userLink) {
    var line;
    if (delta >= 5) line = "오늘은 먼저 말을 걸어 보세요. 키티가 반겨 줄 기운이에요.";
    else if (delta >= 1) line = "짧은 안부 한 줄이면 충분한 날이에요.";
    else if (delta >= -2) line = "무리하지 말고 편하게 곁에 있어 주세요.";
    else if (delta >= -5) line = "오늘은 연락을 조금 짧게, 대신 다정하게.";
    else line = "오늘은 한 템포 쉬어가세요. 내일 기운이 더 잘 맞아요.";
    if ((kittyLink < 0 || userLink < 0) && delta <= 2) {
      line += " 약속은 가볍게 잡아 두면 편해요.";
    }
    return line;
  }

  /* user: eightChar() 결과, today: todayInfo() 결과 */
  function chemi(user, today) {
    if (!user) return null;
    var kitty = kittyChart();
    var rel = DAY_MASTER_REL[user.dayMaster.oh];
    var bRel = DAY_BRANCH_REL[user.day.branch] || { d: 0, key: "", line: "" };
    var yRel = YEAR_BRANCH_REL[user.year.branch] || { d: 0, key: "", line: "" };
    var cover = coverBonus(user.counts);
    var base = 58 + rel.d + bRel.d + yRel.d + cover.bonus;
    var baseScore = Math.max(42, Math.min(97, Math.round(base)));

    /* --- 오늘의 결 --- */
    var tStem = today ? today.stemOh : 1;
    var tBranch = today ? today.branch : 6;
    var kittyLink = branchLink(tBranch, 6);                    /* 오늘 지지 ↔ 키티 오(午) */
    var userLink = branchLink(tBranch, user.day.branch);        /* 오늘 지지 ↔ 내 일지 */
    var sUser = stemRelation(tStem, user.dayMaster.oh);         /* 오늘 천간 ↔ 내 일간 */
    var sKitty = stemRelation(tStem, 1);                        /* 오늘 천간 ↔ 키티 병(丙)화 */
    var delta = kittyLink + userLink + STEM_REL[sUser] + STEM_REL[sKitty];
    if (delta > 9) delta = 9;
    if (delta < -9) delta = -9;
    var score = Math.max(42, Math.min(97, Math.round(baseScore + delta)));
    var band = delta >= 4 ? "up" : (delta <= -4 ? "down" : "mid");
    var dailySet = (DAILY_NAME[tStem] || DAILY_NAME[1])[band];
    /* 같은 날에도 사람마다 다른 이름이 나오도록 내 일지의 홀짝으로 두 시안 중 하나를 고른다 */
    var dailyName = { name: dailySet.names[user.day.branch % 2], tag: dailySet.tag };
    var t = typeOf(baseScore);   /* 잘 맞는 점·조심할 점 문구는 기본 궁합에서 가져온다 */

    /* --- 오늘 채울 오행: 오늘 기운을 받아 주는 오행 + 내 원국의 빈 기운 --- */
    var lack = ohangSummary(user.counts).lacking;
    var fill = [BALANCE[tStem]];
    for (var i = 0; i < lack.length && fill.length < 2; i++) {
      if (fill.indexOf(lack[i]) === -1) fill.push(lack[i]);
    }
    return {
      score: score, baseScore: baseScore, delta: delta, band: band,
      type: { name: dailyName.name, tag: dailyName.tag, good: t.good, care: t.care, baseName: t.name },
      kittyDay: kitty.day.text, userDay: user.day.text,
      rel: rel, branchRel: bRel, yearRel: yRel, cover: cover,
      todayGanji: today ? today.ganjiText : "",
      kittyLink: kittyLink, userLink: userLink, stemRel: sUser,
      advice: adviceOf(delta, today, kittyLink, userLink),
      fill: fill, fillNames: fill.map(function (i) { return OH[i]; }),
      lacking: lack, lackingNames: lack.map(function (i) { return OH[i]; }),
      lines: {
        point: t.point.slice(), good: t.good.slice(), care: t.care.slice()
      },
      subject: user.dayMaster.oh === 1 ? "같은 불" : "다른 결",
      meta: [rel.key, bRel.key, yRel.key].filter(Boolean).join(" · ")
    };
  }

  /* ---------- 럭키템 매칭 ------------------------------------------------- */
  /* 부족 오행별로 잘 맞는 물건의 결. 상품의 이름·태그·카테고리에서 찾는다. */
  var OHANG_KEYS = {
    0: { label: "목", keys: ["다이어리", "문구", "노트", "스티커", "플래너", "데스크", "패브릭", "가방", "파우치", "책", "미니북", "그린"],
         line: "새걸음과 기록의 기운 — 종이와 천 결" },
    1: { label: "화", keys: ["무드등", "조명", "캔들", "레드", "로즈", "핑크", "뷰티", "립", "네일", "향수", "화장", "쿠션"],
         line: "온기와 표정의 기운 — 불빛과 붉은 결" },
    2: { label: "토", keys: ["식기", "머그", "접시", "그릇", "수납", "정리", "인형", "피규어", "오브제", "화병", "쿠션", "이불", "방석"],
         line: "중심을 잡아 주는 기운 — 그릇과 수납의 결" },
    3: { label: "금", keys: ["키링", "케이스", "그립톡", "무선", "충전", "키보드", "마우스", "이어폰", "메탈", "시계", "안경", "거울", "디지털"],
         line: "정리와 기준의 기운 — 금속과 기기의 결" },
    4: { label: "수", keys: ["텀블러", "보틀", "물병", "워터", "목욕", "샤워", "비누", "욕실", "컵", "잔", "우산"],
         line: "쉼과 흐름의 기운 — 물과 유리의 결" }
  };
  function itemText(it) {
    return [it.title || "", it.subtitle || "", it.category || "", (it.tags || []).join(" "), it.store || ""].join(" ").toLowerCase();
  }
  function isOnSale(it, todayIso) {
    if (it.expired === true) return false;
    var d = it.dday || {};
    if (d.type === "until" && d.to && todayIso && d.to < todayIso) return false;
    return true;
  }
  function affiliateOf(it) {
    var a = it.affiliate_links || {};
    for (var k in a) if (a[k]) return { key: k, url: a[k] };
    return null;
  }
  function priceNumber(it) {
    var m = String(it.price || "").replace(/,/g, "").match(/(\d{3,7})/);
    return m ? Number(m[1]) : 0;
  }
  /* 부족 오행 키워드에 맞는 제휴 상품을 고른다. seed 로 매일 조금씩 돌려 보여 준다. */
  function pickItems(items, ohangIdx, n, seed, todayIso) {
    var confs = [], keys = [], labels = [], lines = [];
    (ohangIdx && ohangIdx.length ? ohangIdx : [2]).forEach(function (i) {
      var c = OHANG_KEYS[i];
      if (!c) return;
      confs.push(c); labels.push(c.label); lines.push(c.line);
      keys = keys.concat(c.keys);
    });
    keys = keys.filter(function (k, i) { return keys.indexOf(k) === i; });
    var scored = [];
    (items || []).forEach(function (it) {
      if (!it || !it.id) return;
      if (!affiliateOf(it) || !it.image) return;
      if (!isOnSale(it, todayIso)) return;
      var title = String(it.title || "").toLowerCase();
      var tags = (it.tags || []).join(" ").toLowerCase();
      var cat = String(it.category || "").toLowerCase();
      var w = 0, hitList = [];
      keys.forEach(function (k) {
        var kk = k.toLowerCase();
        if (title.indexOf(kk) > -1) { w += 4; hitList.push(k); }
        else if (tags.indexOf(kk) > -1) { w += 2; hitList.push(k); }
        else if (cat.indexOf(kk) > -1) { w += 1; hitList.push(k); }
      });
      if (w < 2) return;   /* 이름·태그에서 걸린 것만 럭키템으로 쓴다 */
      var p = priceNumber(it), pf = (p >= 5000 && p <= 50000) ? 2 : (p > 0 && p <= 80000 ? 1 : 0);
      scored.push({ it: it, score: w + pf, hits: hitList, price: p });
    });
    scored.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      var da = String(a.it.date || ""), dbb = String(b.it.date || "");
      if (da !== dbb) return da < dbb ? 1 : -1;
      return String(a.it.id) < String(b.it.id) ? -1 : 1;
    });
    /* 상위 후보 안에서 날짜(seed)로 시작 위치를 돌려 매일 다른 상품이 보이게 한다 */
    var top = scored.slice(0, Math.max(n * 3, n));
    var start = top.length ? Math.abs(seed) % Math.min(top.length, 9) : 0;
    var out = [];
    for (var k = 0; k < top.length && out.length < n; k++) {
      out.push(top[(k + start) % top.length]);
    }
    return { conf: { label: labels.join("·"), keys: keys, line: lines[0] || "" }, items: out, pool: scored.length };
  }
  function linkFor(it) {
    var aff = affiliateOf(it);
    return {
      url: aff ? aff.url : (it.link || ""),
      kind: aff ? "direct_affiliate" : "channel_direct",
      vendor: aff ? aff.key : "todaykitty",
      affiliate: !!aff
    };
  }
  function vendorLabel(it) {
    var aff = affiliateOf(it);
    var labels = { ohou: "오늘의집", naver: "네이버", coupang: "쿠팡", klook: "클룩", kyobo: "교보문고", gmarket: "G마켓", linkprice: "링크프라이스", ably: "에이블리" };
    return (aff && labels[aff.key]) || it.store || "판매처";
  }

  /* ---------- 오늘의 내 운세 ------------------------------------------------
     내 원국(일주·부족 오행)과 오늘 일진을 겹쳐 네 칸으로 나눠 쓴다 (2026-12-15 보강).
     · 총운        : 오늘 천간 오행이 내 일간과 맺는 관계(생·극·비화) + 오늘의 온도
     · 일·집중     : 같은 관계를 일과 집중 쪽으로 옮긴 문장
     · 관계·기분   : 오늘 지지가 내 일지와 맺는 관계(합·충·형·해)
     · 오늘의 한 팁 : 내 원국에서 비어 있는 오행을 오늘 채우는 방법 + 하루 마무리
     날짜와 내 일주를 섞은 seed 로 문장을 골라, 같은 날에도 사람마다,
     같은 사람이라도 날마다 다른 글이 나온다.
     겁주지 않고 오늘 할 수 있는 일로만 쓴다. 상품 추천은 넣지 않는다. */
  var FORT_SUM = {
    gives: ["오늘 {t} 기운이 내 {m} 일간을 살려 주는 날이에요.",
            "내 {m을} 키워 주는 {t} 기운이 도는 날입니다.",
            "오늘 {t}의 기운이 내 {m} 쪽으로 흘러 들어와요."],
    takes: ["오늘은 내 {m} 기운이 밖으로 나가는 날이에요.",
            "내 {m을} 나눠 쓰는 날이라 오후가 조금 처져요.",
            "오늘 {t} 기운이 내 {m을} 쓰게 하는 날입니다."],
    over: ["오늘은 내가 흐름을 쥐는 날이에요.",
           "내 {m} 기운이 {t을} 눌러 주는 날입니다.",
           "내 {m} 기운이 앞에 서는 날이에요."],
    beaten: ["오늘은 {t} 기운이 조금 세게 들어오는 날이에요.",
             "평소보다 몸과 마음이 무겁게 느껴질 수 있어요.",
             "오늘은 새 일보다 마무리에 어울리는 하루예요."],
    same: ["오늘은 같은 {m} 기운이 겹치는 날이에요.",
           "내 {m} 기운이 두 배로 올라오는 날입니다.",
           "오늘은 내 결이 그대로 보이는 날이에요."]
  };
  /* 오늘의 온도(점수 밴드) — 총운 둘째 문장 */
  var FORT_FLOW = {
    up: ["하나를 골라 끝까지 밀면 결과가 남습니다.",
         "오전에 중요한 약속을 두면 잘 풀려요.",
         "한 걸음 더 나가도 괜찮습니다."],
    mid: ["하던 일을 그대로 이어 가면 됩니다.",
          "새로 벌이기보다 다지는 쪽이 잘 맞아요.",
          "차분하게 정리되는 편이에요."],
    down: ["속도는 늦추고 큰 결정은 내일로 미뤄 두세요.",
           "무리하지 않으면 금방 지나갑니다.",
           "잠깐 자리를 비우면 흐름이 바뀝니다."]
  };
  /* 일·집중 — 오늘 천간과 내 일간의 관계별 */
  var FORT_WORK = {
    gives: ["집중이 잘 붙으니 머리 쓰는 일을 오전에 끝내 두세요.",
            "미뤄 둔 보고나 메일 하나를 오늘 정리하면 좋아요.",
            "문서·정리처럼 손이 가는 일이 술술 풀립니다."],
    takes: ["한 번에 한 가지씩만 처리하는 게 좋아요.",
            "오후 두 시쯤 짧게 쉬면 저녁까지 집중이 버팁니다.",
            "중요한 일은 오전에 몰아 하고 나머지는 내일로."],
    over: ["미뤄 둔 선택 하나를 오늘 정리해 두세요.",
           "우선순위가 또렷해져 결정이 빨라집니다.",
           "방향을 잡는 역할이 잘 어울리는 날이에요."],
    beaten: ["일은 하나만 골라 가볍게 끝내는 게 좋아요.",
             "집중이 흔들리면 자리를 바꾸거나 물 한 잔 마셔 보세요.",
             "새 일보다 하던 일을 마무리하는 쪽이 잘 맞아요."],
    same: ["오늘 할 일을 하나만 정해 두세요.",
           "혼자 집중하는 한 시간이 하루를 바꿉니다.",
           "하고 싶은 일이 많아도 하나만 끝내는 쪽이 좋아요."]
  };
  /* 관계·기분 — 오늘 지지와 내 일지의 관계별 */
  var FORT_HEART = {
    hap: ["연락 한 줄이 잘 통하는 날이라 안부를 보내 보세요.",
          "사람 만나는 자리에서 말이 부드럽게 풀립니다.",
          "고마웠던 일을 한 번 말해 보세요. 오래 남아요."],
    clash: ["일정이 겹치기 쉬우니 약속은 하나만 잡으세요.",
            "말이 엇갈릴 수 있으니 한 번 더 확인해 주세요.",
            "급한 연락은 짧게, 답장은 천천히 해도 괜찮아요."],
    friction: ["말은 한 박자 쉬고 꺼내면 부드럽게 풀려요.",
               "서두르면 말이 날카로워지니 조금만 천천히.",
               "기분이 상했어도 그날 안에 짧게 풀어 두세요."],
    same: ["같은 생각이 반복되기 쉬우니 확인 한 번이면 충분해요.",
           "남과 비교하기보다 내 속도대로 가는 게 좋아요.",
           "혼자 있는 시간이 충전이 되는 날이에요."],
    plain: ["무난하게 흐르는 날이라 편한 사람에게 먼저 인사해요.",
            "기분이 잔잔해서 곁에 있는 사람도 편안해요.",
            "작은 칭찬 한마디가 관계를 부드럽게 만듭니다."]
  };
  /* 오늘의 온도와 지지 관계가 서로 어긋날 때를 메우는 관계·기분 문장 */
  var FORT_TONE = {
    up: ["먼저 말을 걸어 보기 좋은 날이에요.",
         "미뤄 둔 연락 하나를 오늘 보내 보세요.",
         "약속을 잡으면 잘 풀리는 날입니다."],
    down: ["약속은 하나만, 나머지는 내일로 미뤄 두세요.",
           "연락은 짧게, 대신 다정하게 해 보세요.",
           "한 박자 쉬어 가는 편이 좋아요."]
  };
  /* 부족 오행을 오늘 채우는 방법 (목 0 · 화 1 · 토 2 · 금 3 · 수 4) */
  var FORT_CLOSE = {
    0: ["창가 자리에서 잠깐 쉬어 가세요.", "초록 화분 곁에서 숨을 골라요.", "산책길 나무를 한 번 올려다봐요."],
    1: ["따뜻한 조명 아래서 마무리해요.", "붉은 소품 하나로 기분을 올려요.", "햇빛 드는 자리에서 쉬어 가세요."],
    2: ["서랍 하나 정리로 하루를 닫아요.", "식탁을 한 번 닦으면 마음이 놓여요.", "따뜻한 밥 한 끼로 중심을 잡아요."],
    3: ["가방 정리하면 머리가 맑아져요.", "서류 하나 정리로 하루를 닫아요.", "단단한 소품을 곁에 두고 일해요."],
    4: ["물 한 잔과 짧은 산책이 잘 맞아요.", "따뜻한 물로 손을 씻고 시작해요.", "저녁엔 미지근한 차로 마무리해요."]
  };
  /* 오늘의 온도별 마무리 한마디 — 오늘의 한 팁 둘째 문장 */
  var FORT_TIP = {
    up: ["기운이 좋은 날일수록 저녁엔 한 번 쉬어 가세요.",
         "좋은 흐름은 무리하지 않을 때 오래갑니다.",
         "어깨를 한 번 펴고 크게 숨을 쉬어 보세요."],
    mid: ["자세 한 번 펴고 어깨를 돌리면 오후가 가벼워져요.",
          "눈을 잠깐 감고 숨을 고르면 집중이 돌아옵니다.",
          "저녁엔 좋아하는 노래 한 곡으로 마무리해 보세요."],
    down: ["오늘은 일찍 불을 끄고 푹 쉬는 게 가장 좋은 보충이에요.",
           "잠들기 전 화면을 조금만 줄여 보세요.",
           "내일 할 일은 메모만 남기고 오늘은 접어 두세요."]
  };
  /* 지지 두 글자의 관계: 육합·삼합(반합)·충·형·해·원진 */
  function pairKey(a, b) { return a < b ? a + "-" + b : b + "-" + a; }
  var HAP_PAIRS = {}, CLASH_PAIRS = {}, HYUNG_PAIRS = {}, HAE_PAIRS = {};
  (function () {
    var i, j;
    [[0, 1], [2, 11], [3, 10], [4, 9], [5, 8], [6, 7]].forEach(function (p) { HAP_PAIRS[pairKey(p[0], p[1])] = 1; });
    /* 삼합국 안의 두 글자는 반합으로 본다 */
    [[8, 0, 4], [11, 3, 7], [2, 6, 10], [5, 9, 1]].forEach(function (set) {
      for (i = 0; i < set.length; i++) for (j = i + 1; j < set.length; j++) HAP_PAIRS[pairKey(set[i], set[j])] = 1;
    });
    [[0, 6], [1, 7], [2, 8], [3, 9], [4, 10], [5, 11]].forEach(function (p) { CLASH_PAIRS[pairKey(p[0], p[1])] = 1; });
    [[0, 3], [2, 5], [5, 8], [1, 10], [7, 10], [1, 7]].forEach(function (p) { HYUNG_PAIRS[pairKey(p[0], p[1])] = 1; });
    [[0, 7], [1, 6], [2, 9], [3, 8], [4, 11], [5, 10]].forEach(function (p) { HAE_PAIRS[pairKey(p[0], p[1])] = 1; });
  }());
  function branchKind(a, b) {
    if (a === b) return "same";
    var k = pairKey(a, b);
    if (HAP_PAIRS[k]) return "hap";
    if (CLASH_PAIRS[k]) return "clash";
    if (HYUNG_PAIRS[k] || HAE_PAIRS[k]) return "friction";
    return "plain";
  }
  /* 오행 이름 뒤 조사 — 목·금은 받침이 있어 이/을, 화·토·수는 가/를 */
  function josaEl(oh, kind) {
    var jong = (oh === "목" || oh === "금");
    return oh + (kind === "i" ? (jong ? "이" : "가") : (jong ? "을" : "를"));
  }
  function pickOne(list, seed) {
    if (!list || !list.length) return "";
    return list[Math.abs(seed) % list.length];
  }
  /* user: eightChar() 결과 · today: todayInfo() 결과 · ch: chemi() 결과 */
  function myFortune(user, today, ch) {
    if (!user) return null;
    var t = today || todayInfo();
    var mine = OH[user.dayMaster.oh];
    var tOh = t ? OH[t.stemOh] : "";
    var relation = t ? stemRelation(t.stemOh, user.dayMaster.oh) : "same";
    var kind = t ? branchKind(t.branch, user.day.branch) : "plain";
    var dayIso = t ? t.iso : "";
    var dayNo = dayIso ? jdn(t.date.y, t.date.m, t.date.d) : 0;
    /* 날마다 · 사람마다 다른 문장이 나오도록 날짜와 내 일주를 함께 섞는다 */
    var seed = dayNo * 7 + (user.day.stem + 1) * 13 + (user.day.branch + 1) * 5;
    var missing = (ch && ch.lacking && ch.lacking.length) ? ch.lacking : ohangSummary(user.counts).lacking;
    var fill = missing[0];
    var band = (ch && ch.band) || "mid";
    function pick(list, step) {
      return pickOne(list, seed + step * 11)
        .replace(/\{m을\}/g, josaEl(mine, "eul"))
        .replace(/\{m이\}/g, josaEl(mine, "i"))
        .replace(/\{t을\}/g, josaEl(tOh, "eul"))
        .replace(/\{t이\}/g, josaEl(tOh, "i"))
        .replace(/\{t\}/g, tOh).replace(/\{m\}/g, mine);
    }
    /* 합·무난한 날은 오늘 온도(점수 밴드)를 먼저 따르고, 부딪히는 날은 그 문장을 둔다 */
    var heart = FORT_HEART[kind];
    if (kind === "hap" || kind === "plain") {
      if (band === "down") heart = FORT_TONE.down;
      else if (band === "up") heart = FORT_TONE.up;
    }
    var sections = [
      { k: "총운", text: pick(FORT_SUM[relation], 1) + " " + pick(FORT_FLOW[band], 2) },
      { k: "일·집중", text: pick(FORT_WORK[relation], 3) },
      { k: "관계·기분", text: pick(heart, 4) },
      { k: "오늘의 한 팁", text: pick(FORT_CLOSE[fill], 5) + " " + pick(FORT_TIP[band], 6) }
    ];
    return {
      sections: sections,
      lines: sections.map(function (s) { return s.text; }),
      relation: relation, branchKind: kind, fillOh: fill, band: band,
      meta: "내 일주 " + user.day.label + (t ? " · 오늘 " + t.ganjiText + "일" : "")
    };
  }

  root.CHEMI = {
    /* 만세력 */
    jdn: jdn, fromJdn: fromJdn, stamp: stamp, nowKst: nowKst,
    eightChar: eightChar, solarToLunar: solarToLunar, lunarToSolar: lunarToSolar,
    lunarLeapMonth: lunarLeapMonth, termsOfYear: termsOfYear,
    ohangSummary: ohangSummary, balanceOf: balanceOf, kittyChart: kittyChart,
    /* 콘텐츠 */
    todayInfo: todayInfo, chemi: chemi, myFortune: myFortune, branchKind: branchKind,
    pickItems: pickItems, linkFor: linkFor, BALANCE: BALANCE,
    vendorLabel: vendorLabel, OHANG_KEYS: OHANG_KEYS, TYPES: TYPES,
    OH: OH, OH_H: OH_H, OH_HEX: OH_HEX, STEM: STEM, BRANCH: BRANCH, STEM_H: STEM_H, BRANCH_H: BRANCH_H,
    STEM_COLOR: STEM_COLOR, BRANCH_ANIMAL: BRANCH_ANIMAL,
    version: "20261215m"
  };
}(typeof window !== "undefined" ? window : this));
