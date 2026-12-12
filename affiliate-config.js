/* ============================================================================
   오늘의키티 신상 허브 · 수익화 중앙 설정 파일 (AFFILIATE_CONFIG)
   ----------------------------------------------------------------------------
   이 파일 하나만 고치면 index.html / card-generator.html / analytics.html
   세 페이지의 제휴 링크, 판매처 목록, 문의 창구, 수익 시뮬레이션 기본값이
   모두 바뀝니다.

   판매처(채널) 공통 규칙
   · group          : "affiliate"(바로 살 수 있는 제휴몰) | "stock"(재고·예약 확인처)
   · searchTemplate : 제휴 코드가 없을 때 쓰는 기본 검색 URL (항상 동작)
   · linkTemplate   : 제휴 프로그램에서 발급받은 "링크 생성기 결과".
                      값을 넣으면 검색 URL 대신 이 링크가 자동으로 쓰입니다.
                      비워 두면 searchTemplate 로 자동 폴백합니다.
   · links          : 검색 URL이 없는 채널의 하위 링크(예: 편의점 3사 앱).
   · {keyword} 는 상품 검색어(아이템별 search_keyword · coupang_keyword · 상품명),
     {itemId} 는 아이템 id로 치환됩니다.
   · enabled:false 로 두면 그 채널 버튼 자체를 쓰지 않습니다(검색 폴백도 중지).
   · brandColor / brandInk / mark 는 방문자 화면의 판매처 뱃지 색과 글자입니다.
   ========================================================================== */
window.KITTY_CONFIG = {
  updated: "2026-12-13",

  site: {
    name: "오늘의키티",
    tagline: "오늘의 헬로키티 신상·판매처 캘린더",
    handle: "@todaykitty.kr",
    hub: "https://todaykitty.kr/",
    instagram: "https://www.instagram.com/todaykitty.kr/",
    blog: "",        // 예: "https://blog.naver.com/아이디" (네이버 블로그 주소를 넣으세요)
    bannerKeyword: "헬로키티 굿즈"
  },

  /* 광고·제휴·공구 문의 창구 -------------------------------------------------
     email 을 비워 두면 "이메일로 문의" 버튼이 숨겨지고 문의 내용 복사만 남습니다.
     공개해도 되는 연락처(전용 메일/인스타 DM)를 넣으세요. */
  contact: {
    email: "todaykitty.kr@gmail.com",   // 운영 문의 메일(사이트·privacy.html과 같은 주소)
    emailSubject: "[오늘의키티] 광고·제휴·공구 문의",
    instagram: "@todaykitty.kr",
    instagramDm: "https://ig.me/m/todaykitty.kr",
    kakaoChannel: "",       // 카카오톡 채널 링크(선택)
    googleForm: "",         // 구글폼(선택)
    responseNote: "영업일 기준 2일 내 회신 · 제품 정보·희망 일정·예산 범위"
  },

  /* 판매처 12곳 --------------------------------------------------------------
     ① 제휴 수익형 8곳 : coupang · naver · oliveyoung · musinsa · kream · 29cm · ably · kakaogift
     ② 재고·예약 확인형 4곳 : sanrio · tenbyten · daiso · cvs
     index.html 첫 화면의 판매처 안내, 상품 모달의 "어디서 살 수 있나", analytics.html
     집계가 모두 이 목록을 그대로 씁니다. 순서를 바꾸면 화면 순서도 바뀝니다. */
  stores: ["coupang", "naver", "oliveyoung", "musinsa", "kream", "29cm", "ably", "kakaogift", "ohou", "klook", "kyobo", "gmarket", "sanrio", "tenbyten", "daiso", "cvs"],

  groups: {
    affiliate: { label: "제휴 판매처" },
    stock: { label: "재고·예약 확인처" }
  },

  /* data.json의 store 이름 → 카드 썸네일·배지 색과 머리글자.
     판매처 검색 버튼이 없는 오프라인 매장도 카드에서는 자기 색을 갖게 합니다. */
  storeMarks: {
    "세븐일레븐": { color: "#00873C", ink: "#ffffff", mark: "7" },
    "스타벅스":   { color: "#006241", ink: "#ffffff", mark: "S" },
    "올리브영":   { color: "#0B7A45", ink: "#ffffff", mark: "O" },
    "무신사":     { color: "#101114", ink: "#ffffff", mark: "M" },
    "크림":       { color: "#101114", ink: "#ffffff", mark: "K" },
    "다이소":     { color: "#E4002B", ink: "#ffffff", mark: "D" },
    "CU":         { color: "#5C2D91", ink: "#ffffff", mark: "CU" },
    "GS25":       { color: "#00A5DE", ink: "#ffffff", mark: "GS" },
    "이마트24":   { color: "#FFB300", ink: "#3C2A00", mark: "24" },
    "컬리":       { color: "#5F0080", ink: "#ffffff", mark: "K" },
    "29CM":       { color: "#101114", ink: "#ffffff", mark: "29" },
    "에이블리":   { color: "#FF2E63", ink: "#ffffff", mark: "A" },
    "파파존스":   { color: "#00703C", ink: "#ffffff", mark: "P" },
    "베리시 성수 플래그십": { color: "#B4123C", ink: "#ffffff", mark: "V" },
    "용산 아이파크몰": { color: "#1F3B73", ink: "#ffffff", mark: "I" },
    "산리오 재팬": { color: "#F0558E", ink: "#ffffff", mark: "S" },
    "히키다시 스토어": { color: "#1C1C1C", ink: "#ffffff", mark: "H" },
    "X @kuroneko_shasha": { color: "#0F1419", ink: "#ffffff", mark: "X" },
    "X @soxx_i":  { color: "#0F1419", ink: "#ffffff", mark: "X" },
    "X @Aurora_5100": { color: "#0F1419", ink: "#ffffff", mark: "X" },
    "오늘의집":   { color: "#00A5AD", ink: "#ffffff", mark: "오" },
    "클룩":       { color: "#FF5722", ink: "#ffffff", mark: "클" },
    "클룩(Klook)": { color: "#FF5722", ink: "#ffffff", mark: "클" },
    "교보문고":   { color: "#1F4E9C", ink: "#ffffff", mark: "교" },
    "G마켓":      { color: "#00A651", ink: "#ffffff", mark: "G" }
  },

  affiliate: {
    /* ---------- ① 제휴 수익형 ---------- */
    coupang: {
      enabled: true,
      group: "affiliate",
      label: "쿠팡",
      partner: "쿠팡파트너스",
      note: "제휴 링크",
      commissionRate: 0.03,
      brandColor: "#e8452c",
      brandInk: "#ffffff",
      mark: "쿠",
      /* 쿠팡파트너스 링크 생성기 결과를 넣으세요.
         예: "https://www.coupang.com/np/search?q={keyword}&lptag=AF0000000" */
      linkTemplate: "",
      searchTemplate: "https://www.coupang.com/np/search?q={keyword}",
      params: {},
      disclosure: "이 페이지는 쿠팡파트너스 활동의 일환으로 일정액의 수수료를 받을 수 있습니다."
    },
    naver: {
      enabled: true,
      group: "affiliate",
      label: "네이버 쇼핑",
      partner: "네이버 쇼핑커넥트",
      note: "제휴 링크",
      commissionRate: 0.018,
      brandColor: "#03c75a",
      brandInk: "#ffffff",
      mark: "N",
      linkTemplate: "",
      searchTemplate: "https://search.shopping.naver.com/search/all?query={keyword}",
      params: {},
      disclosure: "네이버 쇼핑 커넥트 활동으로 일정액의 수수료를 받을 수 있습니다."
    },
    oliveyoung: {
      enabled: true,
      group: "affiliate",
      label: "올리브영",
      partner: "올리브영 큐레이터",
      note: "제휴 링크",
      commissionRate: 0.07,
      brandColor: "#0b7a45",
      brandInk: "#ffffff",
      mark: "O",
      linkTemplate: "",     // 큐레이터 상품 링크를 넣으세요
      searchTemplate: "https://www.oliveyoung.co.kr/store/search/getSearchMain.do?query={keyword}",
      params: {},
      disclosure: "올리브영 큐레이터 활동으로 일정액의 수수료를 받을 수 있습니다."
    },
    musinsa: {
      enabled: true,
      group: "affiliate",
      label: "무신사",
      partner: "무신사",
      note: "제휴 링크",
      commissionRate: 0.05,
      brandColor: "#101114",
      brandInk: "#ffffff",
      mark: "M",
      linkTemplate: "",
      searchTemplate: "https://www.musinsa.com/search/goods?keyword={keyword}",
      params: {},
      disclosure: "무신사 제휴 링크가 설정되면 일정액의 수수료를 받을 수 있습니다."
    },
    kream: {
      enabled: true,
      group: "affiliate",
      label: "크림(KREAM)",
      partner: "KREAM",
      note: "제휴 링크",
      commissionRate: 0.02,
      brandColor: "#101114",
      brandInk: "#ffffff",
      mark: "K",
      linkTemplate: "",
      searchTemplate: "https://kream.co.kr/search?keyword={keyword}",
      params: {},
      disclosure: "KREAM 제휴 링크가 설정되면 일정액의 수수료를 받을 수 있습니다."
    },
    "29cm": {
      enabled: true,
      group: "affiliate",
      label: "29CM",
      partner: "29CM 큐레이터",
      note: "큐레이터 링크",
      commissionRate: 0.04,
      brandColor: "#101114",
      brandInk: "#ffffff",
      mark: "29",
      linkTemplate: "",     // 29CM 큐레이터 상품 링크를 넣으세요
      searchTemplate: "https://shop.29cm.co.kr/search?keyword={keyword}",
      params: {},
      disclosure: "29CM 큐레이터 활동으로 일정액의 수수료를 받을 수 있습니다."
    },
    ably: {
      enabled: true,
      group: "affiliate",
      label: "에이블리",
      partner: "에이블리 셀렉샵",
      note: "셀렉샵 링크",
      commissionRate: 0.05,
      brandColor: "#FF3B6B",
      brandInk: "#ffffff",
      mark: "A",
      linkTemplate: "",     // 에이블리 셀렉샵 링크를 넣으세요
      searchTemplate: "https://m.a-bly.com/search?keyword={keyword}",
      params: {},
      disclosure: "에이블리 셀렉샵 활동으로 일정액의 수수료를 받을 수 있습니다."
    },
    kakaogift: {
      enabled: true,
      group: "affiliate",
      label: "카카오 선물하기",
      partner: "카카오톡 톡어필리에이트",
      note: "톡어필리에이트",
      commissionRate: 0.02,
      brandColor: "#FEE500",
      brandInk: "#3C1E1E",
      mark: "K",
      linkTemplate: "",     // 톡어필리에이트 링크를 넣으세요
      searchTemplate: "https://gift.kakao.com/search/result?query={keyword}",
      params: {},
      disclosure: "카카오톡 선물하기 어필리에이트 활동으로 일정액의 수수료를 받을 수 있습니다."
    },
    /* 오늘의집 큐레이터 (2026-12-13 연동) — 이웃 큐레이터 3%(기본 1% + 이벤트 2%) */
    ohou: {
      enabled: true,
      group: "affiliate",
      label: "오늘의집",
      partner: "오늘의집 큐레이터",
      note: "제휴 링크",
      commissionRate: 0.03,
      brandColor: "#00A5AD",
      brandInk: "#ffffff",
      mark: "오",
      linkTemplate: "",     // 상품별 큐레이터 링크는 data.json affiliate_links.ohou 에 넣습니다
      searchTemplate: "https://ohou.se/productions/feed?query={keyword}",
      params: {},
      disclosure: "오늘의집 큐레이터 활동으로 구매 시 일정액의 수수료를 받을 수 있습니다."
    },
    /* 링크프라이스(사이트 코드 A100711753) — 클룩·교보문고·G마켓 딥링크 */
    klook: {
      enabled: true,
      group: "affiliate",
      label: "클룩",
      partner: "링크프라이스 · 클룩",
      note: "제휴 링크",
      commissionRate: 0.105,
      brandColor: "#FF5722",
      brandInk: "#ffffff",
      mark: "클",
      linkTemplate: "",
      searchTemplate: "https://www.klook.com/ko/search/result/?query={keyword}",
      params: {},
      disclosure: "링크프라이스 제휴 활동으로 예약·구매 시 일정액의 수수료를 받을 수 있습니다."
    },
    kyobo: {
      enabled: true,
      group: "affiliate",
      label: "교보문고",
      partner: "링크프라이스 · 교보문고",
      note: "제휴 링크",
      commissionRate: 0.035,
      brandColor: "#1F4E9C",
      brandInk: "#ffffff",
      mark: "교",
      linkTemplate: "",
      searchTemplate: "https://search.kyobobook.co.kr/search?keyword={keyword}",
      params: {},
      disclosure: "링크프라이스 제휴 활동으로 구매 시 일정액의 수수료를 받을 수 있습니다."
    },
    gmarket: {
      enabled: true,
      group: "affiliate",
      label: "G마켓",
      partner: "링크프라이스 · G마켓",
      note: "제휴 링크",
      commissionRate: 0.006,
      brandColor: "#00A651",
      brandInk: "#ffffff",
      mark: "G",
      linkTemplate: "",
      searchTemplate: "https://browse.gmarket.co.kr/search?keyword={keyword}",
      params: {},
      disclosure: "링크프라이스 제휴 활동으로 구매 시 일정액의 수수료를 받을 수 있습니다."
    },

    /* ---------- ② 재고·예약 확인형 ---------- */
    sanrio: {
      enabled: true,
      group: "stock",
      label: "산리오 코리아",
      partner: "산리오 코리아",
      note: "공식 안내",
      commissionRate: 0,
      brandColor: "#E6004C",
      brandInk: "#ffffff",
      mark: "S",
      linkTemplate: "",
      searchTemplate: "http://sanriokorea.co.kr/",
      params: {},
      disclosure: "산리오 코리아 공식 캐릭터·브랜드 안내 페이지입니다(판매 사이트 아님)."
    },
    tenbyten: {
      enabled: true,
      group: "stock",
      label: "텐바이텐",
      partner: "10x10",
      note: "검색",
      commissionRate: 0,
      brandColor: "#FF4A2A",
      brandInk: "#ffffff",
      mark: "10",
      linkTemplate: "",
      searchTemplate: "https://www.10x10.co.kr/search/renewal/index.asp?rect={keyword}",
      params: {},
      disclosure: "텐바이텐은 자체 제휴 프로그램이 없어 일반 검색 링크로 연결됩니다."
    },
    daiso: {
      enabled: true,
      group: "stock",
      label: "다이소",
      partner: "다이소몰",
      note: "매장 재고찾기",
      commissionRate: 0,
      brandColor: "#E4002B",
      brandInk: "#ffffff",
      mark: "D",
      linkTemplate: "",
      searchTemplate: "https://www.daisomall.co.kr/ds/dst/SCR_DST_0015?searchTerm={keyword}",
      params: {},
      disclosure: "다이소몰 매장 재고찾기입니다. 1,500원대 상품은 매장 방문이 유리합니다."
    },
    cvs: {
      enabled: true,
      group: "stock",
      label: "편의점 앱",
      partner: "세븐일레븐·GS25·CU",
      note: "재고찾기 3사",
      commissionRate: 0,
      brandColor: "#3B4A6B",
      brandInk: "#ffffff",
      mark: "CV",
      linkTemplate: "",
      searchTemplate: "",
      params: {},
      links: [
        { label: "세븐일레븐 재고찾기", url: "https://www.7-eleven.co.kr/" },
        { label: "GS25 우리동네GS", url: "https://www.gs25.com/" },
        { label: "CU 포켓CU", url: "https://cu.bgfretail.com/" }
      ],
      disclosure: "편의점 3사 앱에서 상품명으로 검색하면 주변 매장 재고를 확인할 수 있습니다."
    }
  },

  /* analytics.html 수익 시뮬레이션 기본 가정값 --------------------------------
     실제 정산은 각 프로그램 리포트 기준입니다. 아래 값은 "가정"이며 화면에서 수정하면
     이 브라우저(localStorage["kitty_revenue_model"])에 저장됩니다. */
  revenue: {
    coupang:     { label: "쿠팡(파트너스)",  commissionRate: 0.03,  avgOrderValue: 32000, conversionRate: 0.035 },
    naver:       { label: "네이버 쇼핑",     commissionRate: 0.018, avgOrderValue: 35000, conversionRate: 0.03 },
    oliveyoung:  { label: "올리브영",        commissionRate: 0.07,  avgOrderValue: 28000, conversionRate: 0.05 },
    musinsa:     { label: "무신사",          commissionRate: 0.05,  avgOrderValue: 68000, conversionRate: 0.03 },
    kream:       { label: "크림(KREAM)",     commissionRate: 0.02,  avgOrderValue: 120000, conversionRate: 0.025 },
    "29cm":      { label: "29CM",           commissionRate: 0.04,  avgOrderValue: 45000, conversionRate: 0.035 },
    ably:        { label: "에이블리",        commissionRate: 0.05,  avgOrderValue: 26000, conversionRate: 0.045 },
    kakaogift:   { label: "카카오 선물하기", commissionRate: 0.02,  avgOrderValue: 30000, conversionRate: 0.04 },
    ohou:        { label: "오늘의집(큐레이터)", commissionRate: 0.03, avgOrderValue: 32000, conversionRate: 0.035 },
    klook:       { label: "클룩",            commissionRate: 0.105, avgOrderValue: 65000, conversionRate: 0.02 },
    kyobo:       { label: "교보문고",        commissionRate: 0.035, avgOrderValue: 18000, conversionRate: 0.03 },
    gmarket:     { label: "G마켓",           commissionRate: 0.006, avgOrderValue: 30000, conversionRate: 0.03 },
    sanrio:      { label: "산리오 코리아",   commissionRate: 0,     avgOrderValue: 0,     conversionRate: 0 },
    tenbyten:    { label: "텐바이텐",        commissionRate: 0,     avgOrderValue: 0,     conversionRate: 0 },
    daiso:       { label: "다이소",          commissionRate: 0,     avgOrderValue: 5000,  conversionRate: 0.06 },
    cvs:         { label: "편의점 앱",       commissionRate: 0,     avgOrderValue: 8000,  conversionRate: 0.05 },
    seveneleven: { label: "세븐일레븐",      commissionRate: 0,     avgOrderValue: 25000, conversionRate: 0.05 },
    starbucks:   { label: "스타벅스",        commissionRate: 0,     avgOrderValue: 45000, conversionRate: 0.04 },
    cu:          { label: "CU",              commissionRate: 0,     avgOrderValue: 8000,  conversionRate: 0.05 },
    official:    { label: "원문·공식",       commissionRate: 0,     avgOrderValue: 0,     conversionRate: 0 },
    instagram:   { label: "인스타그램",      commissionRate: 0,     avgOrderValue: 0,     conversionRate: 0 },
    contact:     { label: "문의·제휴",       commissionRate: 0,     avgOrderValue: 0,     conversionRate: 0 }
  }
};
