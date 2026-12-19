# 🎀 오늘의키티 · 헬로키티 신상·판매처 캘린더 (+ 3단계 생성기 · 클릭·수익 현황)

`오늘의키티` (@todaykitty.kr) — 헬로키티·산리오 신상을 D-Day와 판매처별로 정리하고,
같은 아이템으로 인스타 카드뉴스 5장 + 캡션 + 블로그 원고를 뽑아내는 정적 사이트입니다.
빌드 도구 없이 **바닐라 HTML/CSS/JS**만 씁니다. 폴더째로 올리면 그게 사이트입니다.

배포 주소: <https://todaykitty.kr/>

---

## 1. 폴더 구성

| 파일 | 역할 |
|---|---|
| `index.html` | **방문자용** 신상 허브 + **신상 캘린더**. 검색·카테고리 필터·D-Day·판매 방식·품목별 가격표·재고 조회 안내·해시 모달, 판매처별 클릭 트래킹, **광고·제휴·공구 문의** 창구 |
| `card-generator.html` | **관리자 전용(비공개 URL)** 3단계 생성기. 발매 전(D-N)·발매 당일(D-Day)·발매 후(D+N)로 카드 문구가 바뀌고, 인스타 캡션·댓글/DM 문구·블로그 SEO 원고를 원클릭 복사 |
| `card.html` | `card-generator.html`과 동일한 사본 (예전 링크 호환용 — 둘을 같이 갱신) |
| ~~`analytics.html`~~ | **삭제됨(2026-12-12)** — 클릭·수익 집계와 제휴 직링크 커버리지는 피클 미니앱 `📸 오늘의키티 발행 대기실`의 **[현황판]** 탭으로 옮겼습니다. 공개 웹에는 올리지 않습니다 |
| `data.json` | 원본 데이터(아이템 8건). **여기만 고치면** 허브·생성기 둘 다 바뀝니다 |
| `affiliate-config.js` | **수익화 중앙 설정** — 제휴 링크·수수료 가정값·문의 연락처·브랜드/핸들 |
| `kitty-track.js` | 클릭 트래킹 공통 모듈 (`localStorage` + `window.trackClick` 훅) |
| `collect_news.py` | 뉴스·X·쇼핑 자동 수집 → `collected/<날짜>.json` 후보 큐 (+ `--apply`로 `data.json` 병합, `daily/` 초안) |
| `render_cards.py` | 아이템 1건 → `assets/cards/<날짜>/1~5.jpg` (1080×1350 JPEG) 서버 렌더 · 팩(`items[]`)이 있으면 표지+N장+마무리(N+2장) · `--verify`로 규격 검사 |
| `tools/render_saved_cards.py` | **저장형 일정·마감 카드뉴스**(표지 + 본문 4장 + `저장해 두기 / 날짜만 한눈에` 요약) → `assets/cards/<날짜>/<팩 id>/1~6.png` (1080×1350 PNG) + `caption.txt`·`meta.json`·`preview.html` · `data.json` 팩트 토큰 자동 검증 |
| `publish_instagram.py` | 카드 5장 → 인스타그램 캐러셀 발행 (기본 dry-run, `--live`로 실제 발행) |
| `assets/cards/<날짜>/` | 날짜별 카드 JPEG·`caption.txt`·`meta.json`·발행 미리보기/로그 |
| `INSTAGRAM_SETUP.md` | 인스타 계정·토큰·GitHub Pages 배포·오류 대응 |
| `PIPELINE_README.md` | 자동화 파이프라인(수집→렌더→발행) 상세 문서 |
| `README.md` | 이 문서 |

`index.html`·`card-generator.html`은 `data.json`을 먼저 `fetch`하고, 실패하면(`file://`로 열었을 때) 파일 안에 심어둔 인라인 폴백을 씁니다. **인터넷 없이 더블클릭으로도 열립니다.**
`affiliate-config.js`·`kitty-track.js`는 `file://`에서도 그냥 `<script>`로 로드됩니다.

### 방문자 화면과 관리자 화면 분리
- `index.html`은 **방문자용**입니다. 상단·푸터·모달 어디에도 생성기·현황판 링크가 없습니다.
- `card-generator.html`은 **관리자 전용 URL**로 조용히 두었습니다. `noindex` 메타가 붙어 검색에 노출되지 않습니다.
  - 생성기: `…/kitty/card-generator.html` (북마크해 두고 쓰세요)
  - 현황판은 2026-12-12 레포에서 삭제하고 피클 미니앱(발행 대기실 → 현황판 탭)으로 옮겼습니다. 방문자 화면에는 어떤 관리자 링크도 없습니다.
- 허브 모달의 “카드뉴스 만들기” 버튼은 방문자 화면에서 제거했습니다. 생성기에서 아이템을 고르거나 `card-generator.html?id=아이템ID`로 직접 엽니다.

---

## 2. 브랜드·문의처 바꾸기 (가장 먼저)

`affiliate-config.js` 위쪽만 고치면 세 페이지에 모두 반영됩니다.

```js
site:    { name: "오늘의키티", tagline: "오늘의 헬로키티 신상·판매처 캘린더",
           handle: "@todaykitty.kr", hub: "https://todaykitty.kr/",
           instagram: "https://www.instagram.com/todaykitty.kr/", blog: "" },
contact: { email: "todaykitty.kr@gmail.com",          // 실제 개설 메일로 교체
           instagram: "@todaykitty.kr",
           instagramDm: "https://ig.me/m/todaykitty.kr",
           emailSubject: "[오늘의키티] 광고·제휴·공구 문의" }
```

- `contact.email`이 비면 "이메일로 문의" 버튼이 자동으로 숨겨지고 **문의 내용 복사**만 남습니다(죽은 버튼이 생기지 않음).
- `site.blog`가 비면 푸터의 블로그 링크가 숨겨집니다.
- 카드 기본 핸들은 `card-generator.html`의 `fHandle` 값(=`@todaykitty.kr`)입니다.

---

## 3. 수익화 연결 위치

| 무엇 | 어디 | 어떻게 |
|---|---|---|
| 쿠팡파트너스 | `affiliate-config.js` → `affiliate.coupang.linkTemplate` | 파트너스 **링크 생성기** 결과에서 상품명 부분만 `{keyword}`로 바꿔 넣기 |
| 네이버 쇼핑커넥트 | `affiliate.naver.linkTemplate` | 같음 (`{keyword}` 치환) |
| 올리브영 큐레이터 | `affiliate.oliveyoung.linkTemplate` | 큐레이터 링크 |
| 무신사 | `affiliate.musinsa.linkTemplate` | 제휴 링크를 받으면 넣기 (없으면 `searchTemplate`로 검색) |
| 크림(KREAM) | `affiliate.kream.linkTemplate` | 같음 |
| 배너 2개 | `index.html`의 `[data-slot="coupang-banner"]`·`[data-slot="naver-banner"]` | `site.bannerKeyword`로 검색어가 들어갑니다. 다이나믹 배너 코드로 교체해도 됨 |
| 애드센스 | `<div class="ad-slot" data-slot="bottom|modal">` 2곳 | 승인 후 `<script>` + `<ins class="adsbygoogle">` 삽입 |
| 대가성 고지 | 최상단 `.disclosure` / 생성기의 캡션·블로그 문구 | `affiliate.*.label`을 읽어 자동 생성 |

- 채널마다 URL이 **두 개**입니다. `searchTemplate`은 기본 검색 URL(항상 동작), `linkTemplate`은 제휴 프로그램에서 받은 링크(넣으면 자동으로 이쪽을 씀). 상품 모달의 `어디서 살 수 있나`(제휴몰 8곳·재고 확인처 4곳)와 첫 화면 판매처 안내가 이 설정을 그대로 읽습니다.
- `stores` 배열로 모달에 노출할 채널과 순서를 바꿀 수 있습니다(기본 `coupang·naver·oliveyoung·musinsa·kream`). `enabled:false`면 그 버튼이 숨습니다.
- `brandColor`·`brandInk`·`mark`가 판매처 뱃지의 색과 글자입니다.
- `params` 객체에 값을 넣으면 모든 제휴 URL 뒤에 쿼리로 붙습니다(추적 파라미터용).
- 링크가 없으면 배너는 안내 문구만 있는 자리표시자로 남습니다. 그대로 배포해도 동작에 문제 없습니다.

### 3-1. 제휴 직링크는 "개별 상품" 단위가 기본 (2026-12-12 고정 규칙)

제휴 정산은 채널 공통 검색 링크가 아니라 **상품별 개별 제휴 직링크**에서 나옵니다.
`data.json` 아이템에 `affiliate_links` 를 두고, 허브·카드 생성기가 아래 4단계 순서로만 링크를 고릅니다.

| 순위 | 값 | 의미 | `link_kind` |
|---|---|---|---|
| ① | `item.affiliate_links[채널]` | 상품별 개별 제휴 직링크 (**최우선**) | `direct_affiliate` |
| ② | `affiliate.<채널>.linkTemplate` | 채널 공통 제휴 링크 | `template_affiliate` |
| ③ | `affiliate.<채널>.searchTemplate` | 제휴 코드 없을 때 기본 검색 | `search_fallback` |
| ④ | `fallback` | 마지막 안전망 (빈 값 → 버튼 숨김) | `channel_direct` |

- 직링크가 붙은 버튼은 자동으로 제휴 버튼이 됩니다(`rel="sponsored"`·라벨 `제휴 직링크`·수익 집계 대상).
  `affiliate-config.js`의 `linkTemplate`을 비워 둬도 상품 직링크만으로 수수료가 잡힙니다.
- 클릭은 `kitty-track.js`로 `link_kind`까지 남고, GA4 `kitty_store_click`의 `link_kind` 파라미터로도 나갑니다.
- 링크를 꽂는 방법(링크 하나 받을 때마다):

```bash
python3 collect_news.py --set-affiliate ITEM_ID CHANNEL URL   # 검증·백업·인라인 폴백 동기화까지 한 번에
python3 collect_news.py --verify                              # 직링크 커버리지·무결성 점검
python3 tools/test_affiliate_links.py                         # 우선순위 고정 회귀 검사
```

- 수집·병합(`--apply`)은 `affiliate_links`·`image`·`imageCredit`·`price_table`을 **절대 덮어쓰지 않습니다**.
  같은 id가 다시 들어오면 `preserve_item_fields()`/`guard_existing_items()`가 사람이 넣은 값을 되살립니다.
- 제휴 직링크 커버리지는 피클 미니앱(발행 대기실 → **[현황판]**)에서 최신 `data.json` 기준으로 바로 볼 수 있습니다.

### 3-1-1. 무제휴 상품의 기본 검색 CTA (2026-12-14 추가)

`affiliate_links` 가 비어 있는 상품(2026-12-14 기준 184건 중 61건)은 구매 버튼이 없어 클릭이 끊겼다.
그래서 그런 상품에는 쿠팡·네이버 **검색 CTA** 를 기본으로 붙인다.

- 허브 모달: 판매처 영역 맨 아래 `다른 몰에서 찾기` 줄(`.buy-alt`)에 쿠팡·네이버 쇼핑 검색 버튼 2개.
  팝업·팬덤처럼 살 수 있는 상품이 아니면 영역 이름이 `관련 상품 검색` 으로 바뀌고 검색 줄만 남는다.
- 상품 상세(`/items/<id>.html`): `쿠팡에서 검색` · `네이버 쇼핑에서 검색` 보조 버튼 2개.
- URL 은 `affiliate-config.js` 의 `searchTemplate` 만 쓴다. 임의 단축 주소·없는 `subId` 를 만들지 않는다
  (`tools/build_items.py`도 이 값을 JS 파일에서 직접 읽어 간다 — 두 곳에 복사해 두지 않는다).
- 제휴 코드가 없으므로 `rel="sponsored"` 와 `제휴` 라벨은 붙이지 않는다(수수료가 실제로 발생하지 않기 때문).
  `link_kind` 는 `search_fallback` 으로 남아 GA4 `kitty_store_click` 에서 직링크 클릭과 구분된다.
- `affiliate_links` 에 직링크가 하나라도 들어오면 그 상품에서는 이 줄이 자동으로 사라진다(버튼 중복 방지).
- 검사: `python3 tools/test_fallback_cta.py`

### 3-2. 정적 상품 페이지·FAQ·llms.txt (2026-12-13 추가)

메인이 `data.json`을 JS로 그리는 구조라, 자바스크립트를 실행하지 않는 검색엔진·AI 크롤러에는 상품명·가격이 보이지 않았다.
그래서 상품마다 정적 HTML을 만들고, 메인·가이드에 보이는 FAQ와 `FAQPage` JSON-LD를 같은 문장으로 넣는다.

```bash
python3 tools/build_guides.py     # guides/*.html 본문
python3 tools/build_items.py      # items/<id>.html 177쪽 · items/index.html · index.html <noscript> 전체 목록
python3 tools/build_seo.py        # index·가이드 FAQ + JSON-LD + robots.txt + sitemap.xml + llms.txt + llms-full.txt
python3 tools/build_items.py --check && python3 tools/build_seo.py --check   # 최신 여부 검사
```

- `index.html`의 `STATIC-CATALOG`·`FAQ` 마커 블록과 `items/*.html`은 생성물이라 직접 고치지 않는다.
- 상품을 지우면 `items/<id>.html`도 지운다(생성 표식이 있는 파일만).
- 상품 상세는 `/items/<id>.html` — 고유 title·description·canonical·OG·`Product` JSON-LD, 판매처(제휴 직링크 우선)·가격표·재고 확인 방법·확인 기준일.
- 가이드 FAQ 문장은 `tools/build_seo.py`의 `GUIDE_FAQS`. 본문에서 확인한 값만 쓰고 새 수치를 만들지 않는다.
- `llms.txt`는 data.json 수치로 생성한다(상품 수·확인일·대표 상품·가이드·FAQ·인용 규칙).
- `llms-full.txt`는 data.json 전체 상품을 카테고리별로 한 줄씩 정리한 카탈로그다(`- [상품명](https://todaykitty.kr/items/<id>.html) | 가격 | 판매처 | 핵심 설명·재고 안내`). 값은 data.json의 title·price·store·subtitle·sale_note에서 그대로 가져온다.
- `robots.txt`는 GPTBot·PerplexityBot·ClaudeBot·Google-Extended와 실시간 AI 검색·쇼핑·에이전트 크롤러(OAI-SearchBot·ChatGPT-User·Applebot-Extended·Bytespider)를 모두 `Allow: /`로 연다.

---

## 4. 클릭 트래킹 (`kitty-track.js`)

허브 모달과 첫 화면 판매처 안내의 12개 채널(쿠팡·네이버 쇼핑·올리브영·무신사·크림·29CM·에이블리·카카오 선물하기·산리오 코리아·텐바이텐·다이소·편의점 앱)·직통 링크·문의 창구 클릭이 모두 기록됩니다.

| 항목 | 내용 |
|---|---|
| 저장 위치 | `localStorage["kitty_click_stats"]` (최근 4,000건) |
| 기록 필드 | `id`(상품) · `item` · `store` · `vendor`(쿠팡/네이버/올리브영/무신사/크림/세븐일레븐…) · `vendorLabel` · `kind`(channel·affiliate·source·banner·inquiry) · `page` · `stage` · `url` · `ts` · `day` |
| 공개 훅 | `window.trackClick(record)` |
| 외부 전송 | `window.KITTY_TRACK_HOOK = function(r){ … }` (선택) |
| GA4 | 측정 ID `G-Q8MB34WJS9` · 스트림 `오늘의키티` |

### GA4 연결 (내장)

`index.html`·`card-generator.html` 두 페이지 `<head>` 최상단에 gtag.js 스니펫과 `gtag('config', 'G-Q8MB34WJS9')`가 들어 있습니다. `window.gtag`가 있으면 `kitty-track.js`가 아래 이벤트를 자동 전송합니다(없으면 조용히 건너뜁니다).

| 이벤트 | 언제 | 파라미터 |
|---|---|---|
| `kitty_store_click` | 판매처·제휴·원문 링크 클릭 (`trackClick` 경유) | `channel`(vendor 키) · `channel_label` · `item_id` · `item_title` · `link_kind`(`direct_affiliate`·`template_affiliate`·`search_fallback`·`channel_direct`·`affiliate`·`official`·`direct`) |
| `kitty_item_view` | 상품 상세 모달이 열릴 때 | `item_id` · `item_title` · `category` · `content_type` |
| `kitty_filter_change` | 카테고리 칩을 누를 때 | `category` |

`link_kind`는 호출부가 넘긴 `linkKind`(data-link-kind)를 그대로 쓰고, 없으면 클릭 기록의 `kind`에서 옵니다: `affiliate` → affiliate, `source`(원문·공식 보도) → official, `channel`·`banner` → direct. 판매처 버튼은 3-1의 우선순위에 따라 `direct_affiliate`·`template_affiliate`·`search_fallback`·`channel_direct` 중 하나를 넘깁니다.

```js
// 상세 모달·필터는 페이지에서 직접 호출 (index.html에 이미 연결됨)
window.KITTY_GA.itemView(item);
window.KITTY_GA.filterChange('굿즈');
window.KITTY_GA.ready();   // gtag 로드 여부
```

다른 도구로도 보내려면 훅을 추가하세요.

새 링크에 추적을 붙일 때는 속성만 추가하면 됩니다.

```html
<a href="..." data-track="1" data-vendor="coupang" data-vendor-label="쿠팡(파트너스)"
   data-item="seven-diary" data-kind="affiliate" target="_blank" rel="nofollow sponsored noopener">…</a>
```

`data-vendor`를 비우면 URL 호스트로 자동 판별합니다(`detectVendor`).

---

## 5. 3단계 생성기 (`card-generator.html`)

주소 뒤에 `?id=seven-wreath-set`처럼 아이템 id를 붙이면 그 아이템으로 열립니다. (허브에서 모달을 열고 주소창 해시를 확인하면 id를 알 수 있습니다)

### 발매 단계 3개
| 단계 | 카드 문구 | 캡션 톤 |
|---|---|---|
| **발매 전 (D-N)** | 태그 `발매 전 · 카테고리`, D-Day/가격/판매처 중심 표지, "출시 당일 준비 순서" 가이드, "출시 알림 받으시겠어요?" CTA | 기대감 + 저장 유도 |
| **발매 당일 (D-Day)** | `data.json`의 `card_slides` 기본값 (판매처·가격 총정리) | 정보 + 재고 확인 |
| **발매 후 (D+N)** | 태그 `발매 후 · 실물 정리`, "실물에서 확인할 점", "지금 살 수 있는 곳" | 실물 포인트 + 지금 구매 경로 |

- 아이템을 처음 열면 `dday`를 보고 단계가 자동 선택됩니다(미래 일정 → 발매 전, 끝난 일정 → 발매 후, 나머지 → 발매 당일).
- 단계를 바꾸면 직접 고친 카드 문구는 그 단계 기본값으로 되돌아갑니다(설명 문구에 표시됨).
- **발매 후 카드의 "후기" 문구는 사실만 넣도록 비워 두는 설계**입니다. 실제로 써 보고 확인한 내용만 채우세요.

### 5장 구성
| 장 | 레이아웃 | 참고한 형식 | 내용 |
|---|---|---|---|
| 1 | 표지형 | 아이즈매거진·스니커즈 발매 계정 | 카테고리 태그 + 볼드 한 줄 타이틀 + D-Day 뱃지 + 비주얼 |
| 2 | 표/그리드형 | 알고가(@algogayo) | 품명 · 발매일 · 정가 · 온·오프라인 요약표 |
| 3 | 디테일형 | 편의점·덕후 큐레이션 | 실물 포인트 3가지 (사진을 넣으면 상단에 실물 컷) |
| 4 | 가이드형 | 발매 정보 계정 | 앱 재고 조회 단계 + 오픈런 팁 |
| 5 | CTA형 | 인스타 DM 퍼널 | "댓글에 [키티] → DM으로 재고 링크" |

- 장마다 레이아웃 프리셋을 바꿀 수 있고, 문구·태그·단계·팁을 직접 수정하면 미리보기가 즉시 반영됩니다.
- 표의 수치는 `data.json`의 `price_table`을 그대로 씁니다.
- **실물 컷 이미지**: 파일 선택 또는 이미지 URL. 넣지 않으면 이모지 원형 아이콘으로 그려집니다.
  - 저장이 안 되고 CORS 오류가 나면 그 URL은 캔버스에 못 그리는 주소입니다. 파일 업로드를 쓰세요.
  - 상품 사진은 각 브랜드 저작물입니다. 직접 찍은 컷이나 공식 제공 이미지만 쓰세요.
- **PNG 저장**: `현재 장 PNG 저장` / `5장 일괄 다운로드` → `todaykitty_<id>_01_cover.png`
- 한글 폰트: Pretendard(CDN) 로딩을 기다렸다가 그립니다. 오프라인이면 시스템 폰트로 대체.
- `←/→` 키로 장 이동.

### 팩 모드 — 1장에 상품 1개 (`render_cards.py`)
2026-12-12 확정 구성. 편 데이터(`insta-pack-*.json`)의 각 편에 `items[]`를 넣으면 그 수에 맞춰 장수가 늘어납니다(인스타 캐러셀 최대 10장).

| 장 | 내용 |
|---|---|
| 1 (표지·번들링) | 이번 편 상품 원본 사진 콜라주(2×2 등) + 태그·총 N건 + 제목/부제/가격대 요약 |
| 2~N+1 (상품) | 상품 **1개씩**: 원본 사진 크게 + 이름·가격·판매처/일정·한두 줄 소개 |
| N+2 (마무리) | 오늘 소개한 것 랩업 + todaykitty.kr 소개(전 판매처 비교·베스트·신상) + 댓글/DM CTA |

- `items[]` 항목: `name` `price` `store` `meta` `desc[]` `image` `chip` `fit`(`cover`|`contain`) `focus`/`cover_focus`(0~1, 잘라낼 위치).
- `closing`: `title` `page_lines[]` `cta`. 없으면 기본 문구.
- 기본 테마는 **밀크 화이트 라이트**(`--theme milk`, 거의 순수 흰 배경 + 다크 차콜 본문 + 로즈 레드 `#E6004C`). 진한 다크는 `--theme dark`.
- 팩은 `assets/cards/<날짜>/<편 id>/`로 저장되고, `caption.txt`·`meta.json`(slides 수 포함)이 함께 나옵니다.
- `card-generator.html`의 5장 프리셋과는 별개 경로입니다(단일 아이템은 기존 5장 구성 유지).

### 저장형 일정·마감 카드뉴스 (`tools/render_saved_cards.py`)
`@monggeul.talk` 스타일의 저장형 총정리 카드뉴스(2026-12-16 첫 시안). 편 데이터는 루트의 `insta-pack-<날짜>-saved-roundup.json`에 둔다.

| 장 | 내용 |
|---|---|
| 1 (표지) | 로고·기준 알약 + 큰 타이틀(예: `키티 덕후들 12월 일정·마감 총정리`) + 4건 목차 + `6번 사진` 안내 |
| 2~5 (본문) | 상단 실물 사진(좌상단 출처 갈무리, 필요 시 `오늘 마감`/`일시품절` 오버레이) + 번호·브랜드 배지 + 핵심 헤드라인 + 흰색 라운드 요약표(`기간`/`굿즈`/`판매처·가격`/`꿀팁`) + 기준일 각주 |
| 6 (저장용 요약) | `저장해 두기` 배지 + `날짜만 한눈에` 타이틀 + 날짜별 타임라인 + 각주 |

- `data.json`의 `source_item_ids`·`verify_tokens`로 팩트와 이미지 파일을 렌더 전에 검증한다(`--verify-only`).
- 실행: `python3 tools/render_saved_cards.py --pack insta-pack-2026-12-16-saved-roundup.json`
- 출력: `assets/cards/<날짜>/<팩 id>/1.png~6.png` + `caption.txt` + `meta.json` + `preview.html`(HTML 시트, 템플릿 `tools/templates/saved_roundup_preview.html`).
- 인스타그램 직접 발행은 하지 않는다(검수용 시안·초편).

### 발행 문구 패널 (캔버스 아래)
| 탭 | 내용 |
|---|---|
| 인스타 캡션 | 후킹 첫 줄 + 가격/판매처/재고 안내 + 대가성 고지 + 해시태그(브랜드·판매처·태그 자동) |
| 댓글·DM | "댓글 [키티] → DM" 유도 문구 + 그대로 붙여넣는 **DM 자동 답장** 문구 |
| 블로그 SEO 글 | 제목·1 한눈에 보는 정보·2 단계별 섹션·3 어디서 살 수 있나·4 재고 확인·5 FAQ·6 참고 자료 + 대가성 고지 |

- 카드 문구를 고치면 캡션의 첫 줄도 같이 바뀝니다(표지 제목 기준).
- 네이버 블로그 글쓰기 본문에 그대로 붙여넣을 수 있는 **순수 텍스트**입니다.
- 사실만 조립합니다: 가격·일정·판매처·재고 단계는 모두 `data.json`에서 가져오고, 확인되지 않은 수치·후기는 만들지 않습니다.

---

## 6. 클릭·수익 현황판 (피클 미니앱 [현황판] 탭)

`analytics.html`은 2026-12-12 레포에서 삭제했습니다(일반 방문자 접근 차단 목적). 같은 기능을 피클 미니앱 `📸 오늘의키티 발행 대기실`의 **[현황판]** 탭으로 옮겼습니다.
- 최신 `data.json` 스냅샷 기준 **제휴 직링크 커버리지**(연결/미연결·채널별), **카테고리·판매처 분포**, **상품 56건 인벤토리**를 미니앱 안에서 계산합니다.
- 실제 유입·클릭 리포트는 **GA4 바로가기** 버튼(측정 ID `G-Q8MB34WJS9`)으로 확인합니다. 미니앱은 외부 네트워크가 없어 GA4 수치를 직접 읽지 않습니다.
- 예상 수익 계산기는 아래 공식 그대로 미니앱에 들어 있습니다.

- `localStorage`에 쌓인 클릭만 집계합니다(서버·GA4 수치 아님, `noindex`).
- **판매처·채널별 표**: 클릭·비중·예상 주문·예상 수익. 회색 칸(전환율·객단가·수수료율)을 고치면 즉시 재계산되고 `localStorage["kitty_revenue_model"]`에 저장됩니다.
- **상품별 표**: 클릭·주된 채널·예상 수익, 상품명 클릭 시 허브 모달로 이동.
- **차트**: 채널별/상품별 막대, 최근 14일 일별 추이(캔버스, DPR 대응).
- **최근 클릭 기록 20건**, **CSV 내보내기**, **샘플 클릭 120건 만들기**, **기록 초기화**.
- 기본 가정값은 `affiliate-config.js`의 `revenue`에 있습니다(쿠팡 3% · 네이버 1.8% · 올리브영 7% 등). **실제 정산은 각 프로그램 리포트 기준**입니다.

예상 수익 = 클릭 × 전환율 × 객단가 × 수수료율

---

## 7. data.json 구조

아이템 1건의 필드:

| 필드 | 설명 |
|---|---|
| `id` | 해시·링크·파일명에 쓰는 고유값 |
| `date` / `date_label` | 기준일(ISO) / 카드에 보이는 문구 (`12.09 출시`) |
| `badge` | 카드 좌상단 뱃지 (`신상`, `완판 · 2차` …) |
| `category` | `편의점·마트` / `카페·푸드` / `뷰티·리빙` / `굿즈` |
| `title` / `subtitle` | 상품명 / 한 줄 설명 |
| `store` / `price` | 판매처 / 가격 (확인 안 되면 빈 문자열 → "가격 미확인") |
| `sale_method` | `현장 판매` / `선착순` / `사전 예약` / `온라인 단독` / `온·오프라인` / `상시 판매` |
| `channel_type` | `offline` / `online` / `both` |
| `dday` | `{type, from, to, label}` — 아래 규칙 |
| `price_table` | `[{name, released, price, channel}]` |
| `channels` | `[{label, url}]` 판매처 직통 링크 (클릭 시 자동 트래킹) |
| `affiliate_links` | `{"coupang": "https://…", "naver": "https://…"}` **상품별 개별 제휴 직링크** (링크 우선순위 ①번 · 위 3-1 참고) |
| `primary_cta` | (선택) `"official"` / `"affiliate"` — 공식몰·팝업 상품은 공식 버튼을, 제휴 주력 상품은 제휴 버튼을 메인 CTA로 고정. 없으면 판매처 규칙으로 자동 판단 |
| `stock_guide` | `{app, steps[], tip}` |
| `specs` | `[[라벨, 값]]` |
| `card_slides` | 발매 당일 5장 문구. `type`은 `cover`·`table`·`detail`·`guide`·`cta` |
| `link` / `link_label` | 원문·공식 페이지 |
| `coupang_keyword` | 모달 전 판매처(5종) 검색어 — 없으면 상품명을 씁니다 |
| `tags` / `note` / `icon` | 태그 / 각주 / 카드 아이콘 |

### D-Day 규칙
| `dday` | 표시 |
|---|---|
| `{"type":"until","from":"…","to":"2026-12-31"}` | `D-19` (7일 이하면 강조), 지나면 `종료` |
| `{"type":"until","to":"…","label":"행사 종료"}` | `행사 종료 D-19` |
| `{"type":"ongoing","from":"2026-12-09"}` | `진행 중 D+3` |
| `{"type":"upcoming","from":"2026-12-23","label":"2차"}` | `2차 D-11` |
| `{"type":"always"}` | `상시 판매` |

카드 상태 칩은 `dday`·`badge`·`specs`의 재고 값을 하나로 합쳐 판단합니다(`statusOf`). `일시품절`·`종료`는 뒤로 정렬되고 `판매중만` 토글로 걸러집니다. 목록·캘린더·검색·필터는 모두 같은 모집단(`items` 전체)을 읽으므로 숫자가 어긋나지 않습니다.

D-Day는 **열 때마다 오늘 날짜로 다시 계산**됩니다. 캘린더도 `date`·`dday.from`·`dday.to`를 모두 표시합니다.

---

## 8. 로컬에서 열기

가장 간단: `index.html` 더블클릭(인라인 폴백으로 동작).

권장:
```bash
python3 -m http.server 8080
```
→ <http://localhost:8080>

`data.json`을 고쳤을 때 `file://`로 열었다면 인라인 폴백도 갱신해야 합니다(폴백 블록은 `build.py`로 관리했던 부분이며, 현재 저장소 배포본은 `data.json`을 fetch로 읽습니다).

---

## 8-1. 자동화 파이프라인 (수집 → 카드 렌더 → 인스타 발행)

```bash
python3 collect_news.py --dry-run            # 수집만 → collected/<오늘>.json (data.json 그대로)
python3 collect_news.py --apply              # 신규 보도 항목 data.json 병합 + daily/<오늘>.md
python3 render_cards.py --id seven-wreath-set --date 2026-12-12
python3 publish_instagram.py --date 2026-12-12 --check-urls   # 검증만
python3 publish_instagram.py --date 2026-12-12 --live         # 승인 후 실제 발행
```

- 카드 렌더는 Pillow + `/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf`를 씁니다(Bold 파일이 없으면 외곽선으로 굵기를 흉내 냄).
- 발행은 **공개 HTTPS JPEG URL**만 받으므로 `assets/cards/<날짜>/`를 이 저장소(=GitHub Pages)에 함께 올린 뒤 `GITHUB_PAGES_BASE_URL=https://todaykitty.kr`로 실행합니다.
- `collect_news.py --apply`는 이 폴더의 `build.py`를 호출하도록 되어 있으나 현재 이 폴더에는 `build.py`가 없습니다(인라인 폴백은 배포본이 `data.json` fetch로 대체). 병합 자체는 백업 후 정상 수행되고, 빌드 단계만 실패로 기록됩니다.
- 상세 동작·옵션·실측 소스 상태는 **[PIPELINE_README.md](PIPELINE_README.md)**, 계정·토큰 준비는 **[INSTAGRAM_SETUP.md](INSTAGRAM_SETUP.md)** 참고.

---

## 9. 배포 (GitHub Pages)

이 사이트는 `fearofdata/live-pick` 저장소의 `kitty/` 폴더로 배포됩니다.

```bash
cd projects/web-deploy/live-pick-repo
cp ../../kitty-drop/{index.html,card-generator.html,data.json,affiliate-config.js,kitty-track.js} kitty/
cp ../../kitty-drop/{collect_news.py,render_cards.py,publish_instagram.py} kitty/
cp -r ../../kitty-drop/assets kitty/
cp kitty/card-generator.html kitty/card.html
git add kitty && git commit -m "feat: 3-stage generator, click tracking, revenue dashboard" && git push origin main
```

- 반영 후 GitHub Actions 완료를 기다린 다음 `https://todaykitty.kr/` 접속.
- `data.json`만 고쳐 올려도 반영됩니다(브라우저가 fetch로 읽음).

---

## 10. 운영 루틴 (주 2~3회, 20분)

1. **수집**: 세븐일레븐·스타벅스·올리브영·다이소·CU 공식 공지/앱 신상 목록 + 보도자료
2. **갱신**: `data.json`에 아이템 추가/수정 (가격은 확인된 것만, 모르면 비우기)
3. **카드**: `card-generator.html?id=<아이템>` → 단계 선택 → 5장 PNG 저장 + 캡션 복사
4. **발행**: 인스타 카드뉴스 업로드(캡션 첫 부분에 대가성 고지 유지) + 블로그 원고 붙여넣기
5. **퍼널**: 댓글 키워드(`키티`) 자동 DM(매니챗·리틀리 등)에 허브 링크 연결
6. **확인**: 피클 미니앱 [현황판]에서 커버리지 확인 · GA4에서 유입·클릭 확인 → 수수료율·객단가 가정값 보정
7. **문의**: 브랜드 협찬·공구 문의는 `[광고·제휴·공구 문의]` 창구로 받고, `affiliate-config.js`의 `contact`로 연락처 관리

카드 2장(가격표)과 4장(재고 가이드)은 **저장·공유가 잘 되는 장**이라, 캡션에 "2장에 가격표, 4장에 재고 확인법"처럼 안내하면 저장률이 올라갑니다.

---

## 11. 수록 데이터 (2026-12-12 확인)

| 아이템 | 판매처 | 가격 | D-Day | 판매 방식 |
|---|---|---|---|---|
| 헬로키티 리스인형세트 | 세븐일레븐 | 54,900원 | 진행 중 | 현장 판매 |
| 산타·눈사람 봉제인형 키링 | 세븐일레븐 | 각 19,900원 | 진행 중 | 현장 판매 |
| 헬로키티 다이어리 (만년형) | 세븐일레븐 | 9,900원 | 2차 D-11 (12.23) | 선착순 |
| 하트 티라미수 2종 | 세븐일레븐 | 각 16,500원 | 진행 중 | 현장 판매 |
| 스위트 헬로키티 단테 텀블러 591ml | 스타벅스 | 53,000원 | D-19 (12.31 종료) | 선착순 |
| 에스네이처 아쿠아 오아시스 토너 300ml 기획 | 올리브영 | 18,900원 | D-19 (12.31 종료) | 온·오프라인 |
| 헬로키티 포켓 키홀더 3종 | 다이소 | 1,500원 | 상시 판매 | 상시 판매 |
| 서주 산리오별빛젤리 | CU | 2,500원 | 행사 종료 D-19 | 상시 판매 |

**출처**: 연합뉴스·조선비즈(세븐일레븐), 신세계그룹 뉴스룸(스타벅스), 올리브영 기획전 페이지, 다이소몰, CU 상품 페이지. 각 아이템의 `link` 필드에 들어 있습니다.

> 가격·재고·행사 기간은 확인 시점 기준입니다. 정가와 실제 결제가(쿠폰·카드 할인)는 다를 수 있고, 품절·재입고는 공지로만 안내됩니다. **확인되지 않은 가격은 넣지 마세요.** 틀린 가격 한 건이 계정 신뢰를 깎습니다.
