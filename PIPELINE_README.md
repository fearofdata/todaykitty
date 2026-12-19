# 🎀 헬로키티 신상 허브 · 카드뉴스 생성기

`choosit.kr`식 초경량 정적 허브 + 인스타 카드뉴스 5장 생성기.
빌드 도구 없이 **바닐라 HTML/CSS/JS**만 씁니다. 폴더째로 올리면 그게 사이트입니다.

---

## 1. 폴더 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 신상 허브. 검색·카테고리 필터·D-Day·판매 방식·가격표·재고 조회 안내·해시 모달 |
| `card-generator.html` | 1080×1350 카드뉴스 5장 생성기. 미리보기 + 장별/일괄 PNG 저장 |
| `data.json` | 원본 데이터. 아이템 8건. **여기만 고치면 됩니다** |
| `build.py` | `data.json`을 두 HTML의 인라인 폴백 블록에 주입 (로컬 미리보기용) |
| `collect_news.py` | 뉴스/X/쇼핑 수집 → `collected/YYYY-MM-DD.json` 후보 큐 + (선택) `data.json` 병합 + `daily/` 초안 |
| `render_cards.py` | 아이템 1건 → `assets/cards/YYYY-MM-DD/1~5.jpg` (1080×1350 JPEG) 서버 렌더 |
| `tools/render_saved_cards.py` | 저장형 일정·마감 카드뉴스(표지+본문 4장+저장 요약) → `assets/cards/<날짜>/<팩 id>/1~6.png` (1080×1350 PNG) + `caption.txt`·`meta.json`·`preview.html` · `data.json` 팩트 검증 |
| `publish_instagram.py` | 카드 5장 → 인스타그램 캐러셀 발행 (기본 dry-run, `--live`로 실제 발행) |
| `tools/build_seo.py` | `data.json` → `index.html`의 JSON-LD(WebSite·Organization·ItemList·FAQPage) + `robots.txt` + `sitemap.xml` + `llms.txt` + `llms-full.txt` 재생성. **data.json을 고친 뒤 한 번 돌린다** (`python3 tools/build_seo.py`, 검증은 `--check`) |
| `tools/build_chemi.py` | `data.json` → `assets/data/chemi-items.json`(키티 궁합 럭키템 후보: 제휴 직링크+사진 보유 상품) + `assets/js/chemi.js`의 만세력 표 블록. **data.json을 고친 뒤 `python3 tools/build_chemi.py` 한 번**이면 궁합 페이지 럭키템이 새 상품까지 잡는다 |
| `robots.txt`·`sitemap.xml` | AI 크롤러(GPTBot·PerplexityBot·ClaudeBot·Google-Extended·OAI-SearchBot·ChatGPT-User·Applebot-Extended·Bytespider) 허용 + 사이트맵. `build_seo.py`가 생성하므로 직접 고치지 않는다 |
| `assets/cards/` | 날짜별 카드 JPEG·캡션·메타·발행 미리보기/로그 |
| `INSTAGRAM_SETUP.md` | 계정·토큰·GitHub Pages 배포·오류 대응 |
| `README.md` | 이 문서 |

`index.html`과 `card-generator.html`은 `data.json`을 먼저 `fetch`하고, 실패하면(=`file://`로 열었을 때) 파일안에 심어둔 인라인 폴백을 씁니다. 그래서 **인터넷 없이 더블클릭으로도 바로 열립니다.**

---

## 2. 로컬에서 열기

### 가장 간단한 방법
`index.html`을 더블클릭. 끝. (인라인 폴백 데이터로 동작)

### 권장 방법 (data.json을 실제로 읽음)
터미널에서 이 폴더로 이동한 뒤:

```bash
python3 -m http.server 8080
```

브라우저에서 `http://localhost:8080` 접속.

### data.json을 고쳤을 때
- 서버로 열었다면: 새로고침만 하면 반영됩니다.
- `file://`로 열었다면: 아래를 한 번 실행해 인라인 폴백을 갱신하세요.

```bash
python3 build.py
```

---

## 3. 카드뉴스 생성기 사용법

`card-generator.html`을 엽니다. 주소 뒤에 `?id=seven-wreath-set`처럼 아이템 id를 붙이면 그 아이템으로 바로 열립니다. (허브 모달의 **이 아이템으로 카드뉴스 만들기** 버튼이 이 주소로 연결됩니다.)

### 5장 구성 (레퍼런스 융합)
| 장 | 레이아웃 | 참고한 형식 | 내용 |
|---|---|---|---|
| 1 | 표지형 | 아이즈매거진·스니커즈 발매 계정 | 카테고리 태그 + 볼드 한 줄 타이틀 + D-Day 뱃지 + 비주얼 |
| 2 | 표/그리드형 | 알고가(@algogayo) | 품명 · 발매일 · 정가 · 온·오프라인 요약표 |
| 3 | 디테일형 | 편의점·덕후 큐레이션 | 실물 포인트 3가지 (사진을 넣으면 상단에 실물 컷) |
| 4 | 가이드형 | 발매 정보 계정 | 앱 재고 조회 단계 + 오픈런 팁 |
| 5 | CTA형 | 인스타 DM 퍼널 | "댓글에 [키티] → DM으로 재고 링크" |

- 장마다 **레이아웃 프리셋을 바꿀 수 있습니다** (표지형/표·그리드형/디테일형/가이드형/CTA형).
- 왼쪽 패널에서 문구·태그·단계·팁을 직접 수정하면 오른쪽 미리보기가 바로 바뀝니다.
- 표의 수치는 `data.json`의 `price_table`을 그대로 씁니다. 값을 바꾸려면 `data.json`을 고치세요.
- **실물 컷 이미지**: 파일 선택(내 사진) 또는 이미지 URL. 넣지 않으면 이모지 원형 아이콘으로 그려집니다.
  - 저장이 안 되고 CORS 오류가 나면 그 URL은 캔버스에 못 그리는 주소입니다. 파일 업로드를 쓰세요.
  - 상품 사진은 각 브랜드 저작물입니다. 직접 찍은 컷이나 공식 제공 이미지만 쓰세요.
- **PNG 저장**: `현재 장 PNG 저장` / `5장 일괄 다운로드`. 브라우저가 "여러 파일 다운로드"를 물으면 허용.
- 파일명: `hellokitty_<id>_01_cover.png` …
- 한글 폰트: Pretendard(CDN) 로딩을 기다렸다가 그립니다. 오프라인이면 시스템 한글 폰트로 자동 대체(깨짐 없음).
- `←/→` 키로 장 이동.

### 좌측 공통 설정
- **계정 핸들**: 기본값 `@todaykitty.kr`(오늘의키티 계정). 카드 전체에 들어갑니다.
- **D-Day 뱃지**: 아이템의 `dday`에서 자동 계산된 값이 채워집니다. 직접 덮어써도 됩니다.
- **강조 컬러 / 배경(다크·라이트) / 페이지 번호 시작 / 허브 주소(CTA 하단)**.

---

## 3-1. 서버에서 카드 5장 JPEG 렌더 (`render_cards.py`)

인스타그램 발행은 **JPEG + 공개 HTTPS URL**만 받기 때문에, 브라우저 저장(PNG) 대신 서버에서 바로 JPEG를 만듭니다.

```bash
python3 render_cards.py --id seven-wreath-set                 # assets/cards/오늘/1~5.jpg
python3 render_cards.py --id seven-wreath-set --date 2026-12-12
python3 render_cards.py --latest --hub https://todaykitty.kr
python3 render_cards.py --verify assets/cards/2026-12-12      # 규격 검사만(1080×1350 JPEG)
```

- 출력: `assets/cards/<date>/1.jpg ~ 5.jpg` + `meta.json` + `caption.txt`(대가성 고지 포함)
- 폰트: `/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf` (환경변수 `HK_FONT_REGULAR`/`HK_FONT_BOLD`로 교체 가능)
- 디자인: `card-generator.html`과 같은 팔레트·레이아웃(표지/표/디테일/가이드/CTA). 실물 컷을 넣으려면 `--image 경로`.
- 렌더 결과는 즉시 검증합니다(포맷·크기·바이트). 실패하면 종료코드 1.

## 3-2. 검수 후 원클릭 발행 (`publish_instagram.py`)

```bash
# 1) 검증만 (아무것도 발행하지 않음)
python3 publish_instagram.py --date 2026-12-12 --check-urls

# 2) 승인 후 실제 발행
python3 publish_instagram.py --date 2026-12-12 --live
```

- dry-run은 **요청 페이로드(자식 5 + 캐러셀 + publish), 이미지 URL 5개, 캡션 길이·해시태그 수·대가성 고지 여부**를 검사하고 `assets/cards/<date>/publish-preview.json`에 남깁니다.
- 다음 경우 dry-run이 실패(종료코드 1)합니다: 공개 URL 베이스 없음/HTTPS 아님, 캡션에 대가성 문구 없음, 2200자 초과, 해시태그 30개 초과, `--check-urls`에서 404.
- 필요한 환경변수와 계정 준비는 **[INSTAGRAM_SETUP.md](INSTAGRAM_SETUP.md)** 참고.

---

## 4. data.json 구조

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
| `channel_type` | `offline` / `online` / `both` → 카드에 `매장`·`온라인+매장` 표시 |
| `dday` | `{type, from, to, label}` — 아래 규칙 |
| `price_table` | `[{name, released, price, channel}]` 품목별 가격표 (모달 + 카드 2장) |
| `channels` | `[{label, url}]` 판매처 직통 링크 버튼 |
| `stock_guide` | `{app, steps[], tip}` 재고 조회 안내 블록 |
| `specs` | `[[라벨, 값]]` 모달 기본 스펙 표 |
| `card_slides` | 5장 문구. `type`은 `cover`·`table`·`detail`·`guide`·`cta` |
| `link` / `link_label` | 원문·공식 페이지 |
| `coupang_keyword` | 모달의 쿠팡 검색어 |
| `tags` / `note` / `icon` | 태그 / 각주 / 카드 아이콘 이모지 |

### D-Day 규칙
| `dday` | 표시 |
|---|---|
| `{"type":"until","from":"…","to":"2026-12-31"}` | `D-19` (7일 이하면 강조), 지나면 `종료` |
| `{"type":"until","to":"…","label":"행사 종료"}` | `행사 종료 D-19` |
| `{"type":"ongoing","from":"2026-12-09"}` | `진행 중 D+3` |
| `{"type":"upcoming","from":"2026-12-23","label":"2차"}` | `2차 D-11` |
| `{"type":"always"}` | `상시 판매` |

D-Day는 **열 때마다 오늘 날짜로 다시 계산**됩니다. 데이터를 안 고쳐도 날짜 표시가 따라갑니다.

---

## 5. 무료 배포

### Cloudflare Pages (권장)
1. <https://dash.cloudflare.com> 로그인 → **Workers & Pages** → **Create** → **Pages**
2. **Upload assets** 선택 → 이 폴더(`hellokitty-hub`) 안의 파일을 통째로 끌어다 놓기 → **Deploy**
3. `https://<프로젝트명>.pages.dev` 주소가 바로 나옵니다.
4. 수정할 때는 같은 프로젝트에서 **Create new deployment**로 파일만 다시 올리면 됩니다.
5. 커스텀 도메인은 **Custom domains**에서 연결(도메인 비용 별도).

> 정적 파일만 있으므로 빌드 명령·출력 디렉터리 설정이 필요 없습니다. Git 연동 시 Build command는 비우고, Build output directory는 `/`(또는 파일을 올린 폴더)로 두세요.

### GitHub Pages (대안)
1. 새 저장소에 이 폴더의 파일을 push
2. **Settings → Pages → Source: Deploy from a branch → main / (root)** → Save
3. `https://todaykitty.kr/`

배포 후에는 `data.json`만 고쳐 올려도 반영됩니다(브라우저가 fetch로 읽음). `build.py`는 로컬 미리보기용입니다.

> **인스타그램 자동 발행을 쓰려면 GitHub Pages(또는 HTTPS 정적 호스팅) 배포가 사실상 필수입니다.** Graph API가 `https://…/assets/cards/<날짜>/1.jpg` 형태의 공개 URL만 받기 때문입니다.

---

## 6. 수익화 연결 위치

| 무엇 | 어디 | 어떻게 |
|---|---|---|
| 쿠팡파트너스 (모달 검색 버튼) | `index.html`의 `el.mCoupang.href` | 파트너스에서 만든 추적 링크로 교체하거나, `trackingCode`를 붙인 검색 URL로 교체 |
| 쿠팡파트너스 (배너) | `<a class="banner coupang" data-slot="coupang-banner">` | 파트너스 **다이나믹 배너** iframe 코드로 교체 |
| 네이버 크리에이터샵 | `<a class="banner naver" data-slot="creatorshop-banner">` | `cshop.naver.com/...` 링크로 교체 |
| 애드센스 | `<div class="ad-slot" data-slot="bottom|modal">` 2곳 | 승인 후 `<script>` + `<ins class="adsbygoogle">` 삽입 |
| 대가성 고지 | 페이지 최상단 `.disclosure` | 문구 유지(공정위 기준: 링크페이지 최상단 표기) |

- 아직 링크가 없으면 배너는 안내 문구만 있는 자리표시자로 남습니다. 그대로 배포해도 동작에 문제 없습니다.
- 애드센스는 사이트 심사(도메인 + 콘텐츠) 후 코드를 넣으세요.

---

## 7. 운영 루틴 (매일 07:40 자동 + 검수 5분)

1. **수집** (`collect_news.py`): 네이버 뉴스·구글 뉴스·X·네이버 쇼핑 → `collected/YYYY-MM-DD.json` 후보 큐
2. **검수**: 후보의 `phase`(D-N/D-Day/D+N)와 제목·가격·출처 확인 → 필요한 것만 `--apply`로 `data.json` 병합
3. **빌드**: `python3 build.py` (자동 호출됨) → 배포 폴더 업로드
4. **카드** (`render_cards.py`): 검수 통과 아이템 1건 → `assets/cards/<날짜>/1~5.jpg`
5. **발행 검증 → 발행** (`publish_instagram.py`): `--check-urls` 통과 확인 → `--live`
6. **퍼널**: 댓글 키워드(`키티`) 자동 DM(매니챗·리틀리 등)에 허브 링크 연결 → 허브에서 쿠팡·크리에이터샵으로 이동

카드 2장(가격표)과 4장(재고 가이드)은 **저장·공유가 잘 되는 장**이라, 캡션에 "2장에 가격표, 4장에 재고 확인법"처럼 안내하면 저장률이 올라갑니다.

---

## 7-1. 자동 수집 파이프라인 (`collect_news.py`)

```bash
python3 collect_news.py --dry-run          # 수집만 → collected/<오늘>.json (data.json 은 그대로)
python3 collect_news.py --apply            # 신규 보도 항목 병합 + build.py + daily/<오늘>.md
python3 collect_news.py --daily            # 병합 없이 daily 초안만
python3 collect_news.py --sources naver_news,x --limit 10 --check-links
```

**소스와 실제 동작(2026-12-12 실측)**

| 소스 | 방식 | 결과 |
|---|---|---|
| 네이버 뉴스 검색 | `search.naver.com` HTML 파싱 | 200 · 쿼리당 10건 |
| 구글 뉴스 RSS | `news.google.com/rss` XML | 200 · 쿼리당 최대 100건 |
| X | `xsearch` CLI 서브프로세스 | 200 · 최대 10포스트(도구 한도) |
| 네이버 쇼핑 탭 | `_INITIAL_STATE` JSON 파싱 | 200 · 쿼리당 8개 상품(판매처·가격) |
| 다이소몰 | 검색 엔드포인트 | 404(공개 검색 없음) · 상세 페이지는 접근 가능 |
| 올리브영 | 검색 페이지 | 403(봇 차단, 우회 안 함) |
| 세븐일레븐 · CU | 사이트 | 연결 실패 → 스킵 |
| 무신사 | 상품 API | 400(공개 파라미터 미공개) |
| KREAM | 검색 | 연결 실패 → 스킵 |

- 소스별 성공/스킵/차단은 `collected/<날짜>.json`의 `status_log`에 **HTTP 상태·소요시간·사유**까지 남습니다.
- **중복 제거**: `data.json`의 `id`·`link`·`title`과 비교(문자열 유사도 0.88 / bigram 0.40) + 같은 실행 안 중복.
- **3단계 분류**: 출시일이 파싱되면 그 날짜 기준(`release`), 없으면 보도일 기준(`published`)으로 `D-N / D-Day / D+N`. "오는 23일"·"다음 달 3일" 같은 월 생략 표현도 인식.
- **자동 병합 기준**: 보도 기사 + 제목에 캐릭터·브랜드 + 제목에 신상 신호. X 게시물·마켓 상품은 후보에만 남기고 병합하지 않습니다. 병합 항목은 `need_review: true` / `verified: false`.
- 병합 전 `data.json`을 `collected/backup/`에 백업하고, `build.py`까지 자동 실행합니다.

> 100% 팩트: 수집 원문에 없는 가격·출시일은 비워 둡니다(`price: ""`). 병합 항목은 검수 전이므로 그대로 발행하지 마세요.

---

## 8. 수록 데이터 (2026-12-12 확인)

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

**출처**: 연합뉴스·조선비즈·전자신문(세븐일레븐), 신세계그룹 뉴스룸(스타벅스), 올리브영 기획전 페이지, 다이소몰, CU 상품 페이지. 각 아이템의 `link` 필드에 들어 있습니다.

> 가격·재고·행사 기간은 확인 시점 기준입니다. 정가와 실제 결제가(쿠폰·카드 할인)는 다를 수 있고, 품절·재입고는 공지로만 안내됩니다. **확인되지 않은 가격은 넣지 마세요.** 틀린 가격 한 건이 계정 신뢰를 깎습니다.
