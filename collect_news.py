#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
헬로키티·산리오 국내 신상 자동 수집 파이프라인
=================================================
뉴스(네이버 검색 / 구글뉴스 RSS), X(xsearch), 네이버 쇼핑 탭을 실제로 수집해
후보 큐(collected/YYYY-MM-DD.json)를 만들고, 필요하면 data.json 에 안전하게 병합한 뒤
build.py(index.html·card-generator.html 인라인 폴백 갱신)와 daily/YYYY-MM-DD.md 초안까지 만든다.

사용법
------
    python3 collect_news.py                    # 수집 → collected/YYYY-MM-DD.json 저장 (data.json 은 그대로)
    python3 collect_news.py --dry-run          # 위와 같음(명시적). 네트워크 수집은 실제로 수행
    python3 collect_news.py --apply            # 신규 항목 data.json 병합 + build.py + daily 초안 생성
    python3 collect_news.py --daily            # 병합 없이 daily 초안만 생성
    python3 collect_news.py --check-links      # 후보 링크의 HTTP 상태까지 확인(교차 검증 전 사전 점검)
    python3 collect_news.py --verify           # data.json·affiliate_links·인라인 폴백 검증만
    python3 collect_news.py --set-affiliate seven-diary coupang https://link.coupang.com/a/XXXX
                                               # 상품 1건에 제휴 직링크 꽂기(검증·백업·폴백 동기화 포함)
    python3 collect_news.py --sync-fallback    # data.json 을 index.html·card-generator.html 에 재반영
    python3 collect_news.py --hygiene          # 만료·가격 공백 + 등록 품질 게이트·상단 밀도·하단 이동 점검
    python3 collect_news.py --dm-sheet         # 매니챗 키워드 → 직통 DM 표
    python3 collect_news.py --collab-plan      # 팝업·콜라보 상품 세트·특집 분할 점검

주요 옵션
---------
    --date YYYY-MM-DD   기준일 (기본: 오늘, Asia/Seoul)
    --sources LIST      실행할 소스
                        (기본: naver_news,google_news,x,naver_shopping,
                         naver_shopping_store,google_news_store,naver_news_store,retail)
    --limit N           소스별 최대 수집 건수 (기본 20)
    --max-apply N       --apply 시 최대 병합 건수 (기본 8)
    --no-retail         판매처 프로브 생략 (느린 소스 제외)
    --keep-duplicates   data.json 중복 제거를 끄고 전부 후보로 남김(디버깅용)
    --timeout S         HTTP 타임아웃 초 (기본 15)
    --quiet             요약 표를 줄임
    --domains LIST      수집 영역 (기본: sale,popup,fandom,global)
    --popup-scan N      팝플리 최신 팝업 상세 스캔 건수 (기본 40, 최대 120)

판매처 수집 보완 (2026-12-12 추가)
----------------------------------
올리브영(403)·다이소몰 검색(404)·무신사 API(400)·세븐일레븐/CU/KREAM(연결 실패)처럼
판매처 사이트를 직접 긁을 수 없을 때, 우회하지 않고 **공개 검색 경로**로 같은 판매처의
신상·재고 소식을 잡는다.

    naver_shopping_store  네이버 쇼핑에서 '판매처명 + 상품' 쿼리로 검색해,
                          결과의 **몰 이름(mallName)이 해당 판매처인 상품만** 남긴다.
                          (다이소몰·무신사·컬리·올리브영·29CM·ABLY 몰 상품이 노출됨)
    google_news_store     구글 뉴스 RSS 에 판매처별 쿼리 + 기간 필터(when:30d/90d/180d/365d)
    naver_news_store      네이버 뉴스에 판매처별 쿼리

확장 판매처 10곳(2026-12-12 확정 운영 설계)
--------------------------------------------
    제휴 수익형   29CM(큐레이터) · 에이블리(셀렉샵) · 카카오톡 선물하기(톡어필리에이트)
    트래픽·단독유입형  산리오 코리아(공식) · 텐바이텐(10x10)
    기존            올리브영 · 다이소 · 무신사 · 컬리 · 세븐일레븐 · 스타벅스 · GS25 · CU · KREAM

    공개 페이지 실측(2026-12-12, 우회 없음):
      29CM        검색 페이지 404 → 네이버 쇼핑 몰명 '29CM' + 뉴스 쿼리로 수집
      에이블리      자사 사이트 403(봇 차단) → 네이버 쇼핑 몰명 'ABLY' + 뉴스 쿼리로 수집
      카카오톡 선물하기 gift.kakao.com 200이지만 SPA 셸(상품 없음) → 뉴스 쿼리만
      산리오 코리아   sanriokorea.co.kr 200(기업 사이트·온라인 판매 없음) → 뉴스 쿼리만
      텐바이텐       검색 200이지만 SPA 셸(상품 없음) → 뉴스 쿼리만

비(非)세일 3개 영역 수집 (2026-12-12 추가)
------------------------------------------
세일·신상 상품만 모으면 계정이 '세일 계정'처럼 보인다. 그래서 아래 3개 영역을 같은 큐에
`content_type` 으로 태깅해 함께 누적한다(허브 items 에도 `content_type` 필드가 그대로 실린다).

    content_type  수집 경로
    ------------  ---------------------------------------------------------------
    popup         popup_news   구글·네이버 뉴스 '헬로키티 팝업·산리오 전시' 쿼리
                  popup_popply 팝플리(popply.co.kr) sitemap → 최신 팝업 상세 og:title·기간·주소
                  popup_popga  팝가(popga.co.kr) 공개 목록(JS 셸) 상태만 기록
    fandom        fandom_x     X(xsearch) 밈·짤·덕질·실물 후기 쿼리
    global        global_sanrio  산리오 재팬(sanrio.co.jp/news) 신상 뉴스
                  global_news    구글 뉴스 일본어 쿼리(ハローキティ 新商品 등)
                  global_prtimes PR TIMES RSS(index.rdf) 상태·기사 확인

- 팝플리 상세 페이지는 서버 렌더 HTML 이라 og:title·소개·기간(26.12.01 - 26.12.31)·주소·
  운영시간을 그대로 읽을 수 있다. 상세 스캔은 `--popup-scan` 건수만큼만(호스트당 1.2초 간격).
- 팝가는 공개 목록이 JS 셸(200·상품 없음)이라 우회하지 않고 상태만 남긴다.
- 산리오 Place·산리오코리아 매장 팝업은 별도 크롤러 없이 뉴스 쿼리('헬로키티 팝업'·'산리오 팝업')와
  산리오 코리아 판매처 뉴스 쿼리로 포착한다(공개 기사 원문 링크 유지).

운영 전략 3대 영구 규칙 (2026-12-12 확정)
------------------------------------------
1. 상품 역할 3분류 (`role`) — content_type(수집 영역)과 다른 축으로 따로 태깅한다.
       bait            미끼용        신상·품절템·팝업·밈 → 인스타·검색 유입
                                     품절 시 크림·당근 리셀 또는 쿠팡 유사템 대체 링크 확인
       revenue         수익 회수용   고수수료·로켓배송 상시템 → 네이버 쇼핑커넥트(8~23%)·쿠팡 주력템을
                                     시즌·에디터 큐레이션 테마에 묶어 배치
       differentiation 차별화용     일본·글로벌 한정 → 국내 공식몰에 없는 산리오 재팬·돈키호테·해외 콜라보
   - 상수/헬퍼: PRODUCT_ROLES · ROLE_ALIASES · role_for() · item_role() · normalize_role()
   - 선언값(item.role)이 있으면 그대로 존중하고, 없으면 내용 영역·제목 단서로 계산한다.

2. 등록 품질 게이트 + 홈 상단 밀도
   - 실물 사진 + 정확한 가격 + 판매처(제휴 우선) 세 가지가 모두 확인된 상품만 홈 그리드 등록.
   - 끝난 팝업·품절템 중 대체 구매처가 없는 항목은 지우지 않고 **하단으로 내린다**.
   - 홈 상단은 약 TOP_DENSITY_TARGET(150)건 안팎 밀도 유지(TOP_DENSITY_MIN~MAX = 130~170).
   - 상수/헬퍼: QUALITY_GATE_FIELDS · quality_gate() · has_alternative_source() ·
     item_ended() · registration_report()  → `--hygiene` 4·5장, `--verify`, `--apply` 리포트에 나온다.

3. 시즌 테마 운영
   - 지금(12월)은 '연말 선물'과 '데스크테리어'를 우선 반영해 신상·큐레이션·제휴 상품을 구성한다.
   - 쿠팡·쇼핑커넥트 대량 보강은 주 1~2회 시즌 테마 단위로 묶어서 진행한다(SEASON_BULK_REFRESH_WEEKDAYS).
   - 상수/헬퍼: SEASON_THEMES · SEASON_THEME_ORDER · active_season_themes() · season_queries() ·
     queries_with_season() · season_themes_for()
   - 기본 뉴스·쇼핑 쿼리 뒤에 그 달 시즌 테마 쿼리를 덧붙이고(기존 쿼리 제거 없음), 후보·아이템에
     `season_themes` 로 걸린 테마를 남긴다. 테마 운영월이 아니면 테마 쿼리가 붙지 않는다.

운영 전략 추가 영구 규칙 (2026-12-13 확정)
------------------------------------------
4. 테마 중심 콘텐츠화 — 판매처 묶음 금지
   - 카드뉴스·릴스·큐레이션은 'G마켓 모음'·'오늘의집 특집'처럼 판매처로 묶지 않고,
     사용 상황·테마(홈리빙·자취방, 문구·다이어리, 여행·테마파크, 뷰티·스킨케어,
     패션·소품, 선물·파티)로 묶는다. 상품 하나에 여러 테마가 붙어도 된다.
   - 상수/헬퍼: CURATION_THEMES · CURATION_THEME_ORDER · curation_themes_for() ·
     item_curation_themes() · SELLER_BUNDLE_NAMES · seller_bundle_issue()   → `--curation-plan`
   - 판매처 이름은 '어디서 사는지' 정보로만 쓴다(제목·편성 축으로 쓰지 않는다).

5. 제휴처 확장 — 오늘의집 큐레이터 · 링크프라이스
   - 쿠팡(AF4426026)·네이버 쇼핑커넥트 외에 오늘의집 큐레이터(리워드 3% · ohou.se · 계정
     FEAR_OF_GOD)와 링크프라이스(사이트 코드 A100711753 · 승인 머천트 9곳)를 쓴다.
   - 링크프라이스 딥링크는 그 머천트 키(gmarket·auction·lotteon·tossshopping·yes24·kyobo·
     wconcept·cjthemarket·klook)에, 오늘의집은 ohou 키에 넣는다. 채널 키 22개는
     affiliate-config.js 의 stores 와 반드시 같아야 한다(`--verify` 가 대조).
   - 수집은 STORE_SHOPPING(네이버 쇼핑 몰명 노출 확인된 곳)·STORE_NEWS(10곳)·STORE_HINTS·
     STORE_MALL_ALIASES 를 함께 넓혔다. 정산률은 확인된 것만 쓴다.

6. 아카이브(archive.json) 누적 — 확정 스키마 (2026-12-13)
   - todaykitty.kr 의 헬로키티 연대기·밈·트렌드 박물관(/archive.html·archive.json)에
     2026년 이후 새로 등장한 키티(콜라보·신규 디자인)나 바이럴 밈·화제 사건을 확정 스키마로 누적한다.
   - 항목 12필드(순서 고정): id · date(YYYY-MM-DD) · date_label(YYYY.MM.DD) · category(new|meme|collab) ·
     title · summary · place · image(./assets/archive/…) · image_credit · docent(120자 이상) ·
     facts([[라벨, 값], …]) · sources([{label, url}, …]). 선택: related([{label, url}]) · fit(cover|mat).
   - 최상위 키: title · year(2026) · updated(YYYY-MM-DD) · checkline(YYYY.MM.DD 확인 기준) · intro · note ·
     categories([{key,label,desc}] 키 = new/meme/collab) · items.
   - 루틴은 본체를 바로 고치지 않고 `daily/YYYY-MM-DD-archive-candidates.json`(확정 스키마 형식)에
     먼저 쌓는다 → 동시 푸시 충돌 방지. 본체 병합은 append-only(`--archive-merge`)이고, 반영 뒤
     `python3 tools/build_archive.py` 로 archive.html 을 재생성한다.
   - 자동으로 채울 수 없는 값(도슨트 해설·이미지 파일·이미지 출처)은 비워 두고 'pending'에 남긴다.
     지어내지 않는다. data.json 항목의 `archive` 객체에 사람이 확인한 값을 넣으면 그 값이 우선한다.
   - 확인: `--archive-plan` (후보 JSON 생성 · 파일마다 `--from-collected`로 수집 큐 함께)
     `--archive-plan --archive-merge` (로컬 archive.json 에 append-only 병합 + build_archive.py 실행)

원칙
----
- 100% 팩트: 수집한 원문에 있는 값만 쓴다. 가격·출시일이 없으면 비워 두고, 병합 항목은
  need_review=true / verified=false 로 표시해 검수 전 상태를 명시한다.
- 차단·로그인 필요 소스는 우회하지 않고 status_log 에 blocked / no_public_endpoint / network_fail 로 남긴다.
- 판매처는 '몰 이름(mallName)' > '본문에 적힌 판매처명' > '검색 쿼리' 순으로 신뢰한다.
  후보의 store_basis 가 그 근거(mall / text / query)를 밝힌다.

제휴 직링크 = 개별 상품 단위 (고정 규칙)
------------------------------------------
제휴 정산은 채널 공통 검색 링크가 아니라 **상품별 개별 제휴 직링크**에서 나온다.
    data.json 아이템의 affiliate_links = {"coupang": "https://...", "naver": "https://..."}
허브(index.html)·카드 생성기(card-generator.html)는 링크를 아래 순서로만 고른다.
    ① item.affiliate_links[채널] → ② 채널 linkTemplate → ③ 채널 searchTemplate → ④ fallback
직링크가 있으면 그 버튼은 자동으로 제휴 버튼(rel=sponsored·수익 집계)이 되고,
클릭 이벤트에는 link_kind=direct_affiliate 가 남는다(템플릿=template_affiliate,
검색=search_fallback).

    --set-affiliate ITEM_ID CHANNEL URL   링크 한 줄로 꽂기(검증·백업·인라인 폴백 동기화)
    --verify                              무결성·직링크 커버리지·폴백 일치 점검

수집·병합은 affiliate_links·image·imageCredit·price_table 을 **절대 덮어쓰지 않는다**.
새 스텁에는 affiliate_links={} 가 기본으로 들어가고, 같은 id 가 다시 병합될 때는
preserve_item_fields()/guard_existing_items() 가 사람이 넣은 값을 되살린다.
"""

from __future__ import annotations

import argparse
import difflib
import gzip
import hashlib
import html as html_lib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

HERE = pathlib.Path(__file__).resolve().parent
DATA_PATH = HERE / "data.json"
COLLECTED_DIR = HERE / "collected"
BACKUP_DIR = COLLECTED_DIR / "backup"
DAILY_DIR = HERE / "daily"
BUILD_PY = HERE / "build.py"

TZ = ZoneInfo("Asia/Seoul")

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip",
}

# ---------------------------------------------------------------------------
# 검색 질의
# ---------------------------------------------------------------------------
NAVER_NEWS_QUERIES = ["헬로키티 출시", "산리오 콜라보", "헬로키티 재입고", "헬로키티 사전예약"]
GOOGLE_NEWS_QUERIES = ["헬로키티 굿즈", "산리오 신상", "헬로키티 출시 예정"]
SHOPPING_QUERIES = ["헬로키티 굿즈", "산리오 굿즈", "필리밀리 헬로키티", "올리브영 산리오"]
X_QUERY = "헬로키티 OR 산리오 신상 OR 재고 OR 후기"

# 비(非)세일 3개 영역 쿼리 (2026-12-12 추가)
POPUP_NEWS_QUERIES = ["헬로키티 팝업", "산리오 팝업", "헬로키티 팝업스토어", "산리오 전시"]
POPUP_POPPLY_SITEMAP = "https://popply.co.kr/sitemap.xml"
POPUP_POPPLY_URL = "https://popply.co.kr/popup/%d"
POPUP_POPGA_URL = "https://popga.co.kr/list/popup"
FANDOM_X_QUERY = "헬로키티 (득템 OR 오픈런 OR 웨이팅 OR 대란)"
GLOBAL_NEWS_QUERIES = ["ハローキティ 新商品", "サンリオ 新作 グッズ"]
SANRIO_NEWS_URL = "https://www.sanrio.co.jp/news/"
PRTIMES_RSS_URL = "https://prtimes.jp/index.rdf"

# content_type (수집 영역) — 허브 아이템·후보 큐에 그대로 실린다.
#  - 2026-12-12 추가: bestseller(상시 인기·베스트셀러 트랙). 신상이 아니라 '지금도 잘 팔리는' 상품을
#    같은 큐에 누적해 주말 저장형 팩·직통 DM의 재고로 쓴다. 카테고리는 상품 카테고리를 유지해
#    data.json 의 categories(편의점·마트/카페·푸드/뷰티·리빙/굿즈/팝업·전시/팬덤/글로벌)와 호환시킨다.
CONTENT_TYPES = ("sale", "popup", "fandom", "global", "bestseller")
CONTENT_TYPE_CATEGORY = {"popup": "팝업·전시", "fandom": "팬덤", "global": "글로벌"}
CONTENT_TYPE_BADGE = {"popup": "팝업", "fandom": "화제", "global": "해외", "bestseller": "베스트"}

# 판매처별 보완 검색.
#  - STORE_SHOPPING: 네이버 쇼핑 몰 검색 (자사 몰 상품이 노출되는 판매처만)
#  - STORE_NEWS: (판매처, 구글 뉴스 검색어, 기간 필터, 네이버 뉴스 검색어)
#  구글은 검색어에 when: 필터를 붙여 오래된 기사가 후보를 덮지 않게 했다.
#  KREAM 은 "크림"만으로 찾으면 화장품·디저트 기사가 몰리므로 KREAM 을 직접 넣는다.
#  네이버 쇼핑에 자사 몰이 노출되지 않는 판매처(카카오톡 선물하기·산리오 코리아·텐바이텐)는
#  STORE_SHOPPING 에 넣지 않는다. 2026-12-12 실측: '텐바이텐'·'산리오코리아' 몰명은 노출 0건,
#  카카오톡 선물하기는 애초에 네이버 쇼핑 몰이 아니다(공개 검색·뉴스 경로만 사용).
STORE_SHOPPING = [
    ("올리브영", ["올리브영 헬로키티 기획", "올리브영 산리오 콜라보", "올리브영 헬로키티",
                  "올리브영 산리오", "필리밀리 헬로키티"]),
    ("다이소", ["다이소 헬로키티", "다이소 산리오"]),
    ("무신사", ["무신사 산리오", "무신사 헬로키티"]),
    ("컬리", ["컬리 산리오", "컬리 헬로키티"]),
    # 2026-12-12 확장: 몰명 '29CM' · 'ABLY' 노출 확인
    ("29CM", ["29CM 헬로키티"]),
    ("에이블리", ["에이블리 헬로키티", "에이블리 산리오"]),
    # 2026-12-13 확장: 오늘의집·링크프라이스 9곳 중 네이버 쇼핑 몰명이 실제로 노출되는 곳만 넣었다.
    #  실측(2026-12-13): 오늘의집·G마켓·옥션·롯데ON·예스24·더블유컨셉·클룩은 몰명으로 노출,
    #  토스쇼핑·교보문고·CJ더마켓은 몰 상품이 잡히지 않아(무관 스마트스토어·타 몰만) 뉴스 쿼리로만 본다.
    ("오늘의집", ["오늘의집 헬로키티", "오늘의집 산리오"]),
    ("G마켓", ["G마켓 산리오", "G마켓 헬로키티 굿즈"]),
    ("옥션", ["옥션 헬로키티", "옥션 산리오"]),
    ("롯데온", ["롯데온 헬로키티", "롯데온 산리오"]),
    ("예스24", ["예스24 헬로키티", "예스24 산리오"]),
    ("더블유컨셉", ["더블유컨셉 산리오", "더블유컨셉 헬로키티"]),
    ("클룩", ["클룩 헬로키티", "클룩 산리오"]),
]

STORE_NEWS = [
    ("올리브영", "올리브영 (헬로키티 OR 산리오)", "when:90d", "올리브영 헬로키티"),
    ("다이소", "다이소 (헬로키티 OR 산리오)", "when:90d", "다이소 헬로키티"),
    ("무신사", "무신사 (헬로키티 OR 산리오)", "when:90d", "무신사 산리오"),
    ("컬리", "컬리 (헬로키티 OR 산리오)", "when:90d", "컬리 산리오"),
    ("스타벅스", "스타벅스 (헬로키티 OR 산리오)", "when:30d", "스타벅스 헬로키티"),
    ("세븐일레븐", "세븐일레븐 (헬로키티 OR 산리오)", "when:30d", "세븐일레븐 헬로키티"),
    ("CU", "CU (헬로키티 OR 산리오)", "when:90d", "CU 헬로키티"),
    ("GS25", "GS25 (헬로키티 OR 산리오)", "when:90d", "GS25 산리오"),
    ("KREAM", "KREAM 헬로키티", "when:365d", "KREAM 헬로키티"),
    # 2026-12-12 확장 5곳 (구글은 판매처명을 따옴표로 묶어 무관 기사 유입을 줄인다)
    ("29CM", '"29CM" (헬로키티 OR 산리오)', "when:180d", "29CM 헬로키티"),
    ("에이블리", '"에이블리" (헬로키티 OR 산리오)', "when:180d", "에이블리 헬로키티"),
    ("카카오톡 선물하기", '"카카오톡 선물하기" 헬로키티', "when:90d", "카카오톡 선물하기 헬로키티"),
    ("산리오 코리아", '"산리오코리아" (헬로키티 OR 산리오)', "when:90d", "산리오코리아 헬로키티"),
    ("산리오 코리아", '"산리오코리아" 공식몰', "when:90d", "산리오 공식몰 헬로키티"),
    ("텐바이텐", '"텐바이텐" (헬로키티 OR 산리오)', "when:180d", "텐바이텐 헬로키티"),
    ("텐바이텐", '"텐바이텐" 산리오', "when:180d", "텐바이텐 산리오"),
    ("올리브영", '"필리밀리" (헬로키티 OR 산리오)', "when:180d", "필리밀리 헬로키티"),
    # 2026-12-13 확장 10곳 — 오늘의집 큐레이터·링크프라이스 승인 머천트.
    #  구글은 판매처명을 따옴표로 묶어 무관 기사 유입을 줄인다(STORE_HINTS 가 제목·본문에서 다시 확인).
    ("오늘의집", '"오늘의집" (헬로키티 OR 산리오)', "when:180d", "오늘의집 헬로키티"),
    ("G마켓", '"G마켓" (헬로키티 OR 산리오)', "when:180d", "G마켓 헬로키티"),
    ("옥션", '"옥션" (헬로키티 OR 산리오)', "when:180d", "옥션 헬로키티"),
    ("롯데온", '"롯데온" (헬로키티 OR 산리오)', "when:180d", "롯데온 헬로키티"),
    ("토스쇼핑", '"토스쇼핑" (헬로키티 OR 산리오)', "when:180d", "토스쇼핑 헬로키티"),
    ("예스24", '"예스24" (헬로키티 OR 산리오)', "when:180d", "예스24 헬로키티"),
    ("교보문고", '"교보문고" (헬로키티 OR 산리오)', "when:180d", "교보문고 헬로키티"),
    ("더블유컨셉", '"더블유컨셉" (헬로키티 OR 산리오)', "when:180d", "더블유컨셉 헬로키티"),
    ("CJ더마켓", '"CJ더마켓" (헬로키티 OR 산리오)', "when:180d", "CJ더마켓 헬로키티"),
    ("클룩", '"클룩" (헬로키티 OR 산리오)', "when:180d", "클룩 헬로키티"),
]

# ---------------------------------------------------------------------------
# 상시 인기·베스트셀러(bestseller) 트랙 (2026-12-12 추가)
# ---------------------------------------------------------------------------
# 근거는 네이버 쇼핑 응답의 실측값만 쓴다: rank(노출 순위)·totalReviewCount(리뷰 수)·
# purchaseCount(최근 구매 수). 리뷰 수가 문턱 미만이면 '상시 인기'로 올리지 않는다.
BESTSELLER_MIN_REVIEW = 30
BESTSELLER_QUERIES = {
    # 몰 그룹: (몰 이름, [쿼리…]) — 몰 이름이 응답의 mallName 과 같은 상품만 남긴다.
    "네이버": ["헬로키티 인기", "산리오 헬로키티", "헬로키티 키링"],
    "올리브영": ["올리브영 헬로키티 키링", "올리브영 헬로키티 기획"],
    "다이소": ["다이소 키티 파우치", "다이소 헬로키티"],
    "무신사": ["무신사 키티 산리오", "무신사 산리오"],
    "29CM": ["29CM 키티", "29CM 산리오"],
    "에이블리": ["에이블리 헬로키티"],
    "컬리": ["컬리 산리오"],
    "KREAM": ["크림 헬로키티"],
}
# '네이버' 그룹은 네이버 쇼핑 안의 판매처(스마트스토어 등)를 그대로 인정한다.
BESTSELLER_ANY_MALL = ("네이버",)

# ---------------------------------------------------------------------------
# 상품 역할 3분류 · 등록 품질 게이트 · 시즌 테마 (2026-12-12 확정 · 영구 규칙)
# ---------------------------------------------------------------------------
# ① 상품 역할(role) 3분류 — content_type(수집 영역)과 **다른 축**이다.
#    content_type = 어느 소스에서 왔는가 (sale / popup / fandom / global / bestseller)
#    role        = 이 상품이 유입·매출에서 맡는 역할 (bait / revenue / differentiation)
#    두 값을 섞지 않는다. role 을 붙여도 content_type·dm_keyword·category 는 그대로 둔다.
PRODUCT_ROLES = {
    "bait": {
        "label": "미끼용",
        "desc": "신상·품절템·팝업·밈 — 인스타·검색 유입",
        "rule": "품절 시 크림·당근 리셀 또는 쿠팡 유사템 대체 링크를 확인해 붙인다",
    },
    "revenue": {
        "label": "수익 회수용",
        "desc": "고수수료·로켓배송 상시템 — 네이버 쇼핑커넥트(8~23%)·쿠팡 주력템",
        "rule": "시즌·에디터 큐레이션 테마에 묶어 배치한다(단품 나열 금지)",
    },
    "differentiation": {
        "label": "차별화용",
        "desc": "일본·글로벌 한정 — 국내 공식몰에 없는 산리오 재팬·돈키호테·해외 콜라보",
        "rule": "국내 배송이 아님을 밝히고 엔화 가격·발매일을 원문으로 확인한다",
    },
}
PRODUCT_ROLE_ORDER = ("bait", "revenue", "differentiation")
PRODUCT_ROLE_LABELS = {key: value["label"] for key, value in PRODUCT_ROLES.items()}
ROLE_ALIASES = {
    "bait": "bait", "미끼": "bait", "미끼용": "bait", "유입": "bait", "유입용": "bait",
    "revenue": "revenue", "수익": "revenue", "수익용": "revenue",
    "수익 회수": "revenue", "수익회수": "revenue",
    "수익 회수용": "revenue", "수익회수용": "revenue",
    "differentiation": "differentiation", "차별화": "differentiation",
    "차별화용": "differentiation", "차별": "differentiation",
}
# 수익 회수 신호 — 쿠팡·네이버 쇼핑커넥트 주력 상품, 상시 판매 상품
#  ('리뷰' 같은 약한 단어는 넣지 않는다. 리뷰가 있다고 다 상시 수익템은 아니다)
REVENUE_SIGNAL_TERMS = (
    "쿠팡", "로켓배송", "쇼핑커넥트", "네이버 쇼핑", "스마트스토어", "상시 판매",
    "상시판매", "스테디셀러", "베스트", "판매 1위",
)
# 차별화 신호 — 국내 공식몰에 없는 일본·해외 한정
DIFFERENTIATION_TERMS = (
    "산리오 재팬", "산리오재팬", "sanrio japan", "일본 발매", "일본 한정", "일본 한정판",
    "돈키호테", "ドンキホーテ", "도쿄", "오사카", "후쿠오카", "삿포로", "나고야", "로손",
    "패밀리마트", "미츠코시", "다이마루", "핸즈", "ハローキティ", "サンリオ",
    "해외 한정", "해외한정", "직구", "글로벌 한정", "콜라보 한정",
)

# ② 등록 품질 게이트 + 홈 상단 밀도
#    실물 사진 + 정확한 가격 + 판매처(제휴 우선) 세 가지가 모두 확인된 상품만 홈 그리드에 등록한다.
#    끝난 팝업·품절템 중 대체 구매처가 없는 항목은 지우지 않고 하단으로 내려 상단 밀도를 지킨다.
QUALITY_GATE_FIELDS = (("photo", "실물 사진"), ("price", "정확한 가격"), ("store", "판매처"))
_PRICE_UNKNOWN_WORDS = ("확인 필요", "확인필요", "미확인", "가격 미확인", "미정", "문의")
_UNKNOWN_STORES = ("", "판매처 미확인", "판매처 확인", "미확인")
TOP_DENSITY_TARGET = 150
TOP_DENSITY_MIN = 130
TOP_DENSITY_MAX = 170

# ③ 시즌 테마 — 지금(12월)은 '연말 선물'과 '데스크테리어'를 우선 반영한다.
#    쿠팡·쇼핑커넥트 대량 보강은 주 1~2회 시즌 테마 단위로 묶어서 진행한다(화·금 권장).
SEASON_THEMES = {
    "연말 선물": {
        "months": (11, 12),
        "keywords": ("연말 선물", "연말선물", "크리스마스", "산타", "선물 세트", "선물세트",
                     "기프트", "홀리데이", "리스", "트리", "어드벤트", "선물 추천"),
        "queries": ("헬로키티 연말 선물", "산리오 크리스마스 선물", "헬로키티 선물 세트"),
    },
    "데스크테리어": {
        "months": (11, 12, 1, 2),
        "keywords": ("데스크테리어", "데스크 테리어", "책상", "문구", "스테이셔너리", "머그",
                     "텀블러", "트레이", "달력", "다이어리", "스티커", "포스트잇", "모니터"),
        "queries": ("헬로키티 데스크테리어", "산리오 데스크 소품"),
    },
}
SEASON_THEME_ORDER = ("연말 선물", "데스크테리어")
SEASON_BULK_REFRESH_WEEKDAYS = (1, 4)  # 화·금 — 시즌 테마 단위 대량 보강 회차


def normalize_role(value: str) -> str:
    """role 문자열(영문 키·한국어 라벨)을 표준 키 bait/revenue/differentiation 으로. 모르면 ''."""
    key = (value or "").strip().lower()
    if not key:
        return ""
    return ROLE_ALIASES.get(key, "")


def role_label(role: str) -> str:
    """표준 키 → 한국어 라벨(미끼용/수익 회수용/차별화용)."""
    return PRODUCT_ROLE_LABELS.get(role, "")


def role_for(content_type: str = "", title: str = "", summary: str = "",
             store: str = "", source_kind: str = "", explicit: str = "") -> str:
    """상품 역할을 정한다(선언값 > 수집 영역 > 제목·판매처 단서 순).

    - 선언값(item.role)이 있으면 그대로 존중한다.
    - global = 차별화용, bestseller = 수익 회수용, popup·fandom = 미끼용.
    - sale 은 단서로 가른다: 일본·해외 한정 → differentiation, 쿠팡·쇼핑커넥트·마켓 상품 → revenue,
      나머지 신상 → bait(신상·품절템은 유입이 목적).
    """
    declared = normalize_role(explicit)
    if declared:
        return declared
    content_type = (content_type or "sale").strip()
    if content_type == "global":
        return "differentiation"
    if content_type == "bestseller":
        return "revenue"
    if content_type in ("popup", "fandom"):
        return "bait"
    blob = " ".join([title or "", summary or "", store or ""])
    if any(term in blob for term in DIFFERENTIATION_TERMS):
        return "differentiation"
    if source_kind == "price" or any(term in blob for term in REVENUE_SIGNAL_TERMS):
        return "revenue"
    return "bait"


def active_season_themes(base: date = None):
    """그 달에 운영하는 시즌 테마 목록(12월 = 연말 선물·데스크테리어)."""
    base = base or now().date()
    return [label for label in SEASON_THEME_ORDER
            if base.month in (SEASON_THEMES.get(label) or {}).get("months", ())]


def season_queries(base: date = None):
    """시즌 테마 쿼리(수집 가중치) — 그 달 테마의 쿼리만 돌려준다."""
    queries = []
    for label in active_season_themes(base):
        for query in (SEASON_THEMES.get(label) or {}).get("queries", ()):
            if query not in queries:
                queries.append(query)
    return queries


def queries_with_season(base_queries, base: date = None):
    """기본 쿼리 + 이번 달 시즌 테마 쿼리(기존 쿼리는 그대로 두고 뒤에 덧붙인다)."""
    merged = list(base_queries)
    for query in season_queries(base):
        if query not in merged:
            merged.append(query)
    return merged


def season_themes_for(text: str, base: date = None, explicit=None):
    """문장에 걸린 시즌 테마 라벨 목록(선언값 우선, 그다음 이번 달 운영 테마 키워드)."""
    if isinstance(explicit, str):
        explicit = [explicit]
    known = set(SEASON_THEME_ORDER)
    picked = []
    for label in explicit or []:
        label = (label or "").strip()
        if label in known and label not in picked:
            picked.append(label)
    blob = (text or "").lower()
    for label in (active_season_themes(base) or list(SEASON_THEME_ORDER)):
        if label in picked:
            continue
        if any((word or "").lower() in blob for word in (SEASON_THEMES.get(label) or {}).get("keywords", ())):
            picked.append(label)
    return picked


def price_is_known(value) -> bool:
    """가격이 '확인 필요'·'미확인' 없이 실제 값으로 채워져 있는지."""
    text = str(value or "").strip()
    if not text:
        return False
    return not any(word in text for word in _PRICE_UNKNOWN_WORDS)


def quality_gate(item) -> dict:
    """홈 그리드 등록 3요소(실물 사진·정확한 가격·판매처) 확인 여부.

    제휴 직링크는 필수가 아니라 '제휴 우선' 가점이라 `affiliate` 로 따로 남긴다.
    """
    item = item or {}
    product_images = [p.get("image") for p in (item.get("products") or []) if isinstance(p, dict)]
    photo = bool(str(item.get("image") or "").strip()) or any(str(img or "").strip() for img in product_images)
    rows = [r for r in (item.get("price_table") or []) if isinstance(r, dict)]
    price = price_is_known(item.get("price")) and all(price_is_known(r.get("price")) for r in rows)
    store = str(item.get("store") or "").strip()
    store_ok = store not in _UNKNOWN_STORES
    missing = [label for key, label in QUALITY_GATE_FIELDS
               if (key == "photo" and not photo) or (key == "price" and not price)
               or (key == "store" and not store_ok)]
    return {"ok": not missing, "photo": photo, "price": price, "store": store_ok,
            "affiliate": bool(item_affiliate_links(item)), "missing": missing}


def has_alternative_source(item) -> bool:
    """품절·종료 항목의 대체 구매처(리셀·쿠팡 유사템) 링크 보유 여부."""
    item = item or {}
    for field in ("alt_links", "alternative_links", "resell_links", "resell", "alternative"):
        value = item.get(field)
        if isinstance(value, dict) and any(v for v in value.values()):
            return True
        if isinstance(value, (list, tuple)) and any(value):
            return True
        if isinstance(value, str) and value.strip():
            return True
    if item_affiliate_links(item):
        return True
    for channel in item.get("channels") or []:
        if not isinstance(channel, dict):
            continue
        url = (channel.get("url") or "").strip()
        label = channel.get("label") or ""
        if url and url != (item.get("link") or "").strip() and not any(
                word in label for word in ("원문", "공식 공지")):
            return True
    return False


def item_role(item) -> str:
    """아이템의 역할(선언값 `role`/`product_role` 우선, 없으면 수집 영역·단서로 계산)."""
    item = item or {}
    return (normalize_role(item.get("role") or item.get("product_role") or "")
            or role_for(item.get("content_type"), item.get("title"), item.get("subtitle"),
                        item.get("store"), ""))


def item_season_themes(item, base: date = None):
    """아이템의 시즌 테마 목록(선언값 `season_themes` 우선, 없으면 제목·부제·태그로 판정)."""
    item = item or {}
    explicit = item.get("season_themes") or item.get("season_theme") or []
    text = " ".join([item.get("title") or "", item.get("subtitle") or "",
                     " ".join(item.get("tags") or [])])
    return season_themes_for(text, base, explicit)


# ---------------------------------------------------------------------------
# 큐레이션 테마 — "판매처로 묶지 말고 사용 상황·테마로 묶는다" (2026-12-13 확정 · 영구 규칙)
# ---------------------------------------------------------------------------
# 카드뉴스·릴스·큐레이션은 '오늘의집 특집'·'G마켓 모음'처럼 **판매처이름으로 묶지 않는다.**
# 상품을 실제로 보고 사용 상황으로 묶는다: 홈리빙·자취방 꾸미기 / 문구·다이어리 /
# 여행·테마파크(도쿄 퓨로랜드 등) / 뷰티·스킨케어 / 패션·소품 / 선물·파티.
#  - season_themes(그 달 운영 테마)와 role(상품 역할)은 그대로 두고, 세 번째 축으로 `curation_themes` 를 붙인다.
#  - 테마는 하나의 상품에 여럿 붙을 수 있다(다이어리 = 문구·다이어리 + 선물·파티).
CURATION_THEMES = {
    "홈리빙·자취방": {
        "label": "홈리빙·자취방 꾸미기",
        "keywords": ("홈리빙", "자취", "자취방", "원룸", "오피스텔", "인테리어", "쿠션", "리스",
                     "러그", "수납", "조명", "커튼", "침구", "소파", "홈데코", "방꾸미기",
                     "집꾸미기", "트리", "오너먼트"),
        "queries": ("헬로키티 홈리빙", "산리오 자취방 인테리어"),
    },
    "문구·다이어리": {
        "label": "문구·다이어리",
        "keywords": ("다이어리", "문구", "스티커", "다꾸", "노트", "필통", "볼펜", "데스크테리어",
                     "달력", "마스킹테이프", "포스트잇", "파일", "연필", "형광펜"),
        "queries": ("헬로키티 다이어리", "산리오 문구 세트"),
    },
    "여행·테마파크": {
        "label": "여행·테마파크",
        "keywords": ("여행", "퓨로랜드", "도쿄", "오사카", "usj", "유니버설", "클룩", "숙소",
                     "항공", "티켓", "패스", "여행용", "캐리어", "파우치", "네임태그"),
        "queries": ("퓨로랜드 헬로키티", "산리오 퓨로랜드 굿즈"),
    },
    "뷰티·스킨케어": {
        "label": "뷰티·스킨케어",
        "keywords": ("뷰티", "스킨케어", "토너", "크림", "샴푸", "헤어", "향수", "립", "네일",
                     "핸드크림", "세럼", "클렌징", "화장품"),
        "queries": ("헬로키티 화장품", "산리오 뷰티 콜라보"),
    },
    "패션·소품": {
        "label": "패션·소품",
        "keywords": ("패션", "의류", "티셔츠", "후드", "양말", "가방", "지비츠", "키링", "키홀더",
                     "언더웨어", "파자마", "슬립", "라운지웨어", "모자", "장갑"),
        "queries": ("헬로키티 패션", "산리오 란제리 콜라보"),
    },
    "선물·파티": {
        "label": "선물·파티",
        "keywords": ("선물", "선물세트", "파티", "케이크", "초콜릿", "쿠키", "생일", "크리스마스",
                     "연말", "봉투", "리본", "카드"),
        "queries": ("헬로키티 선물 세트", "산리오 크리스마스 선물"),
    },
}
CURATION_THEME_ORDER = tuple(CURATION_THEMES.keys())

# 판매처 이름 — 큐레이션 묶음 제목에 쓰면 안 되는 말(테마로 묶어야 함).
SELLER_BUNDLE_NAMES = (
    "쿠팡", "네이버", "네이버 쇼핑", "올리브영", "무신사", "크림", "KREAM", "29CM", "에이블리",
    "카카오 선물하기", "다이소", "텐바이텐", "세븐일레븐", "스타벅스", "CU", "GS25",
    # 2026-12-13 추가 제휴처 — AFFILIATE_STORE_KEYS/LINEPRICE_MERCHANTS 와 같은 이름을 쓴다.
    "오늘의집", "G마켓", "옥션", "롯데온", "토스쇼핑", "예스24", "교보문고",
    "더블유컨셉", "CJ더마켓", "클룩",
)
_SELLER_BUNDLE_WORDS = ("모음", "특집", "총정리", "리스트", "베스트", "추천", "정리")
_SELLER_BUNDLE_RE = re.compile(
    r"(%s)\s*[^,·/|\n]{0,14}?(%s)" % ("|".join(re.escape(n) for n in SELLER_BUNDLE_NAMES if n),
                                     "|".join(_SELLER_BUNDLE_WORDS)))
SELLER_BUNDLE_RULE = (
    "카드뉴스·릴스·큐레이션은 판매처(쿠팡·G마켓·오늘의집 등)로 묶지 않는다. "
    "상품을 실제로 보고 사용 상황·테마(홈리빙·자취방, 문구·다이어리, 도쿄 퓨로랜드·여행 등)로 묶는다")


def normalize_curation_theme(value: str) -> str:
    """큐레이션 테마 문자열(키·라벨)을 표준 키로. 모르면 빈 문자열."""
    text = (value or "").strip()
    if not text:
        return ""
    if text in CURATION_THEMES:
        return text
    for key, info in CURATION_THEMES.items():
        if text == info["label"]:
            return key
    return ""


def curation_themes_for(text: str, explicit=None):
    """문장에 걸린 큐레이션 테마 키 목록(선언값 우선)."""
    if isinstance(explicit, str):
        explicit = [explicit]
    picked = []
    for value in explicit or []:
        key = normalize_curation_theme(value)
        if key and key not in picked:
            picked.append(key)
    blob = (text or "").lower()
    for key in CURATION_THEME_ORDER:
        if key in picked:
            continue
        if any((word or "").lower() in blob for word in CURATION_THEMES[key]["keywords"]):
            picked.append(key)
    return picked


def item_curation_themes(item):
    """아이템의 큐레이션 테마(선언값 `curation_themes` 우선, 없으면 제목·부제·태그·설명으로 판정)."""
    item = item or {}
    explicit = item.get("curation_themes") or item.get("curation_theme") or []
    product_names = " ".join(p.get("name") or "" for p in (item.get("products") or [])
                             if isinstance(p, dict))
    text = " ".join([item.get("title") or "", item.get("subtitle") or "", product_names,
                     " ".join(item.get("tags") or [])])
    return curation_themes_for(text, explicit)


def seller_bundle_issue(title: str) -> str:
    """제목이 판매처 묶음('G마켓 모음'·'오늘의집 특집')이면 그 이유를 돌려준다(아니면 빈 값)."""
    text = (title or "").strip()
    if not text:
        return ""
    match = _SELLER_BUNDLE_RE.search(text)
    if not match:
        return ""
    return "판매처 묶음 제목 '%s' — %s" % (match.group(0), SELLER_BUNDLE_RULE)


# ---------------------------------------------------------------------------
# 아카이브(키티 연대기·밈·트렌드 박물관) — todaykitty.kr/archive.html · archive.json
# ---------------------------------------------------------------------------
# 2026-12-13 확정: `@godssoii`(아이폰 비서)가 /archive.html·archive.json 을 배포하며 확정 스키마를 넘겼고,
# 원격 fearofdata/todaykitty main 의 archive.json · tools/build_archive.py 와 100% 대조했다(읽기 전용 확인).
#  - 루틴은 2026년 이후 새로 등장한 키티(콜라보·신규 디자인)·바이럴 밈·화제 사건을 발견하면
#    확정 스키마 형식의 후보(daily/YYYY-MM-DD-archive-candidates.json)로 **먼저** 쌓는다(동시 푸시 충돌 방지).
#  - 본체 archive.json 병합은 append-only 다(같은 id 는 건너뛰고 기존 항목을 절대 덮지 않는다).
#    반영 뒤 `python3 tools/build_archive.py` 로 archive.html 을 재생성한다.
ARCHIVE_PATH = "archive.json"
ARCHIVE_BUILD_SCRIPT = "tools/build_archive.py"
ARCHIVE_SITE = "https://todaykitty.kr/archive.html"
ARCHIVE_START = date(2026, 1, 1)
ARCHIVE_SCHEMA_VERSION = "2026-12-13"
ARCHIVE_SCHEMA_STATUS = ("확정(2026-12-13) — 원격 fearofdata/todaykitty main 의 archive.json·"
                         "tools/build_archive.py 와 대조 완료")

# 최상위 키 — build_archive.py validate() 가 요구하는 7개(+ checkline 은 렌더에서 사용)
ARCHIVE_TOP_REQUIRED = ("title", "year", "updated", "intro", "note", "categories", "items")
ARCHIVE_TOP_KEYS = ("title", "year", "updated", "checkline", "intro", "note", "categories", "items")

# 항목 필드 — 확정 12개(이 순서로 후보 JSON 에 쓴다)
ARCHIVE_ITEM_FIELDS = ("id", "date", "date_label", "category", "title", "summary", "place",
                       "image", "image_credit", "docent", "facts", "sources")
# build_archive.py 가 비어 있으면 실패시키는 필드 (place 는 선택 — 없으면 빈 문자열로 렌더)
ARCHIVE_ITEM_REQUIRED = ("id", "date", "date_label", "category", "title", "summary",
                         "image", "image_credit", "docent", "facts", "sources")
# 선택 필드 — related([{label, url}, …]) · fit(cover|mat: 세로로 긴 이미지 잘림 방지)
ARCHIVE_ITEM_OPTIONAL = ("related", "fit")
ARCHIVE_CATEGORIES = {"new": "새 키티 등장", "meme": "바이럴 밈", "collab": "오픈런·콜라보"}
ARCHIVE_CATEGORY_ORDER = ("new", "meme", "collab")
# 수집 영역(content_type) → 아카이브 분류. bestseller(상시 인기)는 '사건'이 아니라서 자동 누적하지 않는다.
ARCHIVE_CATEGORY_BY_CONTENT_TYPE = {"popup": "collab", "fandom": "meme", "global": "new", "sale": "new"}
# 한국어 라벨·예전 kind 문자열을 그대로 넣어도 분류가 잡히게 한다(사람이 손으로 쓴 값 대비)
ARCHIVE_CATEGORY_ALIASES = {
    "new": "new", "새 키티 등장": "new", "새키티등장": "new", "새키티": "new",
    "신규": "new", "신규 디자인": "new", "신규 디자인·해외": "new", "신상": "new", "신상·인기": "new",
    "meme": "meme", "바이럴 밈": "meme", "바이럴밈": "meme", "밈": "meme", "밈·화제": "meme", "화제": "meme",
    "collab": "collab", "오픈런·콜라보": "collab", "오픈런": "collab", "콜라보": "collab",
    "팝업·콜라보": "collab", "팝업": "collab",
}
ARCHIVE_IMAGE_PREFIX = "./assets/archive/"
# sale(신상 상품) 후보를 아카이브 '사건'으로 올리는 단서 (하나도 없으면 상품 카탈로그가 되므로 제외)
ARCHIVE_EVENT_TERMS = ("콜라보", "협업", "컬렉션", "팝업", "팝업스토어", "오픈런", "한정판",
                       "한정", "단독 판매", "단독판매", "완판", "리셀")
ARCHIVE_MIN_DOCENT = 120  # build_archive.py 는 120자 미만이면 검증 실패
ARCHIVE_CANDIDATE_SUFFIX = "archive-candidates.json"


def archive_year_month(value) -> str:
    """날짜·날짜 문자열에서 'YYYY-MM' 을 꺼낸다(못 읽으면 빈 값)."""
    if isinstance(value, date):
        return value.strftime("%Y-%m")
    text = str(value or "").strip()
    match = re.match(r"^(\d{4})-(\d{2})", text)
    return "%s-%s" % (match.group(1), match.group(2)) if match else ""


def archive_date_label(value) -> str:
    """날짜 값 → 'YYYY.MM.DD' (archive.json 의 date_label). 못 읽으면 빈 값."""
    text = str(value or "").strip()[:10]
    try:
        return date.fromisoformat(text).strftime("%Y.%m.%d")
    except ValueError:
        return ""


def archive_category_for(content_type: str = "", explicit: str = "", text: str = "") -> str:
    """분류(new/meme/collab)를 정한다 — 선언값 > 수집 영역 > 상품 문장 단서. 정할 수 없으면 빈 값.

    아카이브는 '상품 목록'이 아니라 '사건 기록'이다. 그래서 sale(신상·한정 상품)은 그 자체로는
    넣지 않고 **콜라보·팝업·오픈런·한정판 같은 사건성 단서**가 있을 때만 collab 으로 올린다.
    (신상 상품을 모두 넣으면 연대기가 상품 카탈로그가 된다 — `archive.category` 로 직접 지정 가능)
    """
    text = text or ""
    explicit_key = (explicit or "").strip()
    if explicit_key:
        key = (ARCHIVE_CATEGORY_ALIASES.get(explicit_key)
               or ARCHIVE_CATEGORY_ALIASES.get(explicit_key.lower()))
        if key:
            return key
    content_type = (content_type or "").strip()
    mapped = ARCHIVE_CATEGORY_BY_CONTENT_TYPE.get(content_type, "")
    if content_type == "sale":
        return "collab" if any(term in text for term in ARCHIVE_EVENT_TERMS) else ""
    return mapped


def archive_date_for(item) -> str:
    """아카이브 기준일(YYYY-MM-DD) — date > release_date > published 순. 못 읽으면 빈 값."""
    for key in ("date", "release_date", "published"):
        text = str((item or {}).get(key) or "").strip()[:10]
        try:
            return date.fromisoformat(text).isoformat()
        except ValueError:
            continue
    return ""


def archive_id_for(when: str, item) -> str:
    """archive.json id — 'YYYY-MM-DD-<slug>' (slug 는 항목 id 또는 제목 해시)."""
    tail = re.sub(r"[^a-z0-9]+", "-", str((item or {}).get("id") or "").lower()).strip("-")
    if len(tail) < 3:
        seed = norm_text((item or {}).get("title") or "")
        tail = hashlib.sha1(seed.encode("utf-8")).hexdigest()[:6]
    return "%s-%s" % (when, tail[:40])


def archive_entry(row) -> dict:
    """후보 행을 확정 스키마 12필드(+선택 필드)만 남긴 dict 로 만든다(필드 순서 고정)."""
    row = row or {}
    entry = {key: row.get(key) for key in ARCHIVE_ITEM_FIELDS}
    entry["facts"] = [list(fact) for fact in (row.get("facts") or [])
                      if isinstance(fact, (list, tuple))]
    entry["sources"] = [dict(source) for source in (row.get("sources") or [])
                        if isinstance(source, dict)]
    for key in ARCHIVE_ITEM_OPTIONAL:
        if row.get(key):
            entry[key] = row[key]
    return entry


def archive_item_missing_fields(entry) -> list:
    """비어 있어 build_archive.py 검증에 걸리는 필드 키 목록(place 는 선택이라 제외)."""
    if not isinstance(entry, dict):
        return list(ARCHIVE_ITEM_REQUIRED)
    missing = []
    for key in ARCHIVE_ITEM_REQUIRED:
        value = entry.get(key)
        if value in ("", [], None):
            missing.append(key)
    return missing


def archive_item_problems(entry, check_image_file: bool = True) -> list:
    """archive.json 항목 하나를 build_archive.py validate() 와 같은 기준으로 검사한다."""
    if not isinstance(entry, dict):
        return ["항목이 객체가 아닙니다"]
    problems = []
    for key in ARCHIVE_ITEM_FIELDS:
        if key not in entry:
            problems.append("필드 '%s' 누락" % key)
    for key in archive_item_missing_fields(entry):
        problems.append("'%s' 가 비었습니다" % key)
    date_text = str(entry.get("date") or "")
    parsed = None
    if date_text:
        try:
            parsed = date.fromisoformat(date_text)
        except ValueError:
            problems.append("날짜 형식이 아닙니다(%s)" % date_text)
    if parsed and parsed.year != ARCHIVE_START.year:
        problems.append("2026년 사건만 전시합니다(%s)" % date_text)
    if parsed and str(entry.get("date_label") or "").replace(".", "-") != date_text:
        problems.append("date_label(%s)과 date(%s)가 다릅니다" % (entry.get("date_label"), date_text))
    if entry.get("category") and entry.get("category") not in ARCHIVE_CATEGORIES:
        problems.append("알 수 없는 분류(%s) — new/meme/collab 중 하나" % entry.get("category"))
    docent = str(entry.get("docent") or "")
    if docent and len(docent) < ARCHIVE_MIN_DOCENT:
        problems.append("도슨트 해설이 너무 짧습니다(%d자 · 최소 %d자)" % (len(docent), ARCHIVE_MIN_DOCENT))
    image = str(entry.get("image") or "")
    if image:
        if not image.startswith(ARCHIVE_IMAGE_PREFIX):
            problems.append("이미지 경로는 '%s…' 여야 합니다(%s)" % (ARCHIVE_IMAGE_PREFIX, image))
        elif check_image_file and not (HERE / image.lstrip("./")).exists():
            problems.append("이미지 파일이 없습니다(%s)" % image)
    for fact in entry.get("facts") or []:
        if not (isinstance(fact, (list, tuple)) and len(fact) == 2 and all(fact)):
            problems.append("facts 형식은 [항목, 값] 입니다(%r)" % (fact,))
            break
    sources = entry.get("sources")
    if sources is None or not isinstance(sources, list):
        problems.append("sources 는 [{label, url}] 목록이어야 합니다")
    else:
        for source in sources:
            if not isinstance(source, dict) or not re.match(r"^https?://", str(source.get("url") or "")):
                problems.append("출처 URL 이 아닙니다(%r)" % (source,))
                break
    for related in entry.get("related") or []:
        if not isinstance(related, dict) or not related.get("url") or not related.get("label"):
            problems.append("related 는 [{label, url}] 여야 합니다(%r)" % (related,))
            break
    return problems


def archive_candidates(items, start: date = None, include_bestseller: bool = False):
    """archive.json(확정 스키마)에 누적할 후보 — 2026-01-01 이후 건만.

    확정 스키마 12필드를 채워 돌려주되, 자동으로 확인할 수 없는 값(도슨트 해설·이미지 파일·
    이미지 출처)은 **비워 둔 채** `missing` 에 남긴다(지어내지 않는다 — 100% 팩트).
    data.json 항목에 `archive`(부분 스키마 dict)를 넣어 두면 그 값이 우선한다(사람이 확인한 값).
    - 기준일: date > release_date > published (수집 큐 후보는 published 를 쓴다)
    - 분류: content_type → popup=collab · fandom=meme · global/new=sale=new, bestseller 는 제외
    """
    start = start or ARCHIVE_START
    rows = []
    for item in items or []:
        if not isinstance(item, dict):
            continue
        override = item.get("archive") if isinstance(item.get("archive"), dict) else {}
        merged = dict(item)
        merged.update({key: value for key, value in override.items() if value not in (None, "")})
        when = archive_date_for(merged)
        if not when:
            continue
        try:
            if date.fromisoformat(when) < start:
                continue
        except ValueError:
            continue
        content_type = item.get("content_type") or "sale"
        blob = " ".join([str(item.get("title") or ""), str(item.get("subtitle") or ""),
                         str(override.get("title") or ""),
                         " ".join(str(tag) for tag in (item.get("tags") or []))])
        category = archive_category_for(
            content_type, override.get("category") or item.get("archive_category") or "", blob)
        if not category:
            if not include_bestseller:
                continue
            category = "new"
        title = (override.get("title") or item.get("title") or "").strip()
        if not title:
            continue
        summary = clean_text(override.get("summary") or item.get("subtitle") or item.get("summary") or "")
        if len(summary) > 160:
            summary = summary[:158].rstrip() + "…"
        facts = override.get("facts")
        if not facts:
            facts = []
            if item.get("store"):
                facts.append(["판매처", item["store"]])
            if item.get("price"):
                facts.append(["가격", item["price"]])
        sources = override.get("sources")
        if not sources:
            link = (item.get("link") or item.get("direct_url") or "").strip()
            sources = ([{"label": item.get("press") or item.get("source") or "원문", "url": link}]
                       if re.match(r"^https?://", link) else [])
        row = {
            "id": override.get("id") or archive_id_for(when, item),
            "date": when,
            "date_label": archive_date_label(when),
            "category": category,
            "title": title,
            "summary": summary,
            "place": (override.get("place") or item.get("venue") or item.get("store") or "").strip(),
            "image": (override.get("image") or item.get("archive_image") or "").strip(),
            "image_credit": (override.get("image_credit") or item.get("image_credit")
                             or item.get("imageCredit") or item.get("press") or "").strip(),
            "docent": override.get("docent") or "",
            "facts": facts,
            "sources": sources or [],
            # 읽기·검수용 메타(archive.json 에는 넣지 않는다 — archive_entry() 가 12필드만 남긴다)
            "related": override.get("related") or [],
            "fit": override.get("fit") or "",
            "year_month": archive_year_month(when),
            "kind": ARCHIVE_CATEGORIES.get(category, ""),
            "basis": "content_type=%s · %s" % (content_type, when),
            "data_id": item.get("id") or "",
        }
        row["missing"] = archive_item_missing_fields(row)
        row["ready"] = not row["missing"]
        rows.append(row)
    rows.sort(key=lambda row: (row["date"], row["title"]))
    return rows


def archive_file_problems(data, check_image_file: bool = True) -> list:
    """archive.json 전체(최상위 키·분류·항목)를 build_archive.py 와 같은 기준으로 검사한다."""
    if not isinstance(data, dict):
        return ["archive.json 이 객체가 아닙니다"]
    problems = []
    for key in ARCHIVE_TOP_REQUIRED:
        if key not in data:
            problems.append("최상위 '%s' 누락" % key)
    if data.get("year") != ARCHIVE_START.year:
        problems.append("year 는 2026 이어야 합니다(%r)" % data.get("year"))
    categories = [c.get("key") for c in (data.get("categories") or []) if isinstance(c, dict)]
    if sorted(categories) != sorted(ARCHIVE_CATEGORIES):
        problems.append("categories 키가 %r 입니다(기대 %r)" % (
            categories, list(ARCHIVE_CATEGORY_ORDER)))
    items = data.get("items") or []
    if not items:
        problems.append("items 가 비어 있습니다")
    seen_ids = set()
    for index, entry in enumerate(items):
        if not isinstance(entry, dict):
            problems.append("items[%d] 가 객체가 아닙니다" % index)
            continue
        label = entry.get("id") or "items[%d]" % index
        for problem in archive_item_problems(entry, check_image_file):
            problems.append("%s: %s" % (label, problem))
        if entry.get("id") in seen_ids:
            problems.append("id 중복: %s" % entry.get("id"))
        seen_ids.add(entry.get("id"))
    return problems


def archive_merge_data(data, entries, today: date = None, check_image_file: bool = True):
    """확정 스키마 항목을 archive.json 데이터에 append-only 로 병합한다.

    - 같은 id 가 이미 있으면 건너뛴다(기존 항목은 절대 덮어쓰지 않는다).
    - archive_item_problems() 를 통과하지 못한 항목은 넣지 않는다(미완성 후보를 본체에 넣지 않음).
    - 항목이 실제로 추가됐을 때만 updated·checkline 을 오늘 날짜로 갱신한다.
    반환: (병합된 데이터, 추가된 id 목록, 건너뛴 (id, 이유) 목록)
    """
    merged = dict(data or {})
    items = [entry for entry in (merged.get("items") or []) if isinstance(entry, dict)]
    ids = {entry.get("id") for entry in items}
    added, skipped = [], []
    for raw in entries or []:
        entry = archive_entry(raw) if isinstance(raw, dict) else raw
        entry_id = (entry or {}).get("id") if isinstance(entry, dict) else ""
        if not entry_id:
            skipped.append(("<id 없음>", "id 가 없습니다"))
            continue
        if entry_id in ids:
            skipped.append((entry_id, "이미 있는 id — 기존 항목 보존"))
            continue
        problems = archive_item_problems(entry, check_image_file)
        if problems:
            skipped.append((entry_id, "; ".join(problems[:3])))
            continue
        items.append(entry)
        ids.add(entry_id)
        added.append(entry_id)
    if added:
        items.sort(key=lambda entry: str(entry.get("date") or ""), reverse=True)
        stamp = today or now().date()
        merged["updated"] = stamp.isoformat()
        merged["checkline"] = "%s 확인 기준" % stamp.strftime("%Y.%m.%d")
    merged["items"] = items
    return merged, added, skipped


def write_archive_candidates(rows, base: date, source: str = "collect_news.py", suffix: str = None):
    """확정 스키마 후보 JSON(daily/YYYY-MM-DD-archive-candidates.json)을 쓴다.

    items = 확정 스키마 12필드(+related·fit) 그대로 · pending = 아직 못 채운 필드 목록.
    """
    payload = {
        "schema_version": ARCHIVE_SCHEMA_VERSION,
        "schema_status": ARCHIVE_SCHEMA_STATUS,
        "archive_path": ARCHIVE_PATH,
        "build_script": ARCHIVE_BUILD_SCRIPT,
        "site": ARCHIVE_SITE,
        "base_date": base.isoformat(),
        "generated_at": now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": source,
        "schema": {
            "top_level": list(ARCHIVE_TOP_KEYS),
            "item_fields": list(ARCHIVE_ITEM_FIELDS),
            "item_optional": list(ARCHIVE_ITEM_OPTIONAL),
            "categories": dict(ARCHIVE_CATEGORIES),
        },
        "items": [archive_entry(row) for row in rows or []],
        "pending": [{"id": row.get("id"), "category": row.get("category"), "title": row.get("title"),
                     "missing": row.get("missing") or []}
                    for row in rows or [] if not row.get("ready")],
    }
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    path = DAILY_DIR / ("%s-%s" % (base.isoformat(), suffix or ARCHIVE_CANDIDATE_SUFFIX))
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


_ENDED_WORDS = ("판매종료", "종료")
_SOLDOUT_WORDS = ("완판", "품절")
_STATE_GUARDS = ("품절주의", "품절주의보", "품절임박", "주의")


def item_badge_state(item) -> str:
    """배지·재고 상태 문구로 'ended' / 'soldout' / '' 를 가른다.

    - '품절주의'·'품절임박' 같은 주의 배지는 판매 중이므로 상태가 아니다.
    - '완판 · 2차'처럼 다음 판매일이 앞으로 잡힌 항목은 아직 살 수 있으므로 종료가 아니다.
    - `sale_note` 는 설명문이라 쓰지 않는다("사전예약은 12.07 종료" 같은 문장이 오탐이 된다).
    """
    item = item or {}
    text = (str(item.get("badge") or "") + " " + str(item.get("stock_status") or "")).replace(" ", "")
    if any(word in text for word in _STATE_GUARDS):
        return ""
    if any(word in text for word in _ENDED_WORDS):
        return "ended"
    if any(word in text for word in _SOLDOUT_WORDS):
        return "soldout"
    return ""


def item_ended(item, today: date = None) -> bool:
    """기간 종료 여부(만료 표시 · '종료' 배지·상태 · 종료일 경과)."""
    item = item or {}
    today = today or now().date()
    if item.get("expired"):
        return True
    if item_badge_state(item) == "ended":
        return True
    end = item_end_date(item)
    return bool(end and end < today)


def item_soldout(item, today: date = None) -> bool:
    """품절·완판(일시품절 포함) 여부 — 종료가 아니면서 지금 살 수 없는 상태."""
    item = item or {}
    today = today or now().date()
    if item_badge_state(item) != "soldout":
        return False
    dday = item.get("dday") or {}
    if dday.get("type") == "upcoming" and str(dday.get("from") or "") > today.isoformat():
        return False  # 2차·추가 판매 예정 → 아직 판매 전
    return True


def registration_report(items, today: date = None) -> dict:
    """등록 품질 게이트 · 홈 상단 밀도 · 하단 이동 대상 계산(읽기 전용, data.json 은 건드리지 않는다).

    - top   : 세 요소를 모두 통과했고, 기간이 끝나지 않았으며, 품절이더라도 대체 구매처가 있는 항목
              (미끼용 품절템은 리셀·쿠팡 유사템 링크를 붙이면 상단에 남는다)
    - below : 게이트 미달 또는 종료·품절(대체 구매처 없음)로 상단에서 내릴 항목 — 지우지 않는다
    """
    today = today or now().date()
    top, below, by_role, by_theme = [], [], {}, {}
    for item in items or []:
        role = item_role(item)
        by_role[role] = by_role.get(role, 0) + 1
        for theme in item_season_themes(item, today):
            by_theme[theme] = by_theme.get(theme, 0) + 1
        gate = quality_gate(item)
        ended = item_ended(item, today)
        soldout = (not ended) and item_soldout(item, today)
        alternative = has_alternative_source(item)
        keep = gate["ok"] and not ended and (not soldout or alternative)
        if keep:
            top.append(item.get("id"))
            continue
        reasons = []
        if not gate["ok"]:
            reasons.append("품질 게이트 미달(%s)" % ", ".join(gate["missing"]))
        if ended:
            reasons.append("기간 종료" + (" · 대체 구매처 있음" if alternative else " · 대체 구매처 없음"))
        if soldout and not alternative:
            reasons.append("품절 · 대체 구매처 없음")
        if soldout and alternative:
            reasons.append("품절이지만 게이트 미달")
        below.append({"id": item.get("id"), "title": item.get("title"), "role": role,
                      "role_label": role_label(role), "reasons": reasons,
                      "gate": gate, "ended": ended, "soldout": soldout,
                      "alternative": alternative})
    count = len(top)
    if count > TOP_DENSITY_MAX:
        state = "정리 필요(상단 %d건 → %d건 안팎으로 내림)" % (count, TOP_DENSITY_TARGET)
    elif count < TOP_DENSITY_MIN:
        state = "보강 필요(상단 %d건 → %d건 안팎까지 상품 보강)" % (count, TOP_DENSITY_TARGET)
    else:
        state = "적정(상단 %d건 · 목표 %d±%d)" % (count, TOP_DENSITY_TARGET, TOP_DENSITY_MAX - TOP_DENSITY_TARGET)
    return {"total": len(items or []), "top": top, "top_count": count, "below": below,
            "target": TOP_DENSITY_TARGET, "state": state,
            "by_role": by_role, "by_theme": by_theme}

# 허브·인스타·문의 공식 채널 (2026-12-12 확정)
INSTAGRAM_HANDLE = "@todaykitty.kr"
INSTAGRAM_URL = "https://www.instagram.com/todaykitty.kr/"
PROFILE_LINK = "https://todaykitty.kr"
CONTACT_EMAIL = "todaykitty.kr@gmail.com"

# ---------------------------------------------------------------------------
# 직통 DM · 매니챗 키워드 (#1)
# ---------------------------------------------------------------------------
# 규칙: DM 은 메인 페이지가 아니라 '딱 그 상품 링크'만 보낸다.
#   ① 상품 affiliate_links 직링크(있으면 최우선) ② 허브 직통 URL https://todaykitty.kr/#<item_id>
# 허브 index.html 은 location.hash 로 해당 상품 모달을 열기 때문에 #<item_id> 가 바로 그 상품 화면이다.
HUB_BASE = "https://todaykitty.kr"

# 편/영역별 매니챗 키워드 분기. ManyChat 자동응답 키워드와 1:1로 맞춘다.
DM_KEYWORDS = {
    "sale": "키티",
    "popup": "팝업",
    "fandom": "화제",
    "global": "해외",
    "bestseller": "베스트",
}
# 편(piece) 단위 키워드는 편마다 달라야 ManyChat 이 어느 상품을 보낼지 고를 수 있다.
# (같은 [키티] 로 두 편이 걸리면 엉뚱한 상품이 나간다)
DM_KEYWORD_CATALOG = {
    "키티": "단일 상품 게시물 기본값(그 게시물의 아이템 1건)",
    "팝업": "팝업·전시 편",
    "베스트": "베스트셀러·상시 인기 편",
    "화제": "팬덤 화제 편",
    "해외": "일본·해외 발매 편",
    "주말": "주말 저장형(동선·재입고) 편",
}

# ---------------------------------------------------------------------------
# 팝업·브랜드 콜라보 영구 운영 규칙 (2026-12-12 확정)
# ---------------------------------------------------------------------------
#  ① 팝업·콜라보 항목은 '일정·장소'만으로 끝내지 않는다. 실제 판매 상품 세트
#     (상품명·가격·구매 링크·원본 사진)를 products[] 로 같은 항목에 연결한다.
#  ② 콜라보 상품이 5종 이상이면 한 편에 몰아 넣지 않고
#     ① 팝업·콜라보 총정리 + ② 카테고리별 특집 편으로 나눈다. 1~4종은 단일 편.
COLLAB_SPLIT_THRESHOLD = 5
COLLAB_MIN_PRODUCTS = 1
COLLAB_CATEGORY_RULES = [
    ("언더웨어", ("브라", "브라렛", "팬티", "보이쇼츠", "언더웨어", "속옷", "브리프")),
    ("슬립·파자마", ("슬립", "파자마", "잠옷", "홈웨어")),
    ("라운지웨어", ("라운지", "가운", "로브")),
    ("수영복", ("수영복", "비키니", "스윔")),
    ("파우치·가방", ("파우치", "가방", "백", "쇼퍼", "에코백")),
    ("문구·리빙", ("다이어리", "스티커", "문구", "텀블러", "컵", "쿠션", "인형")),
    ("키링·액세서리", ("키링", "키홀더", "참", "악세서리", "액세서리", "목걸이")),
]


def collab_category_of(name: str, declared: str = "") -> str:
    """상품명으로 콜라보 특집 카테고리를 고른다(선언값이 있으면 그것 우선)."""
    if declared:
        return declared
    low = (name or "").lower()
    for label, words in COLLAB_CATEGORY_RULES:
        if any(word in low for word in words):
            return label
    return "기타"


def collab_plan(item) -> dict:
    """팝업·콜라보 항목의 상품 세트 연결 상태와 분할 편성을 계산한다.

    반환: {size, has_products, needs_split, editions:[{category, items:[…], keyword}], missing_products}
    """
    products = [p for p in (item.get("products") or []) if isinstance(p, dict)]
    buckets = {}
    for product in products:
        category = collab_category_of(product.get("name") or "", product.get("category") or "")
        buckets.setdefault(category, []).append(product.get("id") or product.get("name"))
    needs_split = len(products) >= COLLAB_SPLIT_THRESHOLD
    editions = []
    if needs_split:
        for category, ids in buckets.items():
            editions.append({"category": category, "items": ids,
                             "keyword": "%s" % (category.replace("·", "")[:8])})
    return {
        "size": len(products),
        "has_products": len(products) >= COLLAB_MIN_PRODUCTS,
        "needs_split": needs_split,
        "editions": editions,
        "buckets": buckets,
        "missing_products": (item.get("content_type") or "") in ("popup", "bestseller") and not products,
    }

# 캐릭터/브랜드 = 관련성 필수 조건
CORE_TERMS = [
    "헬로키티", "헬로 키티", "hello kitty", "hellokitty", "산리오", "sanrio",
    "쿠로미", "마이멜로디", "시나모롤", "포챠코", "폼폼푸린", "리틀트윈스타",
    "배드바츠마루", "구데타마", "요시킷티", "키티",
    "ハローキティ", "サンリオ",
]
# 마켓 상품(price)은 '키티' 만으로 거르면 키티포터리·챠미키티 같은 동명 패션 브랜드가 섞인다.
# 상품에는 산리오/헬로키티를 직접 가리키는 말이 있을 때만 통과시킨다.
STRONG_CORE_TERMS = [
    "헬로키티", "헬 로 키티", "hello kitty", "hellokitty", "산리오", "sanrio",
    "쿠로미", "마이멜로디", "시나모롤", "포챠코", "폼폼푸린", "리틀트윈스타",
    "배드바츠마루", "구데타마", "요시킷티", "한교동", "치이카와",
    "ハローキティ", "サンリオ",
]
# 신상/재고/발매 신호
SIGNAL_TERMS = [
    "출시", "발매", "런칭", "오픈", "입고", "재입고", "한정", "신상", "굿즈",
    "콜라보", "기획", "팝업", "예약판매", "사전예약", "선착순", "완판", "품절",
    "구매", "판매", "후기", "실물",
]
LATER_SIGNALS = ["재입고", "완판", "품절", "후기", "실물", "2차", "추가 판매"]

# ---------------------------------------------------------------------------
# 엄격한 연관성 필터 (2026-12-13 확정 · 영구 규칙)
#   키워드가 스치듯 들어간 잡글·스팸·광고·낚시·해시태그 도배를 후보에서 뺀다.
#   판정은 strict_relevance() 하나로 모으고, to_candidate() 가 그 결과로 거른다.
# ---------------------------------------------------------------------------

# 하드 차단 — 키티·산리오와 무관한 스팸·불법 유도
SPAM_TERMS = (
    "재택알바", "부업", "고수익", "주식리딩", "텔레그램", "도박", "먹튀",
    "대출", "성인용품", "조건만남", "코인추천", "선물거래소", "불법도박",
    "카지노", "토토사이트", "출장마사지", "소액결제 현금화",
)
# 광고성 표기 — 단독으로 버리지 않고, 상품 단서(가격·판매처·신상 신호)가 없을 때만 제외
AD_MARKERS = (
    "#광고", "광고입니다", "유료광고", "협찬", "체험단", "공동구매", "공구진행",
    "공구 진행", "구매대행", "제휴마케팅", "수수료 받",
)
# 낚시성 문구 — 상품 단서가 전혀 없으면 잡글로 본다
FISHING_MARKERS = (
    "지금 클릭", "링크 클릭", "무료로 드립니다", "선착순 100명", "당첨되면",
    "댓글 이벤트 참여", "공유하고 참여", "프로필 링크 클릭",
)
# '키티'가 들어가지만 헬로키티·산리오가 아닌 동명 브랜드·일반명사
OFFBRAND_COMPOUNDS = (
    "키티포터리", "챠미키티", "charmykitty", "kitty bunny", "kittybunny",
    "키티버니", "헬로키티 아님", "헬로키티 아니",
)
# 본문 텍스트에서 가격을 읽는 정규식(쉼표 표기·원 단위)
TEXT_PRICE_RE = re.compile(r"(\d{1,3}(?:,\d{3})+|\d{3,})\s*원")
_HASHTAG_RE = re.compile(r"#[^\s#]+")


def strip_hashtags(text: str) -> str:
    """해시태그를 걷어낸 본문(해시태그만 붙인 도배 글을 가려내기 위한 것)."""
    return _HASHTAG_RE.sub(" ", text or "").strip()


def hashtag_count(text: str) -> int:
    return len(_HASHTAG_RE.findall(text or ""))


def text_price(text: str) -> str:
    """본문에서 첫 '12,000원' 꼴을 뽑는다(없으면 빈 문자열)."""
    match = TEXT_PRICE_RE.search(text or "")
    return (match.group(0).replace(" ", "") if match else "")


def strict_relevance(title: str, summary: str, kind: str = "news", content_type: str = "") -> dict:
    """엄격 연관성 판정 — ok 인 것만 콘텐츠 후보로 올린다.

    반환: {"ok": bool, "reason": reason, "flags": [...]}
      reason: keep / spam / offbrand / hashtag_only / ad / fishing
      flags : 광고·낚시 표기가 있었지만 상품 단서가 있어 살린 경우("ad"·"fishing")를 남긴다
             (검수자가 "광고성"임을 알고 카드·캡션에서 대가성 고지를 확인한다)
    """
    title = clean_text(title or "")
    summary = clean_text(summary or "")
    blob = (title + " " + summary).strip()
    low = blob.lower()
    if not low:
        return {"ok": False, "reason": "offtopic", "flags": []}
    for term in SPAM_TERMS:
        if term in low:
            return {"ok": False, "reason": "spam", "flags": [term]}
    for term in OFFBRAND_COMPOUNDS:
        if term in low:
            return {"ok": False, "reason": "offbrand", "flags": [term]}
    # 해시태그 도배: 해시태그를 걷어낸 본문에 키티·산리오가 없으면 잡글이다.
    body = strip_hashtags(blob)
    body_low = body.lower()
    if not any(term.lower() in body_low for term in CORE_TERMS):
        if hashtag_count(blob) >= 3:
            return {"ok": False, "reason": "hashtag_only", "flags": ["해시태그만"]}
        if body != blob:
            # 본문이 비고 해시태그만 있는 짧은 글
            return {"ok": False, "reason": "hashtag_only", "flags": ["해시태그만"]}
    # 광고·낚시: 상품 단서(신상 신호·가격·판매처)가 있을 때만 살리고 flags 로 표시만 한다.
    ad_hits = [m for m in AD_MARKERS if m.lower() in low]
    fishing_hits = [m for m in FISHING_MARKERS if m.lower() in low]
    if ad_hits or fishing_hits:
        evidence = (any(sig in blob for sig in STRONG_SIGNALS)
                    or bool(TEXT_PRICE_RE.search(blob))
                    or bool(guess_store(title, summary)))
        if not evidence:
            return {"ok": False, "reason": "ad" if ad_hits else "fishing",
                    "flags": ad_hits + fishing_hits}
    flags = []
    if ad_hits:
        flags.append("ad")
    if fishing_hits:
        flags.append("fishing")
    return {"ok": True, "reason": "keep", "flags": flags}


# 판매처 별칭은 정규식으로 찾는다.
#  - 'cu' 처럼 짧은 영문 약어가 focus / cut / product 안에서 걸리는 오탐을 막으려고 영숫자 경계를 요구한다.
#  - '크림' 은 화장품(수분 크림)·디저트(생크림)와 겹치므로 리셀 맥락이 같이 있을 때만 KREAM 으로 본다.
STORE_HINTS = [
    ("세븐일레븐", [r"세븐일레븐", r"7[\s\-]?eleven", r"7-11", r"\b711\b", r"세븐앱", r"코리아세븐"]),
    ("CU", [r"(?<![a-z0-9])cu(?![a-z0-9])", r"포켓\s?cu", r"bgf\s?(?:리테일|retail)"]),
    ("GS25", [r"(?<![a-z0-9])gs\s?25(?![a-z0-9])", r"우리동네\s?gs"]),
    ("이마트24", [r"이마트\s?24", r"emart\s?24"]),
    ("스타벅스", [r"스타벅스", r"starbucks", r"스벅"]),
    ("올리브영", [r"올리브영", r"olive\s?young", r"올영"]),
    ("다이소", [r"다이소", r"daiso"]),
    ("무신사", [r"무신사", r"musinsa"]),
    ("KREAM", [r"(?<![a-z])kream(?![a-z])",
               r"크림\s?(?:거래|최저가|경매|리셀|앱|에서|마켓)",
               r"크림\s?\(?kream"]),
    ("컬리", [r"컬리", r"kurly"]),
    # 2026-12-12 확장 5곳(확정 운영 설계). 오탐 방지 규칙은 기존과 동일하게 정규식으로 좁혔다.
    #  - 29CM: 소문자 '29cm'는 인형 키·가로 길이 같은 치수 표기라 대문자 표기만 인정
    #    (국내 보도는 모두 '29CM'). STORE_HINT_GUARDS 가 치수 문맥을 한 번 더 거른다.
    #  - 에이블리: 플랫폼명이 상품명에 그대로 붙어 제목에서 잡힌다.
    #  - 카카오톡 선물하기: '선물하기'만으로 찾으면 네이버·쿠팡 선물하기·'선물하기 좋은'까지
    #    걸리므로 카카오/카톡/톡 표기가 붙은 형태만 인정.
    #  - 산리오 코리아: 공식 사업 주체명('산리오코리아' 붙여쓰기도 인정).
    #  - 텐바이텐: '10x10'은 격자·치수 표기와 겹쳐서 STORE_HINT_GUARDS 로 거른다.
    ("29CM", [r"(?<![0-9A-Za-z])(?-i:29\s?CM)(?![A-Za-z0-9])"]),
    ("에이블리", [r"에이블리", r"(?<![a-z])ably(?![a-z])"]),
    ("카카오톡 선물하기", [r"카카오톡\s?선물하기", r"카카오\s?선물하기", r"카톡\s?선물하기",
                          r"톡선물하기", r"톡\s?어필리에이트"]),
    ("산리오 코리아", [r"산리오\s?코리아", r"sanrio\s?korea"]),
    ("텐바이텐", [r"텐바이텐", r"tenbyten",
                  r"(?<![0-9A-Za-z])10\s?[xX×]\s?10(?![0-9A-Za-z])"]),
    # 2026-12-13 확장 10곳(오늘의집 큐레이터 · 링크프라이스 승인 머천트).
    #  - 오늘의집: 홈리빙 플랫폼명. '오늘의 집' 띄어쓰기와 도메인 표기도 인정.
    #  - G마켓: 국내 보도는 'G마켓'·'지마켓' 혼용. 영문 gmarket 은 영숫자 경계를 요구.
    #  - 옥션: 'auction' 은 영문 일반명사와 겹쳐서 '옥션'·'auction.co.kr' 표기만 인정.
    #  - 롯데온: '롯데ON'·'롯데온' 둘 다(기존 '롯데'(마트·리아·월드)와 별도 판매처로 둔다).
    #  - 토스쇼핑: '토스'만으로는 간편결제·증권 기사가 몰려서 '토스쇼핑' 표기만 인정.
    ("오늘의집", [r"오늘의\s?집", r"ohou\.se"]),
    ("G마켓", [r"G마켓", r"지마켓", r"(?<![a-z])gmarket(?![a-z])"]),
    ("옥션", [r"옥션", r"auction\.co\.kr"]),
    ("롯데온", [r"롯데\s?on", r"롯데온"]),
    ("토스쇼핑", [r"토스\s?쇼핑"]),
    ("예스24", [r"예스\s?24", r"yes24"]),
    ("교보문고", [r"교보문고", r"kyobo"]),
    ("더블유컨셉", [r"더블유컨셉", r"w\s?컨셉", r"wconcept"]),
    ("CJ더마켓", [r"cj\s?더마켓", r"cjthemarket"]),
    ("클룩", [r"클룩", r"klook"]),
    ("파파존스", [r"파파존스", r"papa\s?john"]),
    ("도미노피자", [r"도미노"]),
    ("던킨", [r"던킨", r"dunkin"]),
    ("배스킨라빈스", [r"배스킨", r"베라", r"baskin"]),
    ("메가커피", [r"메가커피", r"메가엠지씨"]),
    ("컴포즈커피", [r"컴포즈"]),
    ("투썸", [r"투썸"]),
    ("이디야", [r"이디야"]),
    ("파리바게뜨", [r"파리바게뜨"]),
    ("뚜레쥬르", [r"뚜레쥬르"]),
    ("롯데", [r"롯데마트", r"롯데리아", r"롯데월드"]),
    ("이마트", [r"이마트"]),
    ("홈플러스", [r"홈플러스"]),
]

# 네이버 쇼핑의 '몰 이름(mallName)' → 판매처. 실제 응답으로 확인한 몰 이름만 넣는다.
# (네이버 쇼핑에 자사 몰 상품이 노출되는 판매처: 올리브영 · 다이소몰 · 무신사 · 컬리 · 29CM · ABLY)
STORE_MALL_ALIASES = [
    ("올리브영", "올리브영"),
    ("올리브영온라인몰", "올리브영"),
    ("다이소몰", "다이소"),
    ("다이소", "다이소"),
    ("무신사", "무신사"),
    ("무신사스토어", "무신사"),
    ("컬리", "컬리"),
    ("마켓컬리", "컬리"),
    ("뷰티컬리", "컬리"),
    ("29cm", "29CM"),        # 2026-12-12 네이버 쇼핑 응답에서 몰명 '29CM' 확인
    ("ably", "에이블리"),      # 같은 응답에서 에이블리 몰명 'ABLY' 확인
    ("스타벅스", "스타벅스"),
    ("세븐일레븐", "세븐일레븐"),
    ("gs25", "GS25"),
    ("cu", "CU"),
    ("kream", "KREAM"),
    ("크림", "KREAM"),
    # 2026-12-13 확장 — 네이버 쇼핑 응답에서 실제로 확인한 몰 이름만 넣었다(실측 2026-12-13).
    ("오늘의집", "오늘의집"),
    ("g마켓", "G마켓"),
    ("옥션", "옥션"),
    ("롯데on", "롯데온"),
    ("예스24", "예스24"),
    ("더블유컨셉", "더블유컨셉"),
    ("w컨셉", "더블유컨셉"),
    ("클룩", "클룩"),
]

# 판매처명과 치수 표기가 같은 문자열인 경우(29cm·10x10)를 가르는 문맥.
#  - '높이 29cm', '크기 10x10', '29cm × 20cm' 같은 표기는 판매처가 아니다.
_MEASURE_WORDS = ("높이", "가로", "세로", "폭", "길이", "지름", "사이즈", "크기",
                  "두께", "무게", "용량", "면적")


def looks_like_measure(text: str, match) -> bool:
    """정규식이 잡은 문자열이 치수 표기인지 본다(True = 판매처명으로 보지 않음)."""
    before = text[max(0, match.start() - 8):match.start()]
    if any(word in before for word in _MEASURE_WORDS):
        return True
    after = text[match.end():match.end() + 4]
    return bool(re.match(r"\s*[×xX*]\s*\d", after))


STORE_HINT_GUARDS = {
    "29CM": looks_like_measure,
    "텐바이텐": looks_like_measure,
}


def hint_in(name: str, patterns, text: str) -> bool:
    """판매처 별칭 정규식이 텍스트에 있는지(오탐 가드 포함)."""
    guard = STORE_HINT_GUARDS.get(name)
    for pat in patterns:
        for match in re.finditer(pat, text, re.I):
            if guard and guard(text, match):
                continue
            return True
    return False

# ---------------------------------------------------------------------------
# 인스타그램 핵심 계정 18곳 모니터링 (2026-12-13 확정 · 영구 규칙)
#   - 실제 접근 테스트: 2026-12-13 익명(비로그인) 브라우저로 18곳 전부 프로필 헤더·최근 게시물
#     12건 그리드·게시물 상세(캡션·게시일·좋아요·댓글)까지 열람 확인. 로그인 벽·404·비공개 없음.
#   - 종합 계정(aggregate)은 키티·산리오 관련 게시물만 선별한다(ig_relevance).
# ---------------------------------------------------------------------------

IG_WATCH_VERIFIED_AT = "2026-12-13"
IG_PROFILE_URL = "https://www.instagram.com/%s/"
IG_GROUP_LABELS = {
    "official": "공식(8)",
    "kr_goods": "한국 굿즈·큐레이션(5)",
    "creator": "밈·컬렉터(5)",
}
IG_GROUP_ORDER = ("official", "kr_goods", "creator")
IG_SCOPE_KITTY = "kitty"          # 계정 자체가 키티·산리오 전문 → 게시물 전체를 참고
IG_SCOPE_AGGREGATE = "aggregate"  # 종합 계정 → 본문에 키티·산리오가 있는 게시물만 선별
IG_SCOPE_LABELS = {IG_SCOPE_KITTY: "전문", IG_SCOPE_AGGREGATE: "종합(선별)"}
IG_ACCOUNTS_SUFFIX = "ig-accounts.md"
IG_PLAN_SUFFIX = "ig-plan.md"
IG_COLLECTED_SUFFIX = "ig.json"
IG_ARCHIVE_SUFFIX = "ig-archive-candidates.json"

IG_WATCH_ACCOUNTS = [
    # ── 공식 8 ─────────────────────────────────────────────────────────
    {"handle": "sanrio_kr", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "산리오코리아 한국어공식", "followers": "34.8만",
     "note": "국내 공식 공지 1차. 헬로키티 한국어공식(@hellokitty_korea) 안내 계정"},
    {"handle": "hellokitty_korea", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "헬로키티 한국어공식", "followers": "7.6만",
     "note": "국내 헬로키티 공식. 신상·콜라보·팝업 공지"},
    {"handle": "sanrio", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "Sanrio 글로벌 공식", "followers": "391만",
     "note": "글로벌 신상·콜라보 1차. 해외 발매·캠페인"},
    {"handle": "hellokitty", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "Hello Kitty 글로벌 공식", "followers": "638.4만",
     "note": "글로벌 캐릭터 공식. 콜라보·캠페인"},
    {"handle": "sanrio_q_official", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "Sanrio Q (산리오캐릭터즈 '물음표 상점')", "followers": "9,853",
     "note": "팝업 전용 계정. 팝업 일정·한정 굿즈"},
    {"handle": "hellokittyislandkr", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "헬로키티아일랜드", "followers": "6,931",
     "note": "국내 공식 온라인몰 계정(hellokittyisland.co.kr). 신상·재입고"},
    {"handle": "sanrio_lovers_club", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "산리오 러버스 클럽", "followers": "6.4만",
     "note": "국내 오프라인 매장 채널. 입고·이벤트·매장 한정"},
    {"handle": "hkac_kr", "group": "official", "scope": IG_SCOPE_KITTY,
     "name": "헬로키티 애플카페", "followers": "7,337",
     "note": "헬로키티 애플카페 매장 계정. 메뉴·굿즈·현장 소식"},
    # ── 한국 굿즈·큐레이션 5 ────────────────────────────────────────────
    {"handle": "7elevenkorea", "group": "kr_goods", "scope": IG_SCOPE_AGGREGATE,
     "name": "세븐일레븐 코리아", "followers": "67.2만",
     "note": "편의점 신상·콜라보. 키티·산리오 게시물만 선별"},
    {"handle": "your10x10", "group": "kr_goods", "scope": IG_SCOPE_AGGREGATE,
     "name": "텐바이텐", "followers": "19.5만",
     "note": "문구·잡화 큐레이션. 키티·산리오 굿즈 게시물만"},
    {"handle": "johee_show", "group": "kr_goods", "scope": IG_SCOPE_KITTY,
     "name": "조히 | 키티컬렉터", "followers": "2.8만",
     "note": "국내 키티 컬렉터. 실물·득템·한정 소식"},
    {"handle": "heenatz", "group": "kr_goods", "scope": IG_SCOPE_AGGREGATE,
     "name": "히나츠 잡화점", "followers": "9,325",
     "note": "캐릭터 잡화점(오프라인+온라인 구매). 키티 관련 입고만"},
    {"handle": "tsukino._neko", "group": "kr_goods", "scope": IG_SCOPE_AGGREGATE,
     "name": "츠키노네코", "followers": "1만",
     "note": "가챠·피규어샵(스마트스토어). 키티 가챠·피규어만"},
    # ── 밈·컬렉터 5 ───────────────────────────────────────────────────
    {"handle": "prom.pudding", "group": "creator", "scope": IG_SCOPE_AGGREGATE,
     "name": "프롬푸딩 | AI 매거진", "followers": "12.6만",
     "note": "AI 프롬프트 매거진. 키티·산리오 밈·프사 게시물만"},
    {"handle": "umeekitty", "group": "creator", "scope": IG_SCOPE_KITTY,
     "name": "Umê Kitty", "followers": "25.5만",
     "note": "해외(베트남) 키티 굿즈 오더 계정. 해외 신상·실물"},
    {"handle": "mcmkitty", "group": "creator", "scope": IG_SCOPE_KITTY,
     "name": "MONICA · Hello Kitty Collector", "followers": "10.2만",
     "note": "미국 컬렉터. 신상 실물·매장 발견"},
    {"handle": "hk.fairyy", "group": "creator", "scope": IG_SCOPE_KITTY,
     "name": "Marlene (hk.fairyy)", "followers": "7.3만",
     "note": "미국 컬렉터. all things Hello Kitty"},
    {"handle": "arizona_hello_kitty_club", "group": "creator", "scope": IG_SCOPE_KITTY,
     "name": "Arizona Hello Kitty Club", "followers": "1.3만",
     "note": "미국 애리조나 키티 클럽. 밈·오프라인 이벤트·한정 드롭"},
]

# 회차 확인 순서 — action.md · README.md · --ig-plan 이 같은 절차를 싣는다.
IG_CHECK_STEPS = (
    "① 계정 URL을 열어 프로필 헤더(이름·팔로워·소개) 확인 — 18곳 모두 비로그인으로 열람됨",
    "② 최근 게시물 그리드 12건까지 확인(비로그인 노출 범위). 커버·날짜로 이번 회차 신규만 추린다",
    "③ 후보 게시물은 상세 URL(/p/<shortcode>/)로 열어 캡션·게시일·좋아요·댓글 수를 읽는다",
    "④ 종합 계정은 게시물 본문(해시태그 제외)에 헬로키티·산리오 + 상품/팝업/밈 단서가 있을 때만 채택",
    "⑤ 잡글·스팸·광고·낚시·해시태그 도배는 strict_relevance() 기준으로 제외",
    "⑥ 채택분은 JSON으로 모아 `--ig-ingest` 로 collected 큐 + 아카이브 후보에 적재",
)

IG_REFLECT_RULES = (
    "콘텐츠: 채택분은 카드뉴스·릴스 편성 후보로 올린다(비상품 밈도 단독 편)",
    "사이트 상품: 신상·판매처 링크·가격·이미지가 확인된 건은 data.json 상품 후보로 등록(--ig-ingest --apply) — 이미 있는 상품(id·링크·제목·같은 판매처+가격)은 자동 제외",
    "아카이브: 2026년 이후 신상 키티·콜라보·팝업·바이럴 밈은 daily/<날짜>-ig-archive-candidates.json 에 12필드로 적재",
    "미확인 값은 비워 둔다(가격·이미지·도슨트). 채워지지 않은 건은 발행·병합하지 않는다",
)


def ig_group_label(group: str) -> str:
    return IG_GROUP_LABELS.get(group, group or "")


def ig_scope_label(scope: str) -> str:
    return IG_SCOPE_LABELS.get(scope, scope or "")


def ig_account(handle: str):
    """핸들 하나를 감시 목록에서 찾는다(@·대소문자 무시). 없으면 None."""
    key = (handle or "").strip().lstrip("@").lower()
    for account in IG_WATCH_ACCOUNTS:
        if account["handle"].lower() == key:
            return dict(account)
    return None


def ig_accounts(group: str = "", scope: str = ""):
    rows = [dict(account) for account in IG_WATCH_ACCOUNTS]
    if group:
        rows = [row for row in rows if row.get("group") == group]
    if scope:
        rows = [row for row in rows if row.get("scope") == scope]
    return rows


def ig_profile_url(handle: str) -> str:
    return IG_PROFILE_URL % (handle or "").strip().lstrip("@")


def ig_aggregate_handles():
    return [account["handle"] for account in IG_WATCH_ACCOUNTS
            if account.get("scope") == IG_SCOPE_AGGREGATE]


def ig_relevance(handle: str, text: str):
    """인스타 게시물 하나가 이 계정 기준으로 채택 대상인지 판정한다.

    반환 (bool, reason). 전문 계정은 본문에 키티·산리오가 있으면 통과,
    종합 계정은 본문(해시태그 제외)에 강한 코어(헬로키티·산리오·쿠로미…)와
    상품/팝업/밈 단서가 모두 있어야 통과한다.
    """
    account = ig_account(handle) or {}
    scope = account.get("scope") or IG_SCOPE_KITTY
    text = clean_text(text or "")
    if not text:
        return False, "empty"
    strict = strict_relevance(text, "", "social")
    if not strict["ok"]:
        return False, strict["reason"]
    body = strip_hashtags(text).lower()
    # 종합 계정의 '강한 코어' 판정: 헬로키티·산리오·쿠로미… 또는 단독 '키티'.
    #  - 상품 제목(price)과 달리 게시물 캡션은 '키티'만 써도 헬로키티를 가리키는 경우가 대부분이고,
    #    동명 브랜드(키티포터리·챠미키티)는 OFFBRAND_COMPOUNDS 단계에서 이미 걸러진다.
    strong = any(term.lower() in body for term in STRONG_CORE_TERMS) or "키티" in body
    core = any(term.lower() in body for term in CORE_TERMS)
    if scope == IG_SCOPE_AGGREGATE:
        if not strong:
            return False, "aggregate_no_strong_core"
        if not any(signal in text for signal in SIGNAL_TERMS) and not any(
                word in text for word in ("밈", "짤", "챌린지", "프사", "인형", "키링")):
            return False, "aggregate_no_signal"
        return True, "aggregate_filtered"
    if core:
        return True, "kitty_account"
    return False, "off_character"


def ig_content_type_for(text: str) -> str:
    """게시물 본문으로 수집 영역을 정한다(팝업 > 밈 > 해외 > 세일)."""
    text = text or ""
    if any(word in text for word in ("팝업", "팝업스토어", "전시", "오픈런")):
        return "popup"
    if any(word in text for word in ("밈", "짤", "챌린지", "프사", "리액션")):
        return "fandom"
    if any(word in text for word in ("일본", "해외", "엔화", "발매", "현지")):
        return "global"
    return "sale"


def ig_title_for(text: str, limit: int = 60) -> str:
    """캡션 첫 줄·첫 문장으로 카드 후보 제목을 만든다(원문 그대로, 새로 쓰지 않는다)."""
    text = clean_text(text or "")
    first = re.split(r"[\n。!?…]", text)[0].strip()
    if not first:
        first = text
    first = strip_hashtags(first).strip()
    return first[:limit].rstrip()


def ig_posts_to_rows(posts, base: date = None):
    """인스타에서 확인한 게시물 목록 → 채택 rows / 제외 목록.

    입력 게시물: {handle, url, caption(or text), published(YYYY-MM-DD), likes?, comments?, image?}
    채택 row: handle·group·scope·title·caption·published·content_type·price·store·url·likes·comments
    """
    base = base or now().date()
    rows, rejected = [], []
    for post in posts or []:
        if not isinstance(post, dict):
            continue
        handle = (post.get("handle") or "").strip().lstrip("@")
        url = (post.get("url") or post.get("link") or "").strip()
        caption = clean_text(post.get("caption") or post.get("text") or "")
        if not handle or not url:
            rejected.append({"handle": handle, "url": url, "reason": "missing_handle_or_url"})
            continue
        ok, reason = ig_relevance(handle, caption)
        if not ok:
            rejected.append({"handle": handle, "url": url, "title": ig_title_for(caption, 40),
                             "reason": reason})
            continue
        account = ig_account(handle) or {"group": "unwatched", "scope": IG_SCOPE_KITTY, "name": ""}
        title = ig_title_for(caption)
        content_type = ig_content_type_for(caption)
        published = (post.get("published") or "").strip()[:10]
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", published):
            published = base.isoformat()
        rows.append({
            "handle": handle,
            "group": account.get("group", "unwatched"),
            "scope": account.get("scope", IG_SCOPE_KITTY),
            "name": account.get("name", ""),
            "url": url,
            "title": title,
            "caption": caption,
            "published": published,
            "content_type": content_type,
            "price": text_price(caption),
            "store": post.get("store") or guess_store(title, caption),
            "image": (post.get("image") or "").strip(),
            "likes": post.get("likes"),
            "comments": post.get("comments"),
            "relevance": reason,
        })
    return rows, rejected


def ig_rows_to_candidates(rows, base: date = None):
    """채택 rows 를 collected 큐 후보(to_candidate 경로)로 바꾼다(같은 엄격 필터를 다시 탄다)."""
    base = base or now().date()
    ctx = {"base_date": base, "timeout": 10.0, "popup_scan": 0}
    candidates, rejected = [], []
    for row in rows or []:
        raw = {
            "title": row.get("title") or "",
            "summary": row.get("caption") or "",
            "link": row.get("url") or "",
            "press": "@%s" % row.get("handle", ""),
            "kind": "social",
            "content_type": row.get("content_type") or "sale",
            "published": row.get("published"),
            "price_value": int(re.sub(r"[^0-9]", "", row.get("price") or "0") or 0),
            "image": row.get("image") or "",
        }
        cand, why = to_candidate(raw, "instagram_%s" % row.get("handle", ""), ctx)
        if not cand:
            rejected.append({"handle": row.get("handle"), "url": row.get("url"), "reason": why})
            continue
        cand["handle"] = row.get("handle")
        cand["ig_group"] = row.get("group")
        cand["ig_scope"] = row.get("scope")
        cand["likes"] = row.get("likes")
        cand["comments"] = row.get("comments")
        cand["ig_relevance"] = row.get("relevance")
        candidates.append(cand)
    return candidates, rejected


def ig_dedupe_against_data(candidates, data_items):
    """인스타 후보를 data.json 과 대조해 이미 있는 상품·같은 사건을 걷어낸다.

    - id·링크·**제목 일치**·**같은 판매처+같은 가격**(다른 제목으로 다시 올라온 같은 상품)
    - 제목 유사도(title~ 0.88·bigram 0.40)는 쓰지 않는다: 인스타 캡션은 짧아서
      '헬로키티 키링' 같은 다른 신상까지 중복으로 걷어낼 위험이 크다.
    """
    ids, links, titles = build_dedupe_index(data_items or [])
    titles = set(titles)
    seen_links, seen_titles = set(), set()
    kept, dropped = [], []
    for cand in candidates or []:
        if cand.get("id") in ids:
            dropped.append({"id": cand.get("id"), "reason": "duplicate_id"})
            continue
        lkey = link_key(cand.get("link", ""), cand.get("source_kind", ""))
        if lkey and (lkey in links or lkey in seen_links):
            dropped.append({"id": cand.get("id"), "reason": "duplicate_link"})
            continue
        title_key = norm_text(cand.get("title") or "")
        if title_key and (title_key in titles or title_key in seen_titles):
            dropped.append({"id": cand.get("id"), "reason": "duplicate_title"})
            continue
        same = next((item for item in (data_items or [])
                     if cand.get("store") and cand.get("price")
                     and item.get("store") == cand.get("store")
                     and item.get("price") == cand.get("price")), None)
        if same:
            dropped.append({"id": cand.get("id"), "reason": "duplicate_store_price",
                            "same": same.get("id")})
            continue
        if lkey:
            seen_links.add(lkey)
        if title_key:
            seen_titles.add(title_key)
        kept.append(cand)
    return kept, dropped


def ig_merge_eligible(cand) -> bool:
    """인스타 신호가 data.json 상품으로 바로 등록될 조건 — 신상·판매처·가격·이미지·원문 링크가 모두 확인된 건.

    하나라도 비면 상품으로 등록하지 않고 후보 큐에만 남긴다(100% 팩트).
    """
    return bool(cand.get("handle")) and bool(cand.get("price")) and bool(cand.get("store")) \
        and bool(cand.get("image")) and bool(cand.get("link")) \
        and (cand.get("content_type") or "sale") in ("sale", "bestseller")


CATEGORY_RULES = [
    ("카페·푸드", ["스타벅스", "카페", "디저트", "케이크", "커피", "빵", "베이커리",
                  "아이스크림", "젤리", "음료", "티라미수", "마카롱", "도넛"]),
    ("뷰티·리빙", ["올리브영", "화장품", "토너", "크림", "세럼", "뷰티", "리빙",
                  "파우치", "쿠션", "립", "샴푸", "방향제", "주방", "침구", "텀블러"]),
    ("편의점·마트", ["세븐일레븐", "cu", "gs25", "이마트24", "편의점", "마트"]),
]

PHASE_ORDER = {"D-Day": 0, "D-N": 1, "D+N": 2, "unknown": 3}

REQUIRED_ITEM_KEYS = ("id", "title", "category", "date")

# ---------------------------------------------------------------------------
# 유틸
# ---------------------------------------------------------------------------

def now() -> datetime:
    return datetime.now(TZ)


class RateLimiter:
    """호스트별 최소 간격을 두어 같은 사이트에 연속 요청을 몰아 보내지 않는다."""

    def __init__(self, min_interval: float = 1.2):
        self.min_interval = min_interval
        self._last: dict[str, float] = {}

    def wait(self, url: str) -> None:
        host = urllib.parse.urlsplit(url).netloc
        last = self._last.get(host)
        if last is not None:
            delta = time.time() - last
            if delta < self.min_interval:
                time.sleep(self.min_interval - delta)
        self._last[host] = time.time()


LIMITER = RateLimiter()


def http_get(url: str, timeout: float = 15.0, retries: int = 1):
    """(status, text, error) 반환. 예외를 밖으로 던지지 않는다."""
    last_err = None
    for attempt in range(retries + 1):
        LIMITER.wait(url)
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding", "").lower() == "gzip":
                    try:
                        raw = gzip.decompress(raw)
                    except OSError:
                        pass
                charset = resp.headers.get_content_charset() or "utf-8"
                try:
                    text = raw.decode(charset, errors="replace")
                except LookupError:
                    text = raw.decode("utf-8", errors="replace")
                return resp.status, text, None
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read().decode("utf-8", errors="replace")[:400]
            except Exception:  # noqa: BLE001
                pass
            return exc.code, body, "HTTP %s" % exc.code
        except Exception as exc:  # noqa: BLE001 - 네트워크·TLS·타임아웃 전부 기록만
            last_err = "%s: %s" % (type(exc).__name__, exc)
            if attempt < retries:
                time.sleep(1.5)
                continue
            return 0, "", last_err
    return 0, "", last_err


def clean_text(value: str) -> str:
    value = html_lib.unescape(value or "")
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def norm_text(value: str) -> str:
    value = clean_text(value).lower()
    value = re.sub(r"[\[\](){}<>\"'“”‘’·,.\-–—:;!?/\\|~`^*_+=#@%&]", "", value)
    value = re.sub(r"\s+", "", value)
    return value


def norm_link(url: str) -> str:
    if not url:
        return ""
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return url
    host = parts.netloc.lower().replace("www.", "").replace("m.", "")
    path = parts.path.rstrip("/")
    return host + path


def link_key(url: str, kind: str = "") -> str:
    """중복 판정용 링크 키.

    뉴스·게시물은 추적 파라미터만 다른 같은 기사를 묶으려고 쿼리를 버린다(norm_link).
    마켓 상품은 상품 번호가 쿼리에만 있어서(예: 다이소몰 ?pdNo=...) 쿼리를 살려야
    서로 다른 상품이 하나로 합쳐지지 않는다.
    """
    if not url:
        return ""
    if kind != "price":
        return norm_link(url)
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return url
    host = parts.netloc.lower().replace("www.", "").replace("m.", "")
    path = parts.path.rstrip("/")
    return host + path + (("?" + parts.query) if parts.query else "")


def direct_url(item_id: str, hub: str = HUB_BASE) -> str:
    """허브 직통 URL — 그 상품 모달을 바로 연다(#<item_id>)."""
    return "%s/#%s" % (hub.rstrip("/"), urllib.parse.quote(str(item_id or ""), safe=""))


def dm_keyword_for(content_type: str, title: str = "") -> str:
    """영역별 매니챗 키워드("키티"·"팝업"·"베스트"…). DM 키워드는 대괄호 없이 저장한다."""
    return DM_KEYWORDS.get((content_type or "sale"), DM_KEYWORDS["sale"])


def dm_link_for(item, hub: str = HUB_BASE) -> str:
    """DM 으로 보낼 '딱 그 상품' 링크. 제휴 직링크가 있으면 그것, 없으면 허브 직통 URL.

    메인 페이지(todaykitty.kr)는 절대 쓰지 않는다.
    """
    links = item_affiliate_links(item) if isinstance(item, dict) else {}
    for channel in AFFILIATE_CHANNELS:
        url = (links.get(channel) or "").strip()
        if url.startswith("http"):
            return url
    return direct_url(item.get("id") if isinstance(item, dict) else "", hub)


def dm_message_for(item, hub: str = HUB_BASE) -> str:
    """직통 DM 발송 문구(고정 포맷). 링크는 내 사이트 링크 1개만 들어간다.

    제휴 직링크 연동 전에는 외부 쇼핑몰 링크를 보내지 않는다(2026-12-12 확정).
    """
    if not isinstance(item, dict):
        return ""
    keyword = item.get("dm_keyword") or dm_keyword_for(item.get("content_type"))
    head = "[%s] 요청하신 상품 링크예요" % keyword
    lines = [head, item.get("title") or ""]
    meta = " · ".join(p for p in [item.get("price") or "", item.get("store") or ""] if p)
    if meta:
        lines.append(meta)
    lines.append(dm_link_for(item, hub))
    return "\n".join(line for line in lines if line)


def dm_search_term(name: str, explicit: str = "") -> str:
    """검색창에 넣을 짧은 검색어 — 명시값 우선, 없으면 상품명 핵심어."""
    if explicit:
        return explicit
    text = re.sub(r"[\[\](){}]", " ", name or "")
    text = re.sub(r"\s+", " ", text).strip()
    words = [w for w in text.split() if len(w) > 1]
    return " ".join(words[:2]) or (name or "상품")


def dm_message_for_piece(keyword: str, products, hub_link: str, hub: str = HUB_BASE) -> str:
    """묶음·시리즈 편 DM — 내 사이트 링크 1개 + 번호·검색어 안내(필수 형식).

    외부 쇼핑몰 링크는 넣지 않는다. 들어온 뒤 사이트 검색창에서 상품명을 찾게 한다.
    """
    products = [p for p in (products or []) if isinstance(p, dict)]
    if not products:
        return "[%s] 요청하신 상품 링크예요\n%s" % (keyword, hub_link or hub)
    if len(products) == 1:
        only = products[0]
        lines = ["[%s] 요청하신 상품 링크예요" % keyword, only.get("name") or ""]
        meta = " · ".join(x for x in [only.get("price") or "", only.get("store") or ""] if x)
        if meta:
            lines.append(meta)
        lines.append(hub_link or hub)
        return "\n".join(line for line in lines if line)
    numbers = []
    for index, product in enumerate(products, 1):
        numbers.append("%02d %s" % (index, dm_search_term(product.get("name") or "",
                                                          product.get("search_term") or "")))
    return "\n".join([
        "[%s] 요청하신 상품 링크예요" % keyword,
        hub_link or hub,
        "",
        "들어오셔서 검색창에 [%s] 상품명을 검색하시면 판매처와 가격이 바로 나옵니다!" % " / ".join(numbers),
    ])


def slug_for(title: str, base_date: str) -> str:
    digest = hashlib.sha1(norm_text(title).encode("utf-8")).hexdigest()[:6]
    return "auto-%s-%s" % (base_date.replace("-", ""), digest)


def won(value) -> str:
    if value in (None, "", 0):
        return ""
    try:
        number = int(str(value).replace(",", "").replace("원", "").strip())
    except (TypeError, ValueError):
        return str(value)
    if number <= 0:
        return ""
    return "{:,}원".format(number)


def store_from_mall(mall: str) -> str:
    """네이버 쇼핑의 몰 이름(mallName)을 판매처명으로 바꿈. 모르는 몰(재판매상)은 빈 값."""
    key = norm_text(mall or "")
    if not key:
        return ""
    for alias, store in STORE_MALL_ALIASES:
        if norm_text(alias) == key:
            return store
    return ""


SENT_SPLIT_RE = re.compile(r"[.。!?…\n▲▶■◆·|]+")


def guess_store(*texts) -> str:
    """텍스트에서 판매처를 찾는다.

    1) 제목에 판매처명이 있으면 그 판매처(가장 강한 신호).
    2) 제목에 없으면, **같은 문장 안에** 판매처명과 산리오/헬로키티가 같이 있는 경우만 인정한다.
       (유통 라운드업 기사는 여러 판매처가 본문에 섞여 있어서, 단순 포함 여부로 붙이면
        "GS25가 본죽과 협업" 문장만 있는 기사에 산리오 판매처로 GS25가 붙는 오탐이 생긴다)
    3) 단서가 없으면 빈 값.
    """
    texts = [t for t in texts if t]
    if not texts:
        return ""
    for name, patterns in STORE_HINTS:
        if hint_in(name, patterns, texts[0]):
            return name
    body = " ".join(texts[1:])
    if not body:
        return ""
    sentences = [s for s in SENT_SPLIT_RE.split(body) if s.strip()]
    best, best_hits = "", 0
    for name, patterns in STORE_HINTS:
        hits = 0
        for sentence in sentences:
            if not hint_in(name, patterns, sentence):
                continue
            low = sentence.lower()
            if not any(term.lower() in low for term in STRONG_CORE_TERMS):
                continue
            hits += 1
        if hits > best_hits:
            best, best_hits = name, hits
    return best


def guess_category(*texts) -> str:
    blob = " ".join(t for t in texts if t).lower()
    for name, hints in CATEGORY_RULES:
        if any(h in blob for h in hints):
            return name
    return "굿즈"


def keyword_hits(title: str, summary: str):
    blob = (title + " " + summary).lower()
    cores = [t for t in CORE_TERMS if t.lower() in blob]
    signals = [t for t in SIGNAL_TERMS if t.lower() in blob]
    return cores, signals


# ---------------------------------------------------------------------------
# 날짜 해석 / D-N · D-Day · D+N 분류
# ---------------------------------------------------------------------------
REL_DATE_RE = re.compile(r"(\d{4})\s*[.\-/년]\s*(\d{1,2})\s*[.\-/월]\s*(\d{1,2})")
MD_DATE_RE = re.compile(r"(?<!\d)(\d{1,2})\s*월\s*(\d{1,2})\s*일")
SLASH_DATE_RE = re.compile(r"(?<!\d)(\d{1,2})\s*/\s*(\d{1,2})(?!\d)")
# '오는 23일', '이달 5일', '다음 달 3일' 처럼 월이 생략된 표현(출시 문장 옆에 있을 때만 채택)
DAY_ONLY_RE = re.compile(r"(오는|이달|금월|다음\s*달|익월|내달)\s*(\d{1,2})\s*일")
# '23일 재출시', '28일 출시' 처럼 동사가 바로 붙은 경우(과거 표현이 앞에 있으면 제외)
BARE_DAY_RE = re.compile(
    r"(?<!\d)(\d{1,2})\s*일\s*(?:에\s*)?(재출시|재입고|재판매|추가\s*판매|출시|발매|론칭|판매\s*시작)"
)
PAST_MARKERS = ["지난", "지난달", "지난주", "작년", "어제", "그제", "이전", "앞서"]
LAUNCH_VERBS = ["출시", "발매", "런칭", "오픈", "판매 시작", "판매 개시", "입고", "공개", "선보"]


def parse_release_date(title: str, summary: str, base: date):
    """제목/요약에서 '출시·발매'와 붙어 있는 날짜만 뽑는다(보도일과 혼동 방지).

    - 4자리 연도가 명시된 날짜는 그대로 신뢰한다.
    - 월/일만 있는 날짜는 기준일에서 ±180일을 넘으면 오파싱으로 보고 버린다.
    """
    text = " ".join([title or "", summary or ""])
    candidates = []

    for m in REL_DATE_RE.finditer(text):
        try:
            value = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            continue
        candidates.append((m.start(), m.end(), value, True))
    for m in MD_DATE_RE.finditer(text):
        try:
            candidates.append((m.start(), m.end(), date(base.year, int(m.group(1)), int(m.group(2))), False))
        except ValueError:
            continue
    for m in SLASH_DATE_RE.finditer(text):
        try:
            candidates.append((m.start(), m.end(), date(base.year, int(m.group(1)), int(m.group(2))), False))
        except ValueError:
            continue
    for m in DAY_ONLY_RE.finditer(text):
        word, day = m.group(1), int(m.group(2))
        month, year = base.month, base.year
        if word in ("다음 달", "다음달", "익월", "내달"):
            month += 1
            if month > 12:
                month, year = 1, year + 1
        try:
            candidates.append((m.start(), m.end(), date(year, month, day), False))
        except ValueError:
            continue
    for m in BARE_DAY_RE.finditer(text):
        before = text[max(0, m.start() - 22): m.start()]
        if any(marker in before for marker in PAST_MARKERS):
            continue  # '지난달 28일 출시' 같은 과거 서술은 일정으로 보지 않는다
        day = int(m.group(1))
        month, year = base.month, base.year
        if day < base.day:
            month += 1
            if month > 12:
                month, year = 1, year + 1
        try:
            candidates.append((m.start(), m.end(), date(year, month, day), False))
        except ValueError:
            continue

    best = None
    for start, end, value, explicit_year in candidates:
        window = text[max(0, start - 25): min(len(text), end + 25)]
        if not any(verb in window for verb in LAUNCH_VERBS):
            continue
        if not explicit_year and value < base - timedelta(days=60):
            # 12월 기사에 '1월 5일'처럼 연도가 넘어가는 경우만 다음 해로 보정
            try:
                rolled = value.replace(year=value.year + 1)
            except ValueError:
                continue
            if rolled - base <= timedelta(days=90):
                value = rolled
            else:
                continue
        limit = timedelta(days=180) if explicit_year else timedelta(days=90)
        if abs((value - base).days) > limit.days:
            continue  # 반년(월/일만 있는 날짜는 3개월) 이상 떨어진 날짜는 오파싱으로 간주
        best = value  # 가장 뒤에 나온 날짜를 최신 일정으로 본다
    return best


def classify_phase(base: date, published, release_date, text_blob: str = ""):
    """D-N / D-Day / D+N 분류와 근거(phase_basis)를 함께 돌려준다.

    - 출시일이 파싱되면 그 날짜를 기준으로 분류한다(release).
    - 출시일이 없으면 보도일 기준으로 '발매 후 경과'로만 본다(published).
      보도일만으로 D-Day(오늘 오픈)라고 단정하지 않는다.
    - '오늘 출시/오늘 오픈' 같은 표현이 있으면 D-Day로 올린다.
    """
    same_day_words = ("오늘 출시", "오늘 발매", "오늘 오픈", "금일 출시", "금일 발매", "오늘부터 판매")
    if release_date:
        delta = (release_date - base).days
        basis = "release"
    elif any(w in (text_blob or "") for w in same_day_words):
        delta = 0
        basis = "release"
    elif published:
        delta = (published - base).days
        basis = "published"
    else:
        return "unknown", None, None

    if basis == "published":
        # 보도일만 있을 때는 '발매 후 경과'(D+N)로만 본다. 미래 보도일은 사실상 없음.
        return ("D+N" if delta <= 0 else "D-N"), delta, basis
    if delta > 0:
        return "D-N", delta, basis
    if delta == 0:
        return "D-Day", 0, basis
    return "D+N", delta, basis


def parse_naver_relative(text: str, base: date):
    text = clean_text(text)
    if not text:
        return None
    if "방금" in text or "분 전" in text or "시간 전" in text:
        return base
    m = re.search(r"(\d+)\s*일\s*전", text)
    if m:
        return base - timedelta(days=int(m.group(1)))
    if "어제" in text:
        return base - timedelta(days=1)
    m = REL_DATE_RE.search(text)
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    return None


def parse_rfc822(value: str):
    if not value:
        return None
    from email.utils import parsedate_to_datetime
    try:
        return parsedate_to_datetime(value).astimezone(TZ).date()
    except Exception:  # noqa: BLE001
        return None


# ---------------------------------------------------------------------------
# 소스 1: 네이버 뉴스 검색
# ---------------------------------------------------------------------------
NAVER_NEWS_URL = "https://search.naver.com/search.naver?where=news&sort=1&query={q}"


def parse_naver_news(html: str, base: date):
    items = []
    # 네이버 뉴스 탭: <a ... href="원문" ... data-heatmap-target=".tit"><span class="…type-headline1">제목</span></a>
    # (href 속성이 data-heatmap-target 보다 앞에 오므로 앵커 태그를 통째로 잡고 href 를 따로 뽑는다)
    for match in re.finditer(r'<a[^>]+data-heatmap-target="\.tit"[^>]*>', html):
        tag = match.group(0)
        href_m = re.search(r'href="([^"]+)"', tag)
        if not href_m:
            continue
        link = html_lib.unescape(href_m.group(1))
        after = html[match.end(): match.end() + 1500]
        spans = re.findall(r'class="[^"]*sds-comps-text-type-headline1[^"]*"[^>]*>(.*?)</span>', after, re.S)
        title = clean_text(spans[0]) if spans else ""
        if not title:
            continue
        ctx_back = html[max(0, match.start() - 3500): match.start()]
        press = ""
        pm = re.findall(r'sds-comps-profile-info-title-text"[^>]*>.*?>([^<]{2,40})</span>', ctx_back, re.S)
        if pm:
            press = clean_text(pm[-1])
        rel = ""
        tm = re.findall(r'>(방금 전|어제|\d+\s*(?:분|시간|일)\s*전)<', ctx_back)
        if tm:
            rel = tm[-1]
        published = parse_naver_relative(rel, base)
        ctx_fwd = html[match.end(): match.end() + 3000]
        body_m = re.search(r'data-heatmap-target="\.body"[^>]*>(.*?)</a>', ctx_fwd, re.S)
        summary = clean_text(body_m.group(1)) if body_m else ""
        items.append({
            "title": title,
            "link": link,
            "press": press,
            "published": published.isoformat() if published else None,
            "published_raw": rel,
            "summary": summary,
            "kind": "news",
        })
    return items


def fetch_naver_news(ctx, limit: int):
    base = ctx["base_date"]
    collected, http_status, err = [], 200, None
    failed = 0
    # 시즌 테마 가중: 그 달 운영 테마(예: 12월 연말 선물·데스크테리어) 쿼리를 뒤에 덧붙인다.
    queries = queries_with_season(NAVER_NEWS_QUERIES, base)
    for query in queries:
        url = NAVER_NEWS_URL.format(q=urllib.parse.quote_plus(query))
        status, text, error = http_get(url, timeout=ctx["timeout"])
        http_status = status
        if status != 200 or not text:
            err = error or "HTTP %s" % status
            failed += 1
            continue
        parsed = parse_naver_news(text, base)
        for item in parsed:
            item["query"] = query
        collected.extend(parsed)
    return {
        "source": "naver_news",
        "label": "네이버 뉴스 검색",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": len(queries),
        "queries_failed": failed,
        "endpoint": NAVER_NEWS_URL.format(q="…"),
    }


# ---------------------------------------------------------------------------
# 소스 2: 구글 뉴스 RSS (네이버가 막힐 때 대체 경로)
# ---------------------------------------------------------------------------
GOOGLE_NEWS_URL = "https://news.google.com/rss/search?hl=ko&gl=KR&ceid=KR:ko&q={q}"


def parse_google_rss(xml: str, base: date):
    items = []
    for block in re.findall(r"<item>(.*?)</item>", xml, re.S):
        title = clean_text(re.search(r"<title>(.*?)</title>", block, re.S).group(1)) if "<title>" in block else ""
        link_m = re.search(r"<link>(.*?)</link>", block, re.S)
        link = html_lib.unescape(link_m.group(1).strip()) if link_m else ""
        pub_m = re.search(r"<pubDate>(.*?)</pubDate>", block, re.S)
        published = parse_rfc822(pub_m.group(1).strip()) if pub_m else None
        src_m = re.search(r"<source[^>]*>(.*?)</source>", block, re.S)
        press = clean_text(src_m.group(1)) if src_m else ""
        desc_m = re.search(r"<description>(.*?)</description>", block, re.S)
        summary = clean_text(desc_m.group(1)) if desc_m else ""
        if title.endswith(" - " + press) and press:
            title = title[: -(len(press) + 3)].strip()
        if not title or not link:
            continue
        items.append({
            "title": title,
            "link": link,
            "press": press,
            "published": published.isoformat() if published else None,
            "published_raw": "",
            "summary": summary,
            "kind": "news",
        })
    return items


def fetch_google_news(ctx, limit: int):
    base = ctx["base_date"]
    collected, http_status, err = [], 200, None
    failed = 0
    queries = queries_with_season(GOOGLE_NEWS_QUERIES, base)
    for query in queries:
        url = GOOGLE_NEWS_URL.format(q=urllib.parse.quote_plus(query))
        status, text, error = http_get(url, timeout=ctx["timeout"])
        http_status = status
        if status != 200 or not text:
            err = error or "HTTP %s" % status
            failed += 1
            continue
        parsed = parse_google_rss(text, base)
        for item in parsed:
            item["query"] = query
        collected.extend(parsed)
    return {
        "source": "google_news",
        "label": "구글 뉴스 RSS",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": len(GOOGLE_NEWS_QUERIES),
        "queries_failed": failed,
        "endpoint": GOOGLE_NEWS_URL.format(q="…"),
    }


# ---------------------------------------------------------------------------
# 소스 3: X (xsearch CLI 서브프로세스)
# ---------------------------------------------------------------
X_MARKER = re.compile(r"<<<EXTERNAL_UNTRUSTED_CONTENT[^>]*>>>|<<<END_EXTERNAL_UNTRUSTED_CONTENT[^>]*>>>")


def parse_x_output(stdout: str, base: date):
    text = X_MARKER.sub("", stdout)
    start = text.find("{")
    if start < 0:
        return []
    try:
        payload, _ = json.JSONDecoder().raw_decode(text[start:])
    except json.JSONDecodeError:
        return []
    posts = ((payload or {}).get("data") or {}).get("posts") or []
    items = []
    for post in posts:
        body = clean_text(post.get("text", ""))
        if not body:
            continue
        title = body if len(body) <= 70 else body[:68].rstrip() + "…"
        published = None
        raw_time = post.get("time") or ""
        if raw_time:
            try:
                published = datetime.fromisoformat(raw_time.replace("Z", "+00:00")).astimezone(TZ).date()
            except ValueError:
                published = None
        items.append({
            "title": title,
            "link": post.get("url", ""),
            "press": "@" + (post.get("author") or "").lstrip("@"),
            "published": published.isoformat() if published else None,
            "published_raw": raw_time,
            "summary": body,
            "kind": "social",
        })
    return items


def fetch_x(ctx, limit: int):
    query = X_QUERY
    cmd = ["xsearch", query, "--limit", str(max(5, min(limit, 30)))]
    started = time.time()
    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, timeout=90, check=False,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
    except FileNotFoundError:
        return {"source": "x", "label": "X (xsearch)", "http_status": None, "raw_items": [],
                "error": "xsearch CLI 없음", "endpoint": "xsearch", "elapsed_ms": 0}
    except subprocess.TimeoutExpired:
        return {"source": "x", "label": "X (xsearch)", "http_status": None, "raw_items": [],
                "error": "xsearch 타임아웃(90s)", "endpoint": "xsearch",
                "elapsed_ms": int((time.time() - started) * 1000)}
    if proc.returncode != 0:
        return {"source": "x", "label": "X (xsearch)", "http_status": None, "raw_items": [],
                "error": (proc.stderr or proc.stdout or "xsearch 실패").strip()[:300],
                "endpoint": "xsearch", "elapsed_ms": int((time.time() - started) * 1000)}
    items = parse_x_output(proc.stdout, ctx["base_date"])
    return {
        "source": "x",
        "label": "X (xsearch)",
        "http_status": 200 if items else None,
        "raw_items": items,
        "error": None if items else "응답에 게시물 없음",
        "endpoint": "xsearch '" + query + "'",
        "elapsed_ms": int((time.time() - started) * 1000),
    }


# ---------------------------------------------------------------------------
# 소스 4: 네이버 쇼핑 탭 (판매중 상품·가격)
# ---------------------------------------------------------------------------
NAVER_SHOP_URL = "https://search.naver.com/search.naver?where=shopping&query={q}"


def parse_naver_shopping(html_text: str):
    marker = '["shopping"]._INITIAL_STATE='
    pos = html_text.find(marker)
    if pos < 0:
        return []
    start = html_text.find("{", pos)
    if start < 0:
        return []
    try:
        payload, _ = json.JSONDecoder().raw_decode(html_text[start:])
    except json.JSONDecodeError:
        return []
    slots = (((payload.get("initProps") or {}).get("pagedSlot") or [{}])[0].get("slots")) or []
    items = []
    for slot in slots:
        data = slot.get("data") or {}
        name = clean_text(data.get("productName") or "")
        if not name:
            continue
        url = ((data.get("productUrl") or {}).get("pcUrl") or "").strip()
        images = data.get("images") or []
        image = ""
        if isinstance(images, list) and images and isinstance(images[0], dict):
            image = (images[0].get("imageUrl") or "").strip()
        items.append({
            "title": name,
            "link": url,
            "press": clean_text(data.get("mallName") or ""),
            "published": None,
            "published_raw": "",
            "summary": "",
            # salePrice 는 네이버 쇼핑 노출가. 정가와 다를 수 있어 표시용으로만 쓴다.
            "price_value": data.get("salePrice") or data.get("discountedSalePrice") or 0,
            # 썸네일·인기 지표 — bestseller 트랙과 이미지 공백 보완의 근거로 쓴다(2026-12-12 추가)
            "image": image,
            "image_credit": clean_text(data.get("mallName") or "") or "네이버 쇼핑",
            "rank": data.get("rank"),
            "review_count": data.get("totalReviewCount") or 0,
            "review_score": data.get("averageReviewScore") or 0,
            "purchase_count": data.get("purchaseCount") or 0,
            "kind": "price",
        })
    return items


def fetch_naver_shopping(ctx, limit: int):
    collected, http_status, err = [], 200, None
    failed = 0
    queries = queries_with_season(SHOPPING_QUERIES, ctx.get("base_date"))
    for query in queries:
        url = NAVER_SHOP_URL.format(q=urllib.parse.quote_plus(query))
        status, text, error = http_get(url, timeout=ctx["timeout"])
        http_status = status
        if status != 200 or not text:
            err = error or "HTTP %s" % status
            failed += 1
            continue
        parsed = parse_naver_shopping(text)
        for item in parsed:
            item["query"] = query
        collected.extend(parsed)
    return {
        "source": "naver_shopping",
        "label": "네이버 쇼핑 탭",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": len(queries),
        "queries_failed": failed,
        "endpoint": NAVER_SHOP_URL.format(q="…"),
    }


# ---------------------------------------------------------------------------
# 소스 4-B: 판매처 보완 검색 (차단된 판매처의 공개 대체 경로)
# ---------------------------------------------------------------------------

def dedupe_raw(items, seen: set):
    """같은 링크·같은 상품명 중복을 소스 안에서 먼저 정리한다."""
    kept = []
    for item in items:
        key = link_key(item.get("link") or "", item.get("kind") or "") or norm_text(item.get("title") or "")
        if not key or key in seen:
            continue
        seen.add(key)
        kept.append(item)
    return kept


def fetch_naver_shopping_stores(ctx, limit: int):
    """네이버 쇼핑에서 판매처명 쿼리로 검색하되, 몰 이름이 해당 판매처인 상품만 남긴다.

    판매처 사이트가 403·404·타임아웃으로 막혀도, 그 판매처의 자사 몰 상품이
    네이버 쇼핑에 노출되면 상품명·가격을 공개 페이지만으로 확보할 수 있다.
    (2026-12-12 실측: 올리브영·다이소몰·무신사·컬리 몰 상품이 노출됨)
    """
    collected, http_status, err = [], 200, None
    failed, total = 0, 0
    seen: set = set()
    for hint, queries in STORE_SHOPPING:
        for query in queries:
            total += 1
            url = NAVER_SHOP_URL.format(q=urllib.parse.quote_plus(query))
            status, text, error = http_get(url, timeout=ctx["timeout"])
            http_status = status
            if status != 200 or not text:
                failed += 1
                err = error or "HTTP %s" % status
                continue
            picked = []
            for item in parse_naver_shopping(text):
                mall_store = store_from_mall(item.get("press"))
                if not mall_store or mall_store != hint:
                    continue  # 재판매상 상품·타 판매처 몰 상품은 버린다
                item["store_hint"] = hint
                item["mall"] = item.get("press")
                item["query"] = query
                picked.append(item)
            collected.extend(dedupe_raw(picked[:limit], seen))
    return {
        "source": "naver_shopping_store",
        "label": "네이버 쇼핑 · 판매처몰",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": total,
        "queries_failed": failed,
        "endpoint": NAVER_SHOP_URL.format(q="…") + " (판매처명 쿼리 · 몰명 필터)",
    }


def fetch_bestseller(ctx, limit: int):
    """상시 인기·베스트셀러 트랙 — 네이버 쇼핑 실측(노출 순위·리뷰·구매)으로 몰별 인기 상품을 고른다.

    신상(sale) 수집과 달리 발매일이 없다. 대신 ① 몰 쿼리 안에서의 노출 순위 ② 리뷰 수
    ③ 최근 구매 수를 근거로 남기고, 근거가 약한 상품(리뷰 BESTSELLER_MIN_REVIEW 미만이면서
    몰 1~3위도 아닌 것)은 버린다. 가격이 응답에 없으면 비워 둔다(페이지 확인 후 사람이 채운다).
    """
    collected, http_status, err = [], 200, None
    failed, total, kept = 0, 0, 0
    seen: set = set()
    for group, queries in BESTSELLER_QUERIES.items():
        for query in queries:
            total += 1
            url = NAVER_SHOP_URL.format(q=urllib.parse.quote_plus(query)) + "&sort=sim"
            status, text, error = http_get(url, timeout=ctx["timeout"])
            http_status = status
            if status != 200 or not text:
                failed += 1
                err = error or "HTTP %s" % status
                continue
            picked = []
            for item in parse_naver_shopping(text):
                mall = clean_text(item.get("press") or "")
                mall_store = store_from_mall(mall)
                if group in BESTSELLER_ANY_MALL:
                    # 네이버 그룹: 몰 종류를 가리지 않는다(스마트스토어 포함)
                    store = mall_store or "네이버"
                else:
                    alias = dict(STORE_MALL_ALIASES).get(mall.lower(), store_from_mall(mall))
                    if alias != group:
                        continue
                    store = group
                title = clean_text(item.get("title") or "")
                if not any(t.lower() in title.lower() for t in STRONG_CORE_TERMS):
                    continue
                reviews = int(item.get("review_count") or 0)
                rank = item.get("rank")
                purchase = int(item.get("purchase_count") or 0)
                strong_rank = isinstance(rank, int) and 1 <= rank <= 3
                if reviews < BESTSELLER_MIN_REVIEW and not strong_rank:
                    continue
                item["store_hint"] = store
                item["mall"] = mall
                item["query"] = query
                item["store"] = store
                item["content_type"] = "bestseller"
                item["popularity"] = {
                    "query": query,
                    "group": group,
                    "rank": rank,
                    "review_count": reviews,
                    "review_score": item.get("review_score") or 0,
                    "purchase_count": purchase,
                    "basis": "네이버 쇼핑 '%s' 노출 %s위 · 리뷰 %d건 · 최근 구매 %d건" % (
                        query, rank if rank is not None else "-", reviews, purchase),
                }
                picked.append(item)
            picked.sort(key=lambda r: (-int(r.get("review_count") or 0), -(r.get("purchase_count") or 0)))
            freshwater = dedupe_raw(picked[:limit], seen)
            kept += len(freshwater)
            collected.extend(freshwater)
            collected = collected[: max(limit * 12, 24)]
    return {
        "source": "bestseller_shop",
        "label": "네이버 쇼핑 · 베스트셀러",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": total,
        "queries_failed": failed,
        "endpoint": NAVER_SHOP_URL.format(q="…") + "&sort=sim (몰별 인기 쿼리 · 노출순위/리뷰/구매수 필터)",
    }


def google_rss_get(url: str, timeout: float, attempts: int = 2):
    """구글 뉴스 RSS 전용 GET — 429(요청 과다)는 잠시 쉬었다 다시 시도한다."""
    status, text, error = 0, "", None
    for attempt in range(attempts):
        status, text, error = http_get(url, timeout=timeout)
        if status != 429:
            break
        if attempt + 1 < attempts:
            time.sleep(4.0 * (attempt + 1))
    return status, text, error


def fetch_google_news_stores(ctx, limit: int):
    """구글 뉴스 RSS 에 판매처별 쿼리 + 기간 필터(when:)를 걸어 판매처 소식을 본다."""
    base = ctx["base_date"]
    collected, http_status, err = [], 200, None
    failed, total = 0, 0
    seen: set = set()
    for hint, gquery, window, _nquery in STORE_NEWS:
        total += 1
        query = "%s %s" % (gquery, window)
        url = GOOGLE_NEWS_URL.format(q=urllib.parse.quote_plus(query))
        status, text, error = google_rss_get(url, ctx["timeout"])
        http_status = status
        if status != 200 or not text:
            failed += 1
            err = error or "HTTP %s" % status
            continue
        picked = []
        for item in parse_google_rss(text, base):
            item["store_hint"] = hint
            item["query"] = query
            picked.append(item)
        # 최신 보도부터 limit 건만(구글 RSS 는 관련도 순으로 오래된 기사도 섞인다)
        picked.sort(key=lambda it: it.get("published") or "", reverse=True)
        collected.extend(dedupe_raw(picked[: max(limit, 10)], seen))
    return {
        "source": "google_news_store",
        "label": "구글 뉴스 · 판매처 쿼리",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": total,
        "queries_failed": failed,
        "endpoint": GOOGLE_NEWS_URL.format(q="…") + " (판매처명 + when: 필터)",
    }


def fetch_naver_news_stores(ctx, limit: int):
    """네이버 뉴스 검색에 판매처별 쿼리를 넣어 국내 보도 흐름을 본다."""
    base = ctx["base_date"]
    collected, http_status, err = [], 200, None
    failed, total = 0, 0
    seen: set = set()
    for hint, _gquery, _window, nquery in STORE_NEWS:
        if not nquery:
            continue
        total += 1
        query = nquery
        url = NAVER_NEWS_URL.format(q=urllib.parse.quote_plus(query))
        status, text, error = http_get(url, timeout=ctx["timeout"])
        http_status = status
        if status != 200 or not text:
            failed += 1
            err = error or "HTTP %s" % status
            continue
        picked = []
        for item in parse_naver_news(text, base)[: max(limit, 10)]:
            item["store_hint"] = hint
            item["query"] = query
            picked.append(item)
        collected.extend(dedupe_raw(picked, seen))
    return {
        "source": "naver_news_store",
        "label": "네이버 뉴스 · 판매처 쿼리",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": total,
        "queries_failed": failed,
        "endpoint": NAVER_NEWS_URL.format(q="…") + " (판매처명 쿼리)",
    }


# ---------------------------------------------------------------------------
# 비(非)세일 3개 영역: popup · fandom · global
# ---------------------------------------------------------------------------
GOOGLE_NEWS_JP_URL = "https://news.google.com/rss/search?hl=ja&gl=JP&ceid=JP:ja&q={q}"
POPUP_PERIOD_RE = re.compile(r"(\d{2})\.(\d{2})\.(\d{2})\s*[-~〜]\s*(\d{2})\.(\d{2})\.(\d{2})")
POPUP_HOURS_RE = re.compile(r"(\d{1,2}:\d{2})\s*[-~]\s*(\d{1,2}:\d{2})")
ADDRESS_RE = re.compile(
    r"^(서울|경기|인천|부산|대구|광주|대전|울산|세종|강원|충북|충남|전북|전남|경북|경남|제주)"
)
SANRIO_NEWS_RE = re.compile(
    r'<a[^>]+href="(https://www\.sanrio\.co\.jp/news/[^"]+)"[^>]*>(.*?)</a>', re.S
)


def html_to_lines(html_text: str):
    """태그를 떼고 사람이 읽는 줄 단위로 나눈다(팝플리 상세의 주소·시간·기간 추출용)."""
    text = re.sub(r"<script.*?</script>", " ", html_text or "", flags=re.S | re.I)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", "\n", text)
    text = html_lib.unescape(text)
    return [re.sub(r"\s+", " ", line).strip() for line in text.split("\n") if line.strip()]


def parse_popply_popup(html_text: str, url: str):
    """팝플리 상세 페이지 → 팝업 1건(제목·소개·기간·주소·운영시간)."""
    m = re.search(r'<meta property="og:title" content="([^"]*)"', html_text or "")
    title = clean_text(m.group(1)) if m else ""
    if not title:
        return None
    d = re.search(r'<meta name="description" content="([^"]*)"', html_text or "")
    desc = clean_text(d.group(1)) if d else ""
    lines = html_to_lines(html_text)
    period = POPUP_PERIOD_RE.search(" ".join(lines[:80]))
    start = end = None
    if period:
        try:
            start = date(2000 + int(period.group(1)), int(period.group(2)), int(period.group(3)))
            end = date(2000 + int(period.group(4)), int(period.group(5)), int(period.group(6)))
        except ValueError:
            start = end = None
    address, hours = "", ""
    for line in lines[:80]:
        if not address and ADDRESS_RE.match(line) and len(line) <= 60:
            address = line
        if not hours and POPUP_HOURS_RE.search(line) and len(line) <= 30:
            hours = POPUP_HOURS_RE.search(line).group(0)
    return {
        "title": title,
        "link": url,
        "press": "팝플리",
        "published": start.isoformat() if start else None,
        "published_raw": period.group(0) if period else "",
        "summary": desc,
        "kind": "popup",
        "content_type": "popup",
        "venue": address,
        "hours": hours,
        "period_end": end.isoformat() if end else None,
    }


def fetch_popup_news(ctx, limit: int):
    """팝업·전시 소식: 구글 뉴스 RSS + 네이버 뉴스 검색."""
    base = ctx["base_date"]
    collected, http_status, err = [], 200, None
    failed, total = 0, 0
    seen: set = set()
    for query in POPUP_NEWS_QUERIES:
        for label, template, locale in (("google", GOOGLE_NEWS_URL, "ko"),
                                        ("naver", NAVER_NEWS_URL, "ko")):
            total += 1
            url = template.format(q=urllib.parse.quote_plus(query))
            status, text, error = google_rss_get(url, ctx["timeout"]) if label == "google" \
                else http_get(url, timeout=ctx["timeout"])
            http_status = status
            if status != 200 or not text:
                failed += 1
                err = error or "HTTP %s" % status
                continue
            parsed = parse_google_rss(text, base) if label == "google" else parse_naver_news(text, base)
            for item in parsed:
                item["query"] = query
                item["content_type"] = "popup"
            collected.extend(dedupe_raw(parsed[: max(limit, 10)], seen))
    return {
        "source": "popup_news",
        "label": "뉴스 · 팝업/전시",
        "http_status": http_status,
        "raw_items": collected,
        "error": err,
        "queries_total": total,
        "queries_failed": failed,
        "endpoint": NAVER_NEWS_URL.format(q="…") + " / " + GOOGLE_NEWS_URL.format(q="…"),
    }


def fetch_popup_popply(ctx, limit: int):
    """팝플리 sitemap → 최신 팝업 상세를 읽어 산리오/헬로키티 팝업만 남긴다."""
    scan = max(1, min(int(ctx.get("popup_scan") or 40), 120))
    status, text, error = http_get(POPUP_POPPLY_SITEMAP, timeout=ctx["timeout"])
    if status != 200 or not text:
        return {"source": "popup_popply", "label": "팝플리 · 최신 팝업", "http_status": status,
                "raw_items": [], "error": error or "HTTP %s" % status,
                "endpoint": POPUP_POPPLY_SITEMAP}
    ids = sorted({int(x) for x in re.findall(r"popply\.co\.kr/popup/(\d+)", text)})
    items, failed, checked = [], 0, 0
    for pid in reversed(ids[-scan:]):
        checked += 1
        url = POPUP_POPPLY_URL % pid
        st, html, _err = http_get(url, timeout=min(10.0, ctx["timeout"]), retries=0)
        if st != 200 or not html:
            failed += 1
            continue
        item = parse_popply_popup(html, url)
        if not item:
            continue
        blob = item["title"] + " " + item["summary"]
        if not any(term.lower() in blob.lower() for term in CORE_TERMS):
            continue
        item["query"] = "팝플리 최신 %d건 스캔" % scan
        items.append(item)
        if len(items) >= max(limit, 10):
            break
    return {
        "source": "popup_popply",
        "label": "팝플리 · 최신 팝업",
        "http_status": 200,
        "raw_items": items,
        "error": ("상세 %d건 중 %d건 실패" % (checked, failed)) if failed else None,
        "scanned": checked,
        "endpoint": POPUP_POPPLY_SITEMAP,
    }


def fetch_popup_popga(ctx, limit: int):
    """팝가 공개 목록: JS 셸(200·상품 없음)이라 우회하지 않고 상태만 남긴다."""
    status, text, error = http_get(POPUP_POPGA_URL, timeout=min(10.0, ctx["timeout"]), retries=0)
    state = "no_public_endpoint" if status == 200 else None
    note = "공개 목록이 JS 셸(200·상품 없음) — 우회하지 않고 상태만 기록" if status == 200 else (error or "HTTP %s" % status)
    return {"source": "popup_popga", "label": "팝가 · 공개 목록", "http_status": status,
            "raw_items": [], "error": note, "force_state": state, "endpoint": POPUP_POPGA_URL}


def fetch_fandom_x(ctx, limit: int):
    """X 밈·짤·덕질 화제: xsearch 로 공개 게시물만 읽는다."""
    query = FANDOM_X_QUERY
    started = time.time()
    cmd = ["xsearch", query, "--limit", str(max(5, min(limit, 30)))]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90, check=False,
                              env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    except FileNotFoundError:
        return {"source": "fandom_x", "label": "X · 밈/덕질", "http_status": None, "raw_items": [],
                "error": "xsearch CLI 없음", "endpoint": "xsearch", "elapsed_ms": 0}
    except subprocess.TimeoutExpired:
        return {"source": "fandom_x", "label": "X · 밈/덕질", "http_status": None, "raw_items": [],
                "error": "xsearch 타임아웃(90s)", "endpoint": "xsearch",
                "elapsed_ms": int((time.time() - started) * 1000)}
    if proc.returncode != 0:
        return {"source": "fandom_x", "label": "X · 밈/덕질", "http_status": None, "raw_items": [],
                "error": (proc.stderr or proc.stdout or "xsearch 실패").strip()[:300],
                "endpoint": "xsearch", "elapsed_ms": int((time.time() - started) * 1000)}
    items = parse_x_output(proc.stdout, ctx["base_date"])
    for item in items:
        item["content_type"] = "fandom"
        item["query"] = query
    return {"source": "fandom_x", "label": "X · 밈/덕질", "http_status": 200 if items else None,
            "raw_items": items, "error": None if items else "응답에 게시물 없음",
            "endpoint": "xsearch '" + query + "'", "elapsed_ms": int((time.time() - started) * 1000)}


def fetch_global_sanrio(ctx, limit: int):
    """산리오 재팬(sanrio.co.jp/news) 신상 뉴스 — 일본어 제목·발매일 그대로."""
    status, text, error = http_get(SANRIO_NEWS_URL, timeout=ctx["timeout"])
    items = []
    if status == 200 and text:
        seen: set = set()
        for m in SANRIO_NEWS_RE.finditer(text):
            url, inner = m.group(1), m.group(2)
            title = re.sub(r"^\d{1,2}\s+", "", clean_text(inner))
            if not title or url in seen:
                continue
            if not any(term.lower() in (title + " " + url).lower() for term in STRONG_CORE_TERMS):
                continue
            seen.add(url)
            slug = url.rstrip("/").rsplit("/", 1)[-1]
            d = re.search(r"(20\d{2})(\d{2})(\d{2})", slug)
            published = None
            if d:
                try:
                    published = date(int(d.group(1)), int(d.group(2)), int(d.group(3)))
                except ValueError:
                    published = None
            items.append({
                "title": title,
                "link": url,
                "press": "산리오 재팬",
                "published": published.isoformat() if published else None,
                "published_raw": slug,
                "summary": "",
                "kind": "news",
                "content_type": "global",
                "query": "sanrio.co.jp/news",
            })
            if len(items) >= max(limit, 10):
                break
    return {"source": "global_sanrio", "label": "산리오 재팬 뉴스", "http_status": status,
            "raw_items": items, "error": None if items else (error or "뉴스 목록에서 해당 캐릭터 없음"),
            "endpoint": SANRIO_NEWS_URL}


def fetch_global_news(ctx, limit: int):
    """구글 뉴스 일본어 검색 — 일본 현지 신상 보도."""
    base = ctx["base_date"]
    collected, http_status, err = [], 200, None
    failed, total = 0, 0
    seen: set = set()
    for query in GLOBAL_NEWS_QUERIES:
        total += 1
        url = GOOGLE_NEWS_JP_URL.format(q=urllib.parse.quote_plus(query))
        status, text, error = google_rss_get(url, ctx["timeout"])
        http_status = status
        if status != 200 or not text:
            failed += 1
            err = error or "HTTP %s" % status
            continue
        parsed = parse_google_rss(text, base)
        for item in parsed:
            item["query"] = query
            item["content_type"] = "global"
        collected.extend(dedupe_raw(parsed[: max(limit, 10)], seen))
    return {"source": "global_news", "label": "일본 뉴스 · 신상", "http_status": http_status,
            "raw_items": collected, "error": err, "queries_total": total, "queries_failed": failed,
            "endpoint": GOOGLE_NEWS_JP_URL.format(q="…")}


def fetch_global_prtimes(ctx, limit: int):
    """PR TIMES RSS(index.rdf)에서 산리오·헬로키티 보도만 추린다."""
    status, text, error = http_get(PRTIMES_RSS_URL, timeout=ctx["timeout"])
    items = []
    if status == 200 and text:
        base = ctx["base_date"]
        for item in parse_google_rss(text, base):
            blob = (item.get("title") or "") + " " + (item.get("summary") or "")
            if not any(term.lower() in blob.lower() for term in STRONG_CORE_TERMS):
                continue
            item["content_type"] = "global"
            item["press"] = item.get("press") or "PR TIMES"
            item["query"] = "prtimes.jp/index.rdf"
            items.append(item)
            if len(items) >= max(limit, 10):
                break
    return {"source": "global_prtimes", "label": "PR TIMES RSS", "http_status": status,
            "raw_items": items, "error": None if items else (error or "해당 캐릭터 보도 없음"),
            "endpoint": PRTIMES_RSS_URL}


# ---------------------------------------------------------------------------
# 소스 5: 판매처 공개 엔드포인트 프로브 (차단 시 graceful skip + 사유 기록)
# ---------------------------------------------------------------------------
RETAIL_PROBES = [
    ("daisomall", "다이소몰 검색",
     "https://www.daisomall.co.kr/ss/search?keyword={q}"),
    ("oliveyoung", "올리브영 검색",
     "https://www.oliveyoung.co.kr/store/search/getSearchMain.do?query={q}"),
    ("seven_eleven", "세븐일레븐",
     "https://www.7-eleven.co.kr/"),
    ("cu", "CU",
     "https://cu.bgfretail.com/"),
    ("musinsa", "무신사 검색 API",
     "https://api.musinsa.com/api2/dp/v1/plp/goods?gf=A&sort=pop_score&keyword={q}&page=1&size=20"),
    ("kream", "KREAM 검색",
     "https://kream.co.kr/search?keyword={q}"),
    ("kurly", "컬리 검색",
     "https://www.kurly.com/search?sword={q}"),
    ("gs25", "GS25",
     "https://www.gs25.com/"),
    # 2026-12-12 확장 5곳: 판매처 공개 페이지 상태를 그대로 기록한다(우회 없음).
    #  같은 날 실측값 → 29CM 404 · 에이블리 403 · 카카오톡 선물하기 200(SPA 셸) ·
    #  산리오코리아 200(기업 사이트) · 텐바이텐 200(SPA 셸). 상품 파서가 없는 곳은 상태만 남긴다.
    ("29cm", "29CM 검색",
     "https://www.29cm.co.kr/search?keyword={q}"),
    ("ably", "에이블리 검색",
     "https://a-bly.com/search?keyword={q}"),
    ("kakao_gift", "카카오톡 선물하기 검색",
     "https://gift.kakao.com/search?query={q}"),
    ("sanrio_korea", "산리오코리아 (기업 사이트)",
     "http://sanriokorea.co.kr/"),
    ("tenbyten", "텐바이텐 검색",
     "https://www.10x10.co.kr/search/renewal/index.asp?rect={q}"),
]


# 200 응답이지만 상품 목록이 HTML에 없는 페이지의 사유(상태 표만 보고 판단하지 않도록 남긴다).
PROBE_NOTES = {
    "kakao_gift": "SPA 셸 — 상품 목록이 HTML에 없어 뉴스 쿼리로만 수집",
    "tenbyten": "SPA 셸 — 상품 목록이 HTML에 없어 뉴스 쿼리로만 수집",
    "sanrio_korea": "기업 사이트(온라인 판매 없음) — 뉴스 쿼리로만 수집",
}


def classify_probe(status: int, size: int, elapsed_ms: int):
    if status == 0:
        return "network_fail", "연결 실패(타임아웃·TLS 차단). 우회하지 않고 스킵."
    if status == 403:
        return "blocked", "봇 차단(403). 로그인/우회 없이 스킵."
    if status == 401:
        return "blocked", "인증 필요(401). 공개 데이터 아님."
    if status == 404:
        return "no_public_endpoint", "공개 검색 엔드포인트 없음(404)."
    if status == 400:
        return "no_public_endpoint", "요청 거부(400) — 공개 API 파라미터 미공개."
    if status >= 500:
        return "server_error", "판매처 서버 오류(%d)." % status
    if status >= 400:
        return "blocked", "요청 거부(%d)." % status
    if size and size < 6000:
        return "partial", "응답은 200이나 SPA 셸 수준(%d bytes) — 서버 렌더 상품 없음." % size
    return "partial", "200 응답이지만 공개 파서 미지원(수동 확인 대상)."


def probe_retail(ctx, limit: int):
    query = "헬로키티"
    results = []
    for key, label, template in RETAIL_PROBES:
        url = template.format(q=urllib.parse.quote_plus(query))
        started = time.time()
        status, text, error = http_get(url, timeout=min(8.0, ctx["timeout"]), retries=0)
        elapsed = int((time.time() - started) * 1000)
        state, note = classify_probe(status, len(text or ""), elapsed)
        if state == "partial" and key in PROBE_NOTES:
            note = PROBE_NOTES[key]
        results.append({
            "source": key,
            "label": label,
            "state": state,
            "http_status": status,
            "bytes": len(text or ""),
            "note": note if not error else "%s (%s)" % (note, error),
            "endpoint": template.format(q=query),
            "elapsed_ms": elapsed,
        })
    return results


# ---------------------------------------------------------------------------
# 중복 제거
# ---------------------------------------------------------------------------

def build_dedupe_index(data_items):
    ids, links, titles = set(), set(), []
    for item in data_items:
        if item.get("id"):
            ids.add(item["id"])
        if item.get("link"):
            links.add(norm_link(item["link"]))
        for key in ("title", "subtitle"):
            if item.get(key):
                titles.append(norm_text(item[key]))
    return ids, links, titles


def bigrams(value: str):
    text = norm_text(value)
    return {text[i:i + 2] for i in range(len(text) - 1)} if len(text) > 1 else set()


def title_similarity(a: str, b: str) -> float:
    """문자 bigram Jaccard — 같은 사건을 다르게 쓴 기사 제목을 묶기 위한 값."""
    left, right = bigrams(a), bigrams(b)
    if not left or not right:
        return 0.0
    return len(left & right) / len(left | right)


def is_duplicate(cand, ids, links, titles, seen_links, seen_titles):
    if cand["id"] in ids:
        return "id"
    lkey = link_key(cand.get("link", ""), cand.get("source_kind", ""))
    if lkey and (lkey in links or lkey in seen_links):
        return "link"
    title_key = norm_text(cand["title"])
    if not title_key:
        return "empty"
    if title_key in seen_titles or any(title_key == t for t in titles):
        return "title"
    for existing in titles + list(seen_titles):
        if not existing or len(existing) < 8 or len(title_key) < 8:
            continue
        if difflib.SequenceMatcher(None, title_key, existing).ratio() >= 0.88:
            return "title~"
        if title_similarity(title_key, existing) >= 0.40:
            return "title~~"
    return None


def find_owner(cand, kept_by_link, kept_by_title, candidates):
    """중복 후보와 같은 기사로 보는 이미 채택된 후보를 찾는다(링크 → 같은 제목 → 비슷한 제목 순)."""
    lkey = link_key(cand.get("link", ""), cand.get("source_kind", ""))
    if lkey and lkey in kept_by_link:
        return kept_by_link[lkey]
    tkey = norm_text(cand.get("title", ""))
    if tkey and tkey in kept_by_title:
        return kept_by_title[tkey]
    best, best_score = None, 0.0
    for other in candidates:
        score = title_similarity(cand.get("title", ""), other.get("title", ""))
        if score > best_score:
            best, best_score = other, score
    return best if best_score >= 0.40 else None


# ---------------------------------------------------------------------------
# 후보 생성 / 필터
# ---------------------------------------------------------------------------

STRONG_SIGNALS = ["출시", "발매", "신상", "콜라보", "굿즈", "한정", "재입고", "완판",
                  "품절", "팝업", "예약", "판매", "입고", "런칭"]


def to_candidate(raw, source, ctx):
    base = ctx["base_date"]
    title = clean_text(raw.get("title", ""))
    summary = clean_text(raw.get("summary", ""))
    link = (raw.get("link") or "").strip()
    if not title:
        return None, "empty"
    cores, signals = keyword_hits(title, summary)
    if not cores:
        return None, "offtopic"
    # 엄격 연관성(2026-12-13) — 잡글·스팸·광고·납시·해시태그 도배는 후보에서 뺀다.
    strict = strict_relevance(title, summary, raw.get("kind") or "news",
                              raw.get("content_type") or "")
    if not strict["ok"]:
        return None, strict["reason"]
    if raw.get("kind") == "price":
        blob_strong = (title + " " + summary).lower()
        if not any(t.lower() in blob_strong for t in STRONG_CORE_TERMS):
            return None, "offbrand"  # 동명 패션 브랜드·일반 키티 프린트 상품 제외
    # 관련성: 제목에 캐릭터·브랜드가 있거나, 요약 첫머리에 있고 제목이 신상 신호여야 한다.
    # (본문에 스치듯 언급된 일반 유통·연예 기사를 걸러내기 위한 규칙)
    blob_l = title.lower()
    if not any(t.lower() in blob_l for t in CORE_TERMS):
        head_l = summary[:150].lower()
        if not any(t.lower() in head_l for t in CORE_TERMS):
            return None, "offtopic"
        if not any(s in title for s in STRONG_SIGNALS):
            return None, "offtopic"
    if raw.get("kind") == "news" and not link:
        return None, "no_link"

    published = None
    if raw.get("published"):
        try:
            published = date.fromisoformat(raw["published"])
        except ValueError:
            published = None
    content_type = raw.get("content_type") or "sale"
    if content_type == "sale":
        release = parse_release_date(title, summary, base)
    else:
        # 비세일 영역(팝업·팬덤·글로벌)은 상품 출시일 파싱을 하지 않는다.
        # 팝업은 시작일(published)을 날짜로 쓰고 종료일은 period_end 로 따로 넘긴다.
        release = None
    phase, delta, basis = classify_phase(base, published, release, title + " " + summary)

    score = 0
    if any(t in title.lower() for t in ("헬로키티", "hello kitty", "hellokitty", "산리오")):
        score += 3
    score += min(len(cores), 3)
    score += min(len(signals), 4)
    if raw.get("kind") == "news":
        score += 2
    if phase == "D-Day":
        score += 3
    if any(s in (title + summary) for s in LATER_SIGNALS):
        score += 1
    # bestseller: 리뷰·구매·몰 순위가 높을수록 먼저 보여 준다(상시 인기 근거의 강도)
    popularity = raw.get("popularity") or {}
    if content_type == "bestseller" and popularity:
        reviews = int(popularity.get("review_count") or 0)
        rank = popularity.get("rank")
        score += 3 if reviews >= 500 else 2 if reviews >= 100 else 1
        if isinstance(rank, int) and 1 <= rank <= 3:
            score += 1
        if int(popularity.get("purchase_count") or 0) >= 100:
            score += 1

    # 판매처 분류: 몰 이름(mall) > 본문에 적힌 판매처명(text) > 검색 쿼리(query)
    #  - 마켓 상품(price)은 '몰 이름'만 믿는다. 재판매상 상품명에 적힌 "올리브영"은 그 판매처 상품이 아니다.
    #  - 뉴스·X 는 제목 → 본문 순으로 판매처명을 찾고, 단서가 없을 때만 쿼리 판매처를 쓴다.
    kind = raw.get("kind")
    mall = raw.get("mall") or ""
    store, store_basis = "", ""
    mall_store = store_from_mall(raw.get("press") if kind == "price" else mall)
    if kind == "price":
        if mall_store:
            store, store_basis = mall_store, "mall"
        elif raw.get("store"):
            store, store_basis = raw["store"], "mall"
    else:
        store = guess_store(title, summary, raw.get("press") or "")
        if store:
            store_basis = "text"
        elif mall_store:
            store, store_basis = mall_store, "mall"
        # 단서가 전혀 없으면 판매처를 비워 둔다. 검색 쿼리에 쓴 판매처를 그대로 붙이면
        # 다른 판매처 기사에 엉뚱한 이름이 붙는다(예: '티머니 카드' 기사 → 무신사).
        # 쿼리 판매처는 store_hint 에만 기록하고 허브 표시에는 쓰지 않는다.
    price_value = raw.get("price_value") or 0
    # 상품 역할·시즌 테마 (2026-12-12 확정 영구 규칙)
    #  - content_type(수집 영역)은 그대로 두고, role 은 '유입·매출에서의 역할'로 따로 태깅한다.
    role = role_for(content_type, title, summary, store, kind or "", raw.get("role") or "")
    themes = season_themes_for(" ".join([title, summary]), base, raw.get("season_themes"))
    # 큐레이션 테마(사용 상황 기준 묶음) — 판매처가 아니라 '어디서 쓰는 물건인가'로 태깅한다.
    curation = curation_themes_for(" ".join([title, summary]), raw.get("curation_themes"))
    candidate = {
        "id": slug_for(title, base.isoformat()),
        "title": title,
        "subtitle": summary if len(summary) <= 120 else summary[:118].rstrip() + "…",
        "link": link,
        "source": source,
        "source_kind": raw.get("kind", "news"),
        "press": raw.get("press", ""),
        "store": store,
        "store_basis": store_basis,
        "store_hint": raw.get("store_hint", ""),
        "mall": mall or (raw.get("press") if kind == "price" else ""),
        "price": won(price_value),
        "published": published.isoformat() if published else None,
        "published_raw": raw.get("published_raw", ""),
        "release_date": release.isoformat() if release else None,
        "phase": phase,
        "phase_basis": basis,
        "delta_days": delta,
        "content_type": content_type,
        "role": role,
        "season_themes": themes,
        "curation_themes": curation,
        "venue": raw.get("venue", ""),
        "hours": raw.get("hours", ""),
        "signals": signals[:6],
        "core_terms": cores[:4],
        "spam_flags": strict["flags"],
        "score": score,
        "query": raw.get("query", ""),
        # 썸네일·인기 지표·매니챗 분기 (#1 · #2 · bestseller)
        "image": raw.get("image") or "",
        "image_credit": raw.get("image_credit") or "",
        "popularity": popularity or None,
        "dm_keyword": dm_keyword_for(content_type, title),
        "direct_url": direct_url(slug_for(title, base.isoformat())),
    }
    return candidate, None


def verify_links(candidates, ctx, max_links=25):
    checked = 0
    for cand in candidates:
        if checked >= max_links:
            break
        link = cand.get("link")
        if not link or not link.startswith("http"):
            continue
        status, _, error = http_get(link, timeout=min(10.0, ctx["timeout"]), retries=0)
        cand["link_status"] = status
        cand["link_error"] = error
        checked += 1
    return checked


# ---------------------------------------------------------------------------
# data.json 병합 아이템 변환
# ---------------------------------------------------------------------------

def dday_for(cand, base: date):
    release = cand.get("release_date")
    period_end = cand.get("period_end")
    if period_end and (release or cand.get("published")):
        return {"type": "until", "from": release or cand.get("published"), "to": period_end}
    phase = cand.get("phase")
    if phase == "D-N" and release:
        return {"type": "upcoming", "from": release, "label": "출시"}
    if phase == "D-Day" and release:
        return {"type": "ongoing", "from": release}
    if release:
        return {"type": "ongoing", "from": release}
    if cand.get("published"):
        return {"type": "ongoing", "from": cand["published"]}
    return {}


def to_hub_item(cand, base: date):
    title = cand["title"]
    content_type = cand.get("content_type") or "sale"
    if content_type in ("sale", "bestseller"):
        store = cand.get("store") or "판매처 미확인"
    else:
        store = (cand.get("store") or cand.get("venue") or
                 ("산리오 재팬" if content_type == "global" else
                  "팝플리" if content_type == "popup" else "X · SNS"))
    price = cand.get("price") or ""
    date_iso = cand.get("release_date") or cand.get("published") or base.isoformat()
    try:
        dt = date.fromisoformat(date_iso)
        if content_type == "popup":
            end = cand.get("period_end")
            date_label = dt.strftime("%m.%d") + (("~" + date.fromisoformat(end).strftime("%m.%d")) if end else "")
        elif content_type == "global":
            date_label = dt.strftime("%m.%d") + " 산리오 재팬"
        elif content_type == "fandom":
            date_label = dt.strftime("%m.%d") + " 화제"
        elif content_type == "bestseller":
            date_label = dt.strftime("%m.%d") + " 베스트"
        else:
            date_label = dt.strftime("%m.%d") + (" 출시 예정" if cand["phase"] == "D-N" else " 보도")
    except ValueError:
        date_label = date_iso
    phase = cand.get("phase", "unknown")
    badge = CONTENT_TYPE_BADGE.get(content_type) or {
        "D-N": "출시 예정", "D-Day": "오늘 오픈", "D+N": "발매 후", "unknown": "자동수집"}[phase]
    coupang_keyword = re.sub(r"\[[^\]]*\]", "", title)
    coupang_keyword = re.sub(r"\s+", " ", coupang_keyword).strip() or title
    tags = [t for t in ["헬로키티", phase] if t] + cand.get("signals", [])[:2]
    source_label = {"news": "보도", "social": "X 게시물", "price": "판매 페이지"}.get(cand["source_kind"], "원문")
    slides = [
        {"type": "cover", "layout": "cover", "tag": "헬로키티 · " + phase,
         "title": title[:26], "subtitle": (price or "가격 확인 필요") + " · 검수 전"},
        {"type": "table", "layout": "table", "title": "가격·일정", "note": "검수 전 · " + date_label},
        {"type": "detail", "layout": "detail", "title": "확인된 내용",
         "bullets": [(cand.get("subtitle") or title)[:60], "출처: %s" % (cand.get("press") or cand["source"]),
                     "가격·재고는 원문에서 재확인 필요"]},
        {"type": "guide", "layout": "guide", "title": "검수 후 채울 항목",
         "steps": ["판매처·판매 방식 확인", "가격·재고 확인", "카드 문구 확정"]},
        {"type": "cta", "layout": "cta", "title": "상세 정보·구매링크는 DM으로",
         "body": "전체 품목과 상세 정보·재고 팁은 todaykitty.kr · 팔로우 + 댓글 [%s]" % (cand.get("dm_keyword") or "키티")},
    ]
    item = {
        "id": cand["id"],
        "date": date_iso,
        "date_label": date_label,
        "badge": badge,
        "category": CONTENT_TYPE_CATEGORY.get(content_type) or guess_category(title, cand.get("subtitle", ""), store),
        "title": title,
        "subtitle": cand.get("subtitle", ""),
        "image": cand.get("image") or "",
        "imageCredit": cand.get("image_credit") or "",
        "content_type": content_type,
        "role": cand.get("role") or role_for(content_type, title, cand.get("subtitle", ""), store,
                                            cand.get("source_kind") or ""),
        "season_themes": cand.get("season_themes") or season_themes_for(
            " ".join([title, cand.get("subtitle") or ""] + list(cand.get("signals") or [])), base),
        "curation_themes": cand.get("curation_themes") or curation_themes_for(
            " ".join([title, cand.get("subtitle") or ""] + list(cand.get("signals") or [])),
            cand.get("curation_themes")),
        "dm_keyword": cand.get("dm_keyword") or dm_keyword_for(content_type),
        "direct_url": cand.get("direct_url") or direct_url(cand["id"]),
        "popularity": cand.get("popularity"),
        # 팝업·콜라보: 실제 판매 상품 세트를 같은 항목에 연결한다(2026-12-12 확정 규칙)
        "products": cand.get("products") or [],
        "collab_size": len(cand.get("products") or []),
        "store": store,
        "price": price,
        "icon": "🎀",
        "link": cand["link"],
        "link_label": "%s (%s)" % (source_label, cand.get("press") or cand["source"]),
        # 상품별 개별 제휴 직링크 자리. 사람이 --set-affiliate 로 채우면 허브 버튼이
        # 채널 검색 대신 이 직링크를 쓴다(수익 정산의 기준).
        "affiliate_links": {},
        "coupang_keyword": coupang_keyword,
        "tags": tags,
        # 판매 방식은 원문에서 확인되기 전까지 비워 둔다(허브에서 '판매처 확인'으로 표시됨)
        "sale_method": "",
        "sale_note": "자동 수집 · 판매 방식·가격 검수 필요",
        "channel_type": "both",
        "dday": dday_for(cand, base),
        "price_table": [{
            "name": title,
            "released": date_label.split(" ")[0],
            "price": price or "확인 필요",
            "channel": "",
        }],
        "channels": [{"label": "원문 보기", "url": cand["link"]}],
        "stock_guide": {
            "app": "",
            "steps": [],
            "tip": "",
        },
        "specs": [
            ["출처", "%s · %s" % (cand["source"], cand.get("press") or "-")],
            ["보도일", cand.get("published") or "-"],
            ["확인 상태", "자동 수집 · 검수 전"],
        ],
        "card_slides": slides,
        "note": "자동 수집 항목입니다. 가격·출시일·판매 방식은 원문에서 확인한 뒤 verified=true 로 바꿔 주세요. (수집: %s / %s)"
                % (cand["source"], cand.get("query") or "-"),
        "verified": False,
        "need_review": True,
        "collected": {
            "source": cand["source"],
            "source_kind": cand["source_kind"],
            "content_type": content_type,
            "query": cand.get("query", ""),
            "phase": phase,
            "published": cand.get("published"),
            "release_date": cand.get("release_date"),
            "period_end": cand.get("period_end"),
            "phase_basis": cand.get("phase_basis"),
            "score": cand.get("score"),
        },
    }
    if content_type == "bestseller":
        # 상시 인기 트랙: 가격표는 살리고, 표지·근거 슬라이드를 인기 지표로 다시 채운다.
        pop = cand.get("popularity") or {}
        basis = pop.get("basis") or "네이버 쇼핑 인기 지표"
        item["sale_method"] = "상시 판매"
        item["sale_note"] = "상시 판매 · %s" % basis
        item["specs"] = [
            ["근거", basis],
            ["가격", price or "확인 필요"],
            ["판매처", store],
            ["확인일", base.isoformat()],
        ]
        item["card_slides"] = [
            {"type": "cover", "layout": "cover", "tag": "베스트셀러", "title": title[:26],
             "subtitle": (price or "가격 확인 필요") + " · " + store},
            {"type": "table", "layout": "table", "title": "가격·판매처", "note": base.isoformat() + " 확인"},
            {"type": "detail", "layout": "detail", "title": "왜 인기인가",
             "bullets": [basis, "리뷰 평점 %s점" % (pop.get("review_score") or "-"),
                         "가격·재고는 판매처에서 재확인"]},
            {"type": "guide", "layout": "guide", "title": "구매 전 확인",
             "app": store, "steps": ["판매처 상품 페이지에서 옵션·가격 확인", "배송비 포함 총액 비교",
                                     "재고·배송일 확인"]},
            {"type": "cta", "layout": "cta", "title": "상세 정보·구매링크는 DM으로",
             "body": "전체 품목과 상세 정보·재고 팁은 todaykitty.kr · 팔로우 + 댓글 [%s]" % (cand.get("dm_keyword") or "베스트")},
        ]
    elif content_type != "sale":
        # 비세일 영역은 '가격표'가 없다. 슬라이드는 기간·장소·확인 항목 중심으로 다시 채운다.
        if content_type == "popup":
            # 팝업은 일정만으로 끝내지 않는다 — 콜라보 상품 세트를 채워야 발행한다.
            item["sale_note"] = (item.get("sale_note") or "") + " · 콜라보 상품 세트 연결 필요(products[])"
        item["price_table"] = []
        item["price"] = price
        item["sale_method"] = "현장 방문" if content_type == "popup" else ""
        item["sale_note"] = "자동 수집 · 기간·장소 검수 필요"
        item["stock_guide"] = {"app": "", "steps": [], "tip": ""}
        tag = CONTENT_TYPE_CATEGORY[content_type]
        facts = [b for b in [cand.get("venue"), cand.get("hours"), cand.get("published_raw")] if b]
        item["card_slides"] = [
            {"type": "cover", "layout": "cover", "tag": tag, "title": title[:26],
             "subtitle": " · ".join(facts[:2]) or (cand.get("subtitle") or "")[:40]},
            {"type": "detail", "layout": "detail", "title": "확인된 정보",
             "bullets": ([f for f in facts] + ["출처: " + (cand.get("source") or "")])[:4]},
            {"type": "guide", "layout": "guide", "title": "방문·확인 순서",
             "app": "공식 채널",
             "steps": ["공식 공지에서 기간·운영시간 재확인", "예약·웨이팅 필요 여부 확인",
                       "굿즈 재고는 현장 문의"]},
            {"type": "table", "layout": "table", "title": "한눈에 보기"},
            {"type": "cta", "layout": "cta", "title": "전체 일정·구매링크는 DM으로",
             "body": "전체 품목·위치·바로가기 링크는 todaykitty.kr · 팔로우 + 댓글 [%s]" % (cand.get("dm_keyword") or "키티")},
        ]
    # 등록 품질 게이트(실물 사진·정확한 가격·판매처) 결과를 항목에 남긴다.
    #  - 미달이어도 data.json 에는 들어간다(지우지 않는다). 홈 상단 등록은 게이트 통과분만.
    item["quality_gate"] = quality_gate(item)
    return item


def validate_data(data):
    problems = []
    items = data.get("items")
    if not isinstance(items, list) or not items:
        return ["items 배열이 비어 있음"]
    seen = set()
    for idx, item in enumerate(items):
        for key in REQUIRED_ITEM_KEYS:
            if not item.get(key):
                problems.append("items[%d] '%s' 누락 (id=%s)" % (idx, key, item.get("id", "?")))
        if not item.get("title"):
            problems.append("items[%d] title 누락" % idx)
        if not isinstance(item.get("price_table", []), list):
            problems.append("items[%d] price_table 형식 오류" % idx)
        links = item.get("affiliate_links")
        if links is not None and not isinstance(links, dict):
            problems.append("items[%d] affiliate_links 형식 오류(dict 아님) (id=%s)" % (idx, item.get("id", "?")))
        elif isinstance(links, dict):
            for ch, url in links.items():
                if ch not in AFFILIATE_CHANNELS:
                    problems.append("items[%d] affiliate_links 알 수 없는 채널 '%s' (id=%s)" % (idx, ch, item.get("id", "?")))
                if not isinstance(url, str) or not re.match(r"^https?://\S+$", url.strip(), re.I):
                    problems.append("items[%d] affiliate_links['%s'] URL 형식 오류 (id=%s)" % (idx, ch, item.get("id", "?")))
        if not isinstance(item.get("card_slides", []), list) or not item.get("card_slides"):
            problems.append("items[%d] card_slides 누락" % idx)
        products = item.get("products")
        if products is not None:
            if not isinstance(products, list):
                problems.append("items[%d] products 형식 오류(list 아님) (id=%s)" % (idx, item.get("id", "?")))
            else:
                for prod in products:
                    if not isinstance(prod, dict) or not prod.get("name"):
                        problems.append("items[%d] products 항목에 name 누락 (id=%s)" % (idx, item.get("id", "?")))
                        continue
                    if not re.match(r"^https?://\S+$", (prod.get("link") or "").strip(), re.I):
                        problems.append("items[%d] products '%s' link 형식 오류 (id=%s)" % (
                            idx, prod.get("id") or prod.get("name"), item.get("id", "?")))
        if item.get("id") in seen:
            problems.append("중복 id: %s" % item.get("id"))
        seen.add(item.get("id"))
    return problems


# ---------------------------------------------------------------------------
# 제휴 직링크(affiliate_links) — 개별 상품 제휴 링크
# ---------------------------------------------------------------------------
# 허브(index.html)의 판매처 버튼은 아래 4단계 순서로 링크를 고른다.
#   ① item.affiliate_links[채널]   상품별 개별 제휴 직링크 (정산의 기준·최우선)
#   ② 채널 linkTemplate             채널 공통 제휴 링크 (affiliate-config.js)
#   ③ 채널 searchTemplate           기본 검색 (수수료 없음)
#   ④ fallback
# 이 순서와 affiliate_links 필드는 시스템에 고정된 규칙이므로 바꾸지 않는다.
# 채널 키는 affiliate-config.js 의 stores/affiliate 키와 반드시 같야 한다(--verify 가 대조한다).
#
# 2026-12-13 추가 확정 — 기존 쿠팡(AF4426026)·네이버 쇼핑커넥트 외에 두 제휴처를 더 쓴다.
#   ① 오늘의집 큐레이터   ohou          · ohou.se · 계정 FEAR_OF_GOD · 리워드 3%
#   ② 링크프라이스         사이트 코드 A100711753 (아래 승인 머천트 9곳)
#        gmarket G마켓 · auction 옥션 · lotteon 롯데온 · tossshopping 토스쇼핑
#        yes24 예스24 · kyobo 교보문고 · wconcept 더블유컨셉 · cjthemarket CJ더마켓 · klook 클룩
#   - 링크프라이스는 "네트워크"라서 상품 직링크는 머천트 사이트 URL(링크프라이스 딥링크)을 그 머천트 키에 넣는다.
#   - 새 채널도 링크 우선순위(직링크 → linkTemplate → searchTemplate → fallback)는 그대로다.
AFFILIATE_CHANNELS = (
    "coupang", "naver", "oliveyoung", "musinsa", "kream", "29cm", "ably", "kakaogift",
    "ohou", "gmarket", "auction", "lotteon", "tossshopping", "yes24", "kyobo",
    "wconcept", "cjthemarket", "klook",
    "sanrio", "tenbyten", "daiso", "cvs",
)

# 제휴 네트워크 메타데이터 — 링크 생성·정산 확인 때 쓰는 식별자(비밀값 아님·공개용 코드).
AFFILIATE_NETWORKS = {
    "coupang": {"partner": "쿠팡파트너스", "id_label": "추적 코드", "id": "AF4426026"},
    "linkprice": {"partner": "링크프라이스", "id_label": "사이트 코드", "id": "A100711753",
                  "merchants": ("gmarket", "auction", "lotteon", "tossshopping", "yes24",
                                "kyobo", "wconcept", "cjthemarket", "klook")},
    "ohou": {"partner": "오늘의집 큐레이터", "id_label": "계정", "id": "FEAR_OF_GOD",
             "reward_rate": 0.03},
}

# 링크프라이스 승인 머천트(키 → 표시 이름) — 수집·태깅·리포트에서 같은 이름을 쓴다.
LINEPRICE_MERCHANTS = {
    "gmarket": "G마켓",
    "auction": "옥션",
    "lotteon": "롯데온",
    "tossshopping": "토스쇼핑",
    "yes24": "예스24",
    "kyobo": "교보문고",
    "wconcept": "더블유컨셉",
    "cjthemarket": "CJ더마켓",
    "klook": "클룩",
}

# 신규 제휴처 10곳 — 판매처 이름 → 채널 키(수집 태깅 → affiliate_links 키 연결용).
AFFILIATE_STORE_KEYS = {
    "오늘의집": "ohou",
    "G마켓": "gmarket",
    "옥션": "auction",
    "롯데온": "lotteon",
    "토스쇼핑": "tossshopping",
    "예스24": "yes24",
    "교보문고": "kyobo",
    "더블유컨셉": "wconcept",
    "CJ더마켓": "cjthemarket",
    "클룩": "klook",
}


def affiliate_key_for_store(store: str) -> str:
    """판매처 이름으로 제휴 채널 키를 찾는다(없으면 빈 문자열)."""
    name = (store or "").strip()
    if not name:
        return ""
    if name in AFFILIATE_STORE_KEYS:
        return AFFILIATE_STORE_KEYS[name]
    for label, key in AFFILIATE_STORE_KEYS.items():
        if label and label in name:
            return key
    return ""


_AFFILIATE_CONFIG_PATH = HERE / "affiliate-config.js"
_AFFILIATE_CONFIG_STORES_RE = re.compile(r"stores\s*:\s*\[([^\]]*)\]", re.S)


def affiliate_config_channels():
    """affiliate-config.js 의 stores 목록을 읽는다(파일이 없거나 못 읽으면 None)."""
    try:
        src = _AFFILIATE_CONFIG_PATH.read_text(encoding="utf-8")
    except OSError:
        return None
    match = _AFFILIATE_CONFIG_STORES_RE.search(src)
    if not match:
        return None
    return tuple(item.strip().strip('"\'')
                 for item in match.group(1).split(",") if item.strip())


def affiliate_config_mismatches():
    """AFFILIATE_CHANNELS 와 affiliate-config.js stores 키가 어긋난 곳(양방향)."""
    config_keys = affiliate_config_channels()
    if config_keys is None:
        return []
    here, there = set(AFFILIATE_CHANNELS), set(config_keys)
    return sorted(here - there) + sorted(there - here)

# 사람이 직접 넣은 값 — 병합·재수집 때 절대 덮어쓰거나 삭제하지 않는다.
PRESERVED_ITEM_FIELDS = ("affiliate_links", "image", "imageCredit", "price_table")

INLINE_FALLBACK_FILES = ("index.html", "card-generator.html")
_INLINE_FALLBACK_RE = re.compile(
    r'(<script id="fallback-data" type="application/json">)(.*?)(</script>)', re.S)


def item_affiliate_links(item):
    """아이템의 affiliate_links 를 항상 dict 로 돌려준다."""
    links = item.get("affiliate_links") if isinstance(item, dict) else None
    return links if isinstance(links, dict) else {}


def normalize_affiliate_url(url: str) -> str:
    """제휴 직링크 검증·정리. http(s) URL 이 아니면 ValueError."""
    value = (url or "").strip()
    if not value:
        raise ValueError("URL이 비어 있음")
    if not re.match(r"^https?://\S+$", value, re.I):
        raise ValueError("http(s):// 로 시작하는 URL만 넣을 수 있음: %s" % value)
    return value


def sync_inline_fallback(data=None):
    """data.json 을 index.html·card-generator.html 의 인라인 폴백에 그대로 반영한다.

    (build.py 가 없는 환경에서도 file:// 미리보기와 배포본이 같은 데이터를 갖게 한다)
    """
    if data is None:
        data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    changed = []
    for name in INLINE_FALLBACK_FILES:
        path = HERE / name
        if not path.exists():
            continue
        src = path.read_text(encoding="utf-8")
        new_src, count = _INLINE_FALLBACK_RE.subn(
            lambda m: m.group(1) + payload + m.group(3), src, count=1)
        if count and new_src != src:
            path.write_text(new_src, encoding="utf-8")
            changed.append(name)
    return changed


def preserve_item_fields(new_items, existing_items):
    """새로 병합되는 아이템에 같은 id 의 기존 아이템이 있으면 사람이 넣은 값을 되살린다.

    수집 스크립트가 같은 상품을 다시 만들어 내도 제휴 직링크·이미지·가격표는 남는다.
    """
    by_id = {it.get("id"): it for it in existing_items if isinstance(it, dict) and it.get("id")}
    kept = 0
    for item in new_items:
        old = by_id.get(item.get("id"))
        if not old:
            continue
        for field in PRESERVED_ITEM_FIELDS:
            if field not in old:
                continue
            old_value = old[field]
            if old_value in (None, "", [], {}):
                if field not in item:
                    item[field] = old_value
                continue
            if item.get(field) != old_value:
                item[field] = old_value
                kept += 1
    return kept


def guard_existing_items(items, original_items):
    """병합 결과의 기존 아이템에서 보존 필드를 원본 값으로 되돌린다(최종 방어선).

    어떤 경로로든 기존 아이템의 affiliate_links·image·imageCredit·price_table 이
    바뀌면 이 함수가 원본으로 돌려놓는다. 값이 비어 있는 경우도 삭제로 보지 않는다.
    """
    origin = {it.get("id"): it for it in original_items if isinstance(it, dict) and it.get("id")}
    restored = 0
    for item in items:
        old = origin.get(item.get("id"))
        if not old:
            continue
        for field in PRESERVED_ITEM_FIELDS:
            if field in old and item.get(field) != old[field]:
                item[field] = old[field]
                restored += 1
    return restored


def verify_data(verbose=True):
    """data.json 무결성 + affiliate_links + 인라인 폴백 일치를 점검한다."""
    problems = []
    try:
        raw = DATA_PATH.read_text(encoding="utf-8")
        data = json.loads(raw)
    except Exception as exc:  # noqa: BLE001
        print("[!] data.json 을 읽지 못했습니다: %s" % exc, file=sys.stderr)
        return ["data.json 파싱 실패"]

    problems += validate_data(data)
    items = data.get("items") or []
    per_channel = {key: 0 for key in AFFILIATE_CHANNELS}
    links_total = 0
    with_direct = 0
    unknown_channels = {}
    for item in items:
        links = item_affiliate_links(item)
        if links:
            with_direct += 1
        for channel, url in links.items():
            if channel not in AFFILIATE_CHANNELS:
                unknown_channels[channel] = unknown_channels.get(channel, 0) + 1
                continue
            try:
                normalize_affiliate_url(url)
            except ValueError as exc:
                problems.append("%s affiliate_links['%s']: %s" % (item.get("id"), channel, exc))
                continue
            per_channel[channel] += 1
            links_total += 1

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    inline_state = []
    for name in INLINE_FALLBACK_FILES:
        path = HERE / name
        if not path.exists():
            inline_state.append((name, "파일 없음"))
            continue
        src = path.read_text(encoding="utf-8")
        match = _INLINE_FALLBACK_RE.search(src)
        if not match:
            inline_state.append((name, "fallback-data 없음"))
            continue
        if match.group(2) != payload:
            inline_state.append((name, "data.json 과 다름"))
            problems.append("%s 인라인 폴백이 data.json 과 다릅니다 (--sync-fallback 로 맞춤)" % name)
        else:
            inline_state.append((name, "일치"))

    if verbose:
        total = len(items)
        print("=" * 78)
        print("오늘의키티 데이터 검증 · data.json (%s)" % (data.get("updated") or "-"))
        print("=" * 78)
        print("상품 %d건 · 직링크 보유 %d건 · 미연결 %d건 · 직링크 %d개" % (
            total, with_direct, total - with_direct, links_total))
        if links_total:
            print("채널별 직링크: " + " · ".join(
                "%s %d" % (k, v) for k, v in per_channel.items() if v))
        empty_channels = [k for k, v in per_channel.items() if not v]
        print("미연결 채널(%d): " % len(empty_channels) + " · ".join(empty_channels[:8])
              + (" …" if len(empty_channels) > 8 else ""))
        # 채널 키 호환성 — AFFILIATE_CHANNELS 와 affiliate-config.js stores 가 어긋나면 버튼이 죽는다.
        if affiliate_config_channels() is None:
            print("제휴 설정 대조: affiliate-config.js 없음(로컬) — 배포본과 키를 맞춰야 함")
        else:
            diff = affiliate_config_mismatches()
            if diff:
                problems.append("affiliate-config.js stores 와 AFFILIATE_CHANNELS 불일치: %s" % ", ".join(diff))
                print("[!] 제휴 설정 대조: 불일치 %s" % ", ".join(diff))
            else:
                print("제휴 설정 대조: affiliate-config.js stores %d곳 = AFFILIATE_CHANNELS %d곳 일치" % (
                    len(affiliate_config_channels() or ()), len(AFFILIATE_CHANNELS)))
        bundle_hits = [(item.get("id") or "", seller_bundle_issue(item.get("title") or ""))
                       for item in items if seller_bundle_issue(item.get("title") or "")]
        print("판매처 묶음 제목 경고: %d건%s" % (
            len(bundle_hits), (" (" + ", ".join(i for i, _ in bundle_hits[:5]) + ")") if bundle_hits else ""))
        # 아카이브 확정 스키마(2026-12-13) — 로컬 archive.json 이 있으면 build_archive.py 와 같은 기준으로 검사한다.
        archive_file = HERE / ARCHIVE_PATH
        if archive_file.exists():
            try:
                archive_data = json.loads(archive_file.read_text(encoding="utf-8"))
                archive_problems = archive_file_problems(archive_data)
            except Exception as exc:  # noqa: BLE001
                archive_data = {}
                archive_problems = ["archive.json 파싱 실패: %s" % exc]
            archive_items = archive_data.get("items") or []
            print("아카이브: %s %d점 · %s · 스키마 %s" % (
                ARCHIVE_PATH, len(archive_items),
                "통과" if not archive_problems else "문제 %d건" % len(archive_problems),
                ARCHIVE_SCHEMA_VERSION))
            problems += ["archive.json: %s" % p for p in archive_problems[:5]]
        else:
            print("아카이브: 로컬 %s 없음 — 확정 스키마 후보만 생성한다(`--archive-plan`)" % ARCHIVE_PATH)
        if unknown_channels:
            print("[!] 알 수 없는 채널 키: %s" % ", ".join("%s(%d)" % kv for kv in unknown_channels.items()))
        print("인라인 폴백: " + " · ".join("%s %s" % (n, s) for n, s in inline_state))
        # 등록 품질 게이트·홈 상단 밀도·하단 이동 대상 (2026-12-12 확정 영구 규칙) — 읽기 전용 안내
        report = registration_report(items)
        gate_missing = {}
        for item in items:
            for label in quality_gate(item)["missing"]:
                gate_missing[label] = gate_missing.get(label, 0) + 1
        gate_fail_total = sum(1 for item in items if not quality_gate(item)["ok"])
        print("품질 게이트: 통과 %d건 · 미달 %d건 (사진 %d · 가격 %d · 판매처 %d 누락) · 상단 목표 약 %d건" % (
            len(items) - gate_fail_total, gate_fail_total,
            gate_missing.get("실물 사진", 0), gate_missing.get("정확한 가격", 0),
            gate_missing.get("판매처", 0), TOP_DENSITY_TARGET))
        role_counts = report.get("by_role") or {}
        if role_counts:
            ordered = sorted(role_counts.items(),
                             key=lambda kv: PRODUCT_ROLE_ORDER.index(kv[0]) if kv[0] in PRODUCT_ROLE_ORDER else 9)
            print("상품 역할: " + " · ".join("%s(%s) %d" % (role_label(k) or k, k, v) for k, v in ordered))
        theme_counts = report.get("by_theme") or {}
        if theme_counts:
            print("시즌 테마: " + " · ".join("%s %d" % (k, v) for k, v in theme_counts.items()))
        print("홈 상단 유지: %d건 · %s · 하단 이동 대상 %d건" % (
            report["top_count"], report["state"], len(report["below"])))
        if report["below"]:
            ids = [entry["id"] for entry in report["below"]]
            print("  하단 이동 대상 %d건: %s%s" % (
                len(ids), ", ".join(ids[:8]), " …" if len(ids) > 8 else ""))
        if problems:
            print("-" * 78)
            for p in problems[:20]:
                print("  [문제] %s" % p)
            if len(problems) > 20:
                print("  … %d건 더" % (len(problems) - 20))
            print("결과: 실패 (%d건)" % len(problems))
        else:
            print("결과: 통과")
        print("=" * 78)
    return problems


def cmd_set_affiliate(item_id: str, channel: str, url: str):
    """--set-affiliate ITEM_ID CHANNEL URL — 상품 하나에 제휴 직링크 한 줄로 꽂기."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    items = data.get("items") or []
    target = next((it for it in items if it.get("id") == item_id), None)
    if target is None:
        print("[!] id '%s' 를 찾지 못했습니다." % item_id, file=sys.stderr)
        near = difflib.get_close_matches(item_id, [str(it.get("id")) for it in items], n=3, cutoff=0.4)
        if near:
            print("    비슷한 id: %s" % ", ".join(near), file=sys.stderr)
        return 2
    if channel not in AFFILIATE_CHANNELS:
        print("[!] 알 수 없는 채널 '%s'. 사용 가능: %s" % (channel, ", ".join(AFFILIATE_CHANNELS)),
              file=sys.stderr)
        return 2
    try:
        clean = normalize_affiliate_url(url)
    except ValueError as exc:
        print("[!] %s" % exc, file=sys.stderr)
        return 2

    links = item_affiliate_links(target)
    before = links.get(channel, "")
    links[channel] = clean
    target["affiliate_links"] = links

    problems = validate_data(data)
    if problems:
        print("[!] 검증 실패로 저장하지 않았습니다:", file=sys.stderr)
        for p in problems[:5]:
            print("    %s" % p, file=sys.stderr)
        return 1

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP_DIR / ("data-%s.json" % now().strftime("%Y%m%d-%H%M%S-%f"))
    shutil.copy2(DATA_PATH, backup_path)
    DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    changed = sync_inline_fallback(data)

    # 이 상품의 제휴 채널 현황 — 새 제휴처(오늘의집·링크프라이스 머천트)까지 포함해 센다.
    aff_channels = [k for k in AFFILIATE_CHANNELS
                    if k not in ("sanrio", "tenbyten", "daiso", "cvs")]
    left = [k for k in aff_channels if not links.get(k)]
    print("=" * 78)
    print("제휴 직링크 설정 · %s" % item_id)
    print("  상품: %s" % (target.get("title") or "-"))
    print("  채널: %s" % channel)
    print("  이전: %s" % (before or "(없음)"))
    print("  이후: %s" % clean)
    print("  저장: data.json · 백업 %s" % backup_path.relative_to(HERE))
    if changed:
        print("  인라인 폴백 갱신: %s" % ", ".join(changed))
    print("  이 상품 직링크: %d/%d 채널%s" % (
        len([k for k in aff_channels if links.get(k)]), len(aff_channels),
        (" · 남은 채널 " + ", ".join(left[:6]) + (" …" if len(left) > 6 else "")) if left else " (제휴 채널 전체 연결)"))
    print("  다음: python3 collect_news.py --verify")
    print("=" * 78)
    return 0


# ---------------------------------------------------------------------------
# GA4 피드백 루프 (#5)
# ---------------------------------------------------------------------------
# GA4(G-Q8MB34WJS9)의 클릭·전환 비중을 JSON 한 장으로 받아 수집 우선순위·콘텐츠 비중을 바꾼다.
# 구조(예시는 ga4-weights.example.json):
#   {"period": "2026-12-05~2026-12-12", "source": "GA4 …",
#    "content_type": {"sale": 0.42, "popup": 0.31, "bestseller": 0.18, …},
#    "keywords": {"키티": 120, "팝업": 80, "베스트": 55, …},
#    "items": {"<아이템 id>": 0.12, …}}
# GA4 는 브라우저에서만 측정되므로 스크립트가 직접 읽지 않는다(사람이 보고서 내보내기 파일을 둔다).
GA4_WEIGHTS_PATH = HERE / "ga4-weights.json"


def load_ga4_weights(path=None):
    """GA4 가중치 JSON 읽기. 없거나 깨지면 None (수집은 기존 순서대로 돈다)."""
    target = pathlib.Path(path) if path else GA4_WEIGHTS_PATH
    if not target.exists():
        return None
    try:
        raw = json.loads(target.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        print("[!] GA4 가중치 파일을 읽지 못했습니다(%s): %s" % (target, exc), file=sys.stderr)
        return None
    if not isinstance(raw, dict):
        return None
    weights = {
        "path": str(target),
        "period": raw.get("period") or "-",
        "source": raw.get("source") or "GA4",
        "content_type": raw.get("content_type") if isinstance(raw.get("content_type"), dict) else {},
        "keywords": raw.get("keywords") if isinstance(raw.get("keywords"), dict) else {},
        "items": raw.get("items") if isinstance(raw.get("items"), dict) else {},
    }
    return weights


def ga4_bonus(cand, weights):
    """GA4 비중에 따른 가산점(최대 +6). 후보 정렬에만 쓰고 점수 자체는 바꾸지 않는다."""
    if not weights:
        return 0.0
    bonus = 0.0
    share = (weights.get("content_type") or {}).get(cand.get("content_type") or "sale")
    if isinstance(share, (int, float)):
        bonus += max(0.0, min(1.0, float(share))) * 2.0
    kw = weights.get("keywords") or {}
    keyword = cand.get("dm_keyword") or ""
    if kw and keyword in kw:
        top = max(v for v in kw.values() if isinstance(v, (int, float))) or 1
        value = kw.get(keyword) or 0
        if isinstance(value, (int, float)):
            bonus += 2.0 * max(0.0, min(1.0, float(value) / float(top)))
    items = weights.get("items") or {}
    value = items.get(cand.get("id"))
    if isinstance(value, (int, float)):
        bonus += 2.0 * max(0.0, min(1.0, float(value)))
    return round(bonus, 3)


def domains_from_weights(weights):
    """--domains auto: GA4 비중이 큰 순서로 영역을 고른다(최소 상위 3개 + sale)."""
    if not weights or not weights.get("content_type"):
        return list(CONTENT_TYPES)
    shares = {k: float(v) for k, v in weights["content_type"].items()
              if k in DOMAIN_SOURCES and isinstance(v, (int, float))}
    ordered = [k for k, _v in sorted(shares.items(), key=lambda kv: -kv[1])]
    picked = [d for d in ordered if d in DOMAIN_SOURCES][:3]
    if "sale" not in picked:
        picked.insert(0, "sale")
    return picked or list(CONTENT_TYPES)


# ---------------------------------------------------------------------------
# 이미지 공백 보완 (#2)
# ---------------------------------------------------------------------------
IMAGE_DIR = HERE / "assets" / "items"
NAVER_IMAGE_MIN_BYTES = 2000
# og:image 가 로고·아이콘이면 상품/행사 이미지로 보지 않는다.
GENERIC_IMAGE_HINTS = (
    "logo", "og-default", "og_default", "sns_ci", "og_musinsa", "favicon",
    "icon", "btn_", "/i_", "sprite", "blank", "noimage", "no_image", "share_default",
    "profile_images", "/profile/", "default_", "placeholder",
)
# SNS 프로필/JS 셸 페이지는 상품 이미지를 안 준다(프로필 사진이 걸린다).
NO_OG_HOSTS = ("x.com", "twitter.com", "instagram.com")
PRODUCT_TOKEN_PATTERNS = (
    r"[?&]sndVal=([A-Za-z0-9]+)",
    r"[?&]goodsNo=([A-Za-z0-9]+)",
    r"/goods/(\d+)",
    r"[?&]no=(\d+)",
    r"[?&]pdNo=(\d+)",
    r"/products/(\d+)",
    r"/catalog/(\d+)",
)


def product_token(url: str) -> str:
    """상품 링크에서 상품 번호만 뽑는다(몰이 달라도 같은 상품인지 대조하는 열쇠)."""
    for pattern in PRODUCT_TOKEN_PATTERNS:
        match = re.search(pattern, url or "")
        if match:
            return match.group(1)
    return ""


def naver_shopping_rows(query: str, timeout: float = 15.0):
    """네이버 쇼핑 검색 한 번 — 상품명·가격·이미지·상품번호를 돌려준다."""
    status, text, _error = http_get(NAVER_SHOP_URL.format(q=urllib.parse.quote_plus(query)), timeout=timeout)
    if status != 200 or not text:
        return []
    return parse_naver_shopping(text)


def image_queries_for(item):
    """이미지·가격 재확인용 검색어 후보(제목 → 괄호 제거 → 브랜드 키워드만)."""
    title = clean_text(item.get("title") or "")
    bare = re.sub(r"[\[\](){}]", " ", title)
    bare = re.sub(r"\s+", " ", bare).strip()
    queries = [title, bare]
    short = " ".join(bare.split()[:3])
    if short and short != bare:
        queries.append(short)
    store = item.get("store") or ""
    if store and store not in ("", "판매처 미확인"):
        queries.append("%s %s" % (store, short or bare[:40]))
    seen, out = set(), []
    for q in queries:
        q = q.strip()
        if q and q not in seen:
            seen.add(q)
            out.append(q)
    return out[:4]


def find_naver_image(item):
    """같은 상품번호가 붙은 네이버 쇼핑 상품의 썸네일을 찾는다(불일치면 None)."""
    token = product_token(item.get("link") or "")
    if not token:
        return None
    for query in image_queries_for(item):
        for row in naver_shopping_rows(query):
            if token not in (row.get("link") or ""):
                continue
            image = (row.get("image") or "").strip()
            if not image.startswith("http"):
                continue
            credit = "네이버 쇼핑 · %s" % (clean_text(row.get("press") or "") or "판매처")
            return {"image": image, "credit": credit, "evidence": "네이버 쇼핑 상품번호 %s 일치" % token}
    return None


def og_image_of(url: str, timeout: float = 12.0):
    """페이지의 og:image → (없거나 로고면) 본문 첫 상품/행사 이미지. 로고·아이콘은 버린다."""
    if not (url or "").startswith("http"):
        return None
    host = urllib.parse.urlsplit(url).netloc.replace("www.", "").lower()
    if any(host.endswith(bad) for bad in NO_OG_HOSTS):
        return {"error": "%s 페이지는 og:image 를 주지 않음(JS 렌더)" % host}
    status, text, error = http_get(url, timeout=timeout, retries=0)
    if status != 200 or not text:
        return {"error": error or "HTTP %s" % status}
    candidates = []
    for pattern in (r'<meta[^>]+(?:property|name)=["\']og:image["\'][^>]*content=["\']([^"\']+)',
                    r'<meta[^>]+content=["\']([^"\']+)["\'][^>]*(?:property|name)=["\']og:image'):
        candidates += re.findall(pattern, text, re.I)
    # og:image 가 로고·기본 이미지인 사이트(행사 페이지 등)는 본문 이미지까지 본다.
    for match in re.finditer(r'<img[^>]+src=["\']([^"\']+)["\']', text, re.I):
        candidates.append(match.group(1))
    for raw in candidates[:30]:
        image = html_lib.unescape(raw).strip()
        if not image.startswith("http"):
            image = urllib.parse.urljoin(url, image)
        low = image.lower()
        if any(hint in low for hint in GENERIC_IMAGE_HINTS):
            continue
        if low.endswith(".svg") or low.startswith("data:"):
            continue
        return {"image": image, "credit": host, "evidence": "%s 페이지 이미지" % host}
    return {"error": "og:image·본문 이미지에서 상품 사진 없음"}


def normalize_image_file(path: pathlib.Path):
    """저장된 사진을 카드·허브에 쓰기 좋게 정리한다(비율 유지 + 세로로 긴 배너는 상단 크롭).

    - JPEG 로 통일(원본이 PNG·WebP여도 .jpg 파일명과 내용을 맞춘다)
    - 긴 변 1200px 로 줄인다
    - 세로/가로 비가 2.5배를 넘는 이벤트 배너는 상단 정사각형(4:5)만 남긴다
    """
    try:
        from PIL import Image
    except Exception:  # noqa: BLE001 - PIL 없는 환경이면 원본 그대로
        return
    try:
        with Image.open(path) as im:
            im = im.convert("RGB")
            width, height = im.size
            if width and height / float(width) > 2.5:
                im = im.crop((0, 0, width, min(height, int(width * 1.25))))
            im.thumbnail((1200, 1200), Image.LANCZOS)
            im.save(path, "JPEG", quality=88, optimize=True)
    except Exception:  # noqa: BLE001
        return


def download_image(url: str, dest: pathlib.Path):
    """이미지를 내려받아 파일로 저장. 성공하면 (True, 크기) 아니면 (False, 이유)."""
    status, _text, error = 0, "", None
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        LIMITER.wait(url)
        with urllib.request.urlopen(req, timeout=20) as resp:
            status = resp.status
            raw = resp.read()
    except Exception as exc:  # noqa: BLE001
        return False, "%s: %s" % (type(exc).__name__, exc)
    if status != 200:
        return False, error or "HTTP %s" % status
    if len(raw) < NAVER_IMAGE_MIN_BYTES:
        return False, "파일이 너무 작음(%d bytes)" % len(raw)
    if not (raw[:2] == b"\xff\xd8" or raw[:8].startswith(b"\x89PNG") or raw[:4] == b"GIF8" or raw[:4] == b"RIFF"):
        return False, "이미지 형식 아님"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
    normalize_image_file(dest)
    return True, dest.stat().st_size


def fill_missing_images(data, base: date, only_ids=None, dry_run=False, try_og=True):
    """image 가 빈 항목만 채운다. 이미 있는 image/imageCredit 은 절대 건드리지 않는다.

    반환: {"filled": [...], "failed": [...], "skipped": n}
    """
    items = data.get("items") or []
    allow = set(only_ids) if only_ids else None
    stamp = now().strftime("%Y%m%d%H")
    filled, failed = [], []
    skipped = 0
    for item in items:
        if allow is not None and item.get("id") not in allow:
            continue
        if (item.get("image") or "").strip():
            skipped += 1
            continue
        found = find_naver_image(item)
        source = "naver"
        if not found and try_og:
            found = og_image_of(item.get("link") or "")
            source = "og"
        if not found or not found.get("image"):
            reason = (found or {}).get("error") or "상품번호 일치 이미지·og:image 없음"
            failed.append({"id": item.get("id"), "title": item.get("title"), "reason": reason})
            continue
        rel = "./assets/items/%s.jpg?v=%s" % (item.get("id"), stamp)
        dest = IMAGE_DIR / ("%s.jpg" % item.get("id"))
        if dry_run:
            filled.append({"id": item.get("id"), "source": source, "image": rel,
                           "credit": found.get("credit"), "evidence": found.get("evidence"), "dry_run": True})
            continue
        ok, detail = download_image(found["image"], dest)
        if ok:
            item["image"] = rel
        else:
            # 내려받기만 실패하면 원본 URL 을 그대로 쓴다(사진은 맞고, 파일만 로컬에 없음)
            item["image"] = found["image"]
            detail = "%s (원본 URL 사용)" % detail
        item["imageCredit"] = found.get("credit") or ""
        item["imageSource"] = found["image"]
        filled.append({"id": item.get("id"), "source": source, "image": item["image"],
                       "credit": item["imageCredit"], "evidence": found.get("evidence"),
                       "file": str(dest.relative_to(HERE)) if ok else None, "note": None if ok else detail})
        time.sleep(0.3)
    return {"filled": filled, "failed": failed, "skipped": skipped}


def cmd_fill_images(args):
    """--fill-images: data.json 의 빈 image 를 실제 확인된 상품/기사 이미지로 채운다."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    base = date.fromisoformat(args.date) if args.date else now().date()
    only = [s.strip() for s in (args.only or "").split(",") if s.strip()] or None
    result = fill_missing_images(data, base, only_ids=only, dry_run=args.dry_run)
    print("=" * 78)
    print("이미지 공백 보완 · image 가 빈 항목만 (dry_run=%s)" % ("예" if args.dry_run else "아니오"))
    print("=" * 78)
    for entry in result["filled"]:
        print("  [채움] %-34s %-6s %s" % (entry["id"], entry["source"], entry["image"][:64]))
        print("         근거: %s · 출처 표기: %s" % (entry.get("evidence") or "-", entry.get("credit") or "-"))
    for entry in result["failed"]:
        print("  [보류] %-34s %s" % (entry["id"], entry["reason"]))
    print("-" * 78)
    print("채움 %d건 · 보류 %d건 · 이미 있음 %d건" % (len(result["filled"]), len(result["failed"]), result["skipped"]))
    if not args.dry_run and result["filled"]:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        backup_path = BACKUP_DIR / ("data-%s.json" % now().strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(DATA_PATH, backup_path)
        DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        changed = sync_inline_fallback(data)
        print("저장: data.json · 백업 %s" % backup_path.relative_to(HERE))
        if changed:
            print("인라인 폴백 갱신: %s" % ", ".join(changed))
        print("다음: python3 collect_news.py --verify")
    print("=" * 78)
    return 0


# ---------------------------------------------------------------------------
# 만료·가격 공백 위생 관리 (#4)
# ---------------------------------------------------------------------------


def item_end_date(item):
    """아이템의 종료일(period_end > dday.to). 없으면 None."""
    candidates = [item.get("period_end"), (item.get("dday") or {}).get("to")]
    for value in candidates:
        if not value or not isinstance(value, str):
            continue
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            continue
    return None


def item_price_gap(item):
    """가격이 비었거나 '확인 필요'로만 채워져 있으면 True.

    팝업·팬덤·글로벌은 원래 가격 항목이 없다 → 가격 공백으로 세지 않는다.
    """
    if (item.get("content_type") or "sale") not in ("sale", "bestseller"):
        return False
    if not (item.get("price") or "").strip():
        return True
    for row in item.get("price_table") or []:
        price = str(row.get("price") or "")
        if not price.strip() or "확인 필요" in price or "확인" == price.strip():
            return True
    return False


def lookup_price(item):
    """네이버 쇼핑에서 같은 상품번호의 현재 노출가를 찾는다(불일치면 None)."""
    token = product_token(item.get("link") or "")
    if not token:
        return None
    for query in image_queries_for(item):
        for row in naver_shopping_rows(query):
            if token not in (row.get("link") or ""):
                continue
            price = won(row.get("price_value") or 0)
            if price:
                return {"price": price, "press": clean_text(row.get("press") or ""), "evidence": token}
    return None


def cmd_hygiene(args):
    """--hygiene: 기간 만료·가격 공백을 찾아 보고하고, --fix/--mark 로 표시만 남긴다."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    today = date.fromisoformat(args.date) if args.date else now().date()
    items = data.get("items") or []
    expired, gaps, fixed, unfixed = [], [], [], []
    collab_missing = []
    for item in items:
        end = item_end_date(item)
        if end and end < today:
            expired.append({"id": item.get("id"), "title": item.get("title"),
                            "end": end.isoformat(), "days": (today - end).days,
                            "content_type": item.get("content_type") or "sale"})
        if item_price_gap(item):
            gaps.append(item)
        if item.get("collab_product"):
            continue
        plan = collab_plan(item)
        if plan["missing_products"]:
            collab_missing.append({"id": item.get("id"), "title": item.get("title")})
    for item in gaps:
        found = lookup_price(item)
        if found:
            fixed.append({"id": item.get("id"), "price": found["price"],
                          "press": found["press"], "evidence": found["evidence"]})
            if args.fix:
                if not (item.get("price") or "").strip():
                    item["price"] = found["price"]
                for row in item.get("price_table") or []:
                    if not str(row.get("price") or "").strip() or "확인 필요" in str(row.get("price") or ""):
                        row["price"] = found["price"]
                item["priceChecked"] = today.isoformat()
                item["priceSource"] = "네이버 쇼핑 상품번호 %s" % found["evidence"]
        else:
            unfixed.append({"id": item.get("id"), "title": item.get("title")})
    if args.mark:
        for entry in expired:
            target = next((it for it in items if it.get("id") == entry["id"]), None)
            if target is not None:
                target["expired"] = True
                target["expiredOn"] = entry["end"]
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    report_path = DAILY_DIR / ("%s-hygiene.md" % today.isoformat())
    lines = ["# %s 만료·가격 공백 위생 점검" % today.isoformat(), "",
             "- 실행: `python3 work/hellokitty-hub/collect_news.py --hygiene%s%s`" % (
                 " --fix" if args.fix else "", " --mark" if args.mark else ""),
             "- 대상: data.json 아이템 %d건 · 만료 %d건 · 가격 공백 %d건" % (len(items), len(expired), len(gaps)), ""]
    lines.append("## 1. 기간 만료(%d건)" % len(expired))
    lines.append("")
    if not expired:
        lines.append("- 만료된 항목이 없습니다.")
    for entry in expired:
        lines.append("- `%s` %s — 종료 %s (%d일 지남) · %s" % (
            entry["id"], (entry["title"] or "")[:40], entry["end"], entry["days"], entry["content_type"]))
    lines.append("")
    lines.append("## 2. 가격 공백 재확인(%d건 · 확인 %d건 · 미확인 %d건)" % (len(gaps), len(fixed), len(unfixed)))
    lines.append("")
    for entry in fixed:
        lines.append("- `%s` → %s (%s, 네이버 쇼핑 상품번호 %s)%s" % (
            entry["id"], entry["price"], entry["press"], entry["evidence"],
            " · data.json 반영" if args.fix else " · --fix 로 반영"))
    for entry in unfixed:
        lines.append("- `%s` %s — 노출가 확인 실패(직접 확인 필요)" % (entry["id"], (entry["title"] or "")[:40]))
    lines.append("")
    lines.append("## 3. 팝업·콜라보 상품 세트 미연결(%d건)" % len(collab_missing))
    lines.append("")
    if not collab_missing:
        lines.append("- 모든 팝업·콜라보 항목에 상품 세트가 연결되었습니다.")
    for entry in collab_missing:
        lines.append("- `%s` %s — `products[]` 부터 채운다(발행 보류)" % (entry["id"], (entry["title"] or "")[:40]))
    lines.append("")
    # 4·5장: 상품 역할 3분류 + 등록 품질 게이트·홈 상단 밀도 (2026-12-12 확정 영구 규칙)
    report = registration_report(items, today)
    gate_fail = [entry for entry in report["below"] if not entry["gate"]["ok"]]
    ended_rows = [entry for entry in report["below"] if entry["ended"]]
    no_alt = [entry for entry in ended_rows if not entry["alternative"]]
    lines.append("## 4. 상품 역할 3분류 (미끼용 · 수익 회수용 · 차별화용)")
    lines.append("")
    lines.append("| 역할 | 설명 | 건수 |")
    lines.append("|---|---|---|")
    for key in PRODUCT_ROLE_ORDER:
        info = PRODUCT_ROLES[key]
        lines.append("| %s(%s) | %s | %d |" % (info["label"], key, info["desc"],
                                             report["by_role"].get(key, 0)))
    lines.append("")
    for key in PRODUCT_ROLE_ORDER:
        lines.append("- **%s**: %s" % (PRODUCT_ROLES[key]["label"], PRODUCT_ROLES[key]["rule"]))
    if report.get("by_theme"):
        lines.append("- 시즌 테마: " + " · ".join("%s %d건" % (k, v) for k, v in report["by_theme"].items()))
    else:
        lines.append("- 시즌 테마: 이번 달 테마(연말 선물·데스크테리어)에 걸린 항목이 없습니다.")
    lines.append("")
    lines.append("## 5. 등록 품질 게이트 · 홈 상단 밀도 · 하단 이동 대상")
    lines.append("")
    lines.append("- 품질 게이트(실물 사진 + 정확한 가격 + 판매처): **통과 %d건 · 미달 %d건**" % (
        report["top_count"], len(gate_fail)))
    lines.append("- 홈 상단 밀도: **%s**" % report["state"])
    lines.append("- 하단 이동 대상: **%d건** (게이트 미달 %d · 종료·품절 %d · 그중 대체 구매처 없음 %d)" % (
        len(report["below"]), len(gate_fail), len(ended_rows), len(no_alt)))
    lines.append("")
    for entry in report["below"][:60]:
        lines.append("- `%s` %s — %s · %s" % (
            entry["id"], (entry["title"] or "")[:34], entry["role_label"],
            " / ".join(entry["reasons"])))
    if len(report["below"]) > 60:
        lines.append("- … %d건 더" % (len(report["below"]) - 60))
    lines.append("")
    lines.append("> 등록은 실물 사진·정확한 가격·판매처(제휴 우선) 세 가지가 모두 확인된 상품만. 끝난 팝업·품절템 중 대체 구매처가 없는 항목은 지우지 않고 하단으로 내려 홈 상단 약 %d건 밀도를 유지한다. 미끼용 품절템은 크림·당근 리셀 또는 쿠팡 유사템 대체 링크를 붙이면 대체 구매처 있음으로 계산된다." % TOP_DENSITY_TARGET)
    lines.append("> 만료 항목은 지우지 않는다. `--mark` 로 expired 표시만 남기고, 카드·DM 대상에서 뺀다.")
    report_path.write_text("\n".join(lines), encoding="utf-8")

    print("=" * 78)
    print("위생 점검 · %s · data.json %d건" % (today.isoformat(), len(items)))
    print("=" * 78)
    print("만료 %d건 · 가격 공백 %d건 (확인 %d · 미확인 %d)" % (len(expired), len(gaps), len(fixed), len(unfixed)))
    for entry in expired[:10]:
        print("  [만료] %-32s 종료 %s (%d일 지남)" % (entry["id"], entry["end"], entry["days"]))
    for entry in fixed[:10]:
        print("  [가격] %-32s %s%s" % (entry["id"], entry["price"], " · 반영" if args.fix else ""))
    for entry in unfixed[:10]:
        print("  [미확인] %-30s %s" % (entry["id"], (entry["title"] or "")[:36]))
    print("역할: 미끼 %d · 수익 %d · 차별화 %d · 시즌 테마 %s" % (
        report["by_role"].get("bait", 0), report["by_role"].get("revenue", 0),
        report["by_role"].get("differentiation", 0),
        ", ".join("%s %d" % (k, v) for k, v in (report.get("by_theme") or {}).items()) or "없음"))
    print("품질 게이트: 통과 %d · 미달 %d · %s" % (report["top_count"], len(gate_fail), report["state"]))
    print("보고서: %s" % report_path.relative_to(HERE))
    if args.fix or args.mark:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        backup_path = BACKUP_DIR / ("data-%s.json" % now().strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(DATA_PATH, backup_path)
        DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        changed = sync_inline_fallback(data)
        print("저장: data.json · 백업 %s%s" % (backup_path.relative_to(HERE),
                                          (" · 인라인 폴백 갱신 " + ", ".join(changed)) if changed else ""))
    print("=" * 78)
    return 0


# ---------------------------------------------------------------------------
# 팝업·콜라보 상품 세트 점검표 (2026-12-12 확정 규칙)
# ---------------------------------------------------------------------------


def cmd_collab_plan(args):
    """--collab-plan: 팝업·콜라보 항목의 상품 세트 연결 상태와 분할 편성을 뽑는다.

    - products[] 가 비었으면 '상품 세트 미연결'로 표시(발행 보류)
    - 5종 이상이면 ① 총정리 + ② 카테고리 특집 편 분할안과 편별 매니챗 키워드·직통 링크를 낸다
    """
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    base = date.fromisoformat(args.date) if args.date else now().date()
    rows = []
    for item in data.get("items") or []:
        if item.get("collab_product"):
            continue  # 콜라보 상품 자체(팝업에 딸린 상품)는 점검 대상이 아니다
        if (item.get("content_type") or "") != "popup" and not item.get("collab_size"):
            continue
        plan = collab_plan(item)
        rows.append((item, plan))
    lines = ["# %s 팝업·콜라보 상품 세트 점검표" % base.isoformat(), "",
             "- 규칙: 팝업·콜라보는 일정만으로 발행하지 않는다. 실제 판매 상품(가격·링크·사진)을 `products[]` 로 연결한다.",
             "- %d종 이상이면 ① 총정리 + ② 카테고리별 특집 편으로 나뉜다(1~4종은 단일 편)." % COLLAB_SPLIT_THRESHOLD, ""]
    for item, plan in rows:
        keyword = item.get("dm_keyword") or "팝업"
        lines.append("## %s" % (item.get("title") or item.get("id")))
        lines.append("")
        lines.append("- id: `%s` · 상품 **%d종** 연결 · 직통 `%s`" % (
            item.get("id"), plan["size"], direct_url(item.get("id"))))
        if plan["size"] >= COLLAB_SPLIT_THRESHOLD:
            lines.append("- 분할: **필요** — ① 총정리(`[%s]`) + ② 카테고리 특집 %d편" % (keyword, len(plan["editions"])))
            for edition in plan["editions"]:
                lines.append("  - [%s] %s — %d종 · 직통 `%s/#%s`" % (
                    edition["keyword"], edition["category"], len(edition["items"]),
                    HUB_BASE, edition["items"][0] if edition["items"] else ""))
        elif plan["size"]:
            lines.append("- 분할: 불필요(단일 편 · 표지 번들링 + 1상품 1장 + 랩업)")
        else:
            lines.append("- 분할: — · **상품 세트 미연결**(발행 보류, products[] 부터 채운다)")
        lines.append("")
        for product in item.get("products") or []:
            lines.append("  - `%s` %s · %s · %s" % (
                product.get("id"), product.get("name"), product.get("price") or "가격 미확인",
                product.get("link") or ""))
        lines.append("")
    path = DAILY_DIR / ("%s-collab-plan.md" % base.isoformat())
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("=" * 78)
    print("팝업·콜라보 점검 · %d건" % len(rows))
    for item, plan in rows:
        state = ("분할 필요 %d편" % len(plan["editions"]) if plan["needs_split"] else
                 "단일 편" if plan["size"] else "상품 세트 미연결")
        print("  %-34s 상품 %2d종 · %s" % (item.get("id"), plan["size"], state))
    print("저장: %s" % path.relative_to(HERE))
    print("=" * 78)
    return 0


def cmd_curation_plan(args):
    """--curation-plan: 테마 중심 콘텐츠화 원칙(2026-12-13)에 따른 편성 점검표.

    - 등록 항목·발행 팩을 **사용 상황·테마**(홈리빙·자취방, 문구·다이어리, 여행·테마파크 …)로 묶어 보여 준다.
    - 판매처 이름으로 묶은 제목('G마켓 모음'·'오늘의집 특집')은 경고로 따로 모은다.
    - 2026-01-01 이후 항목은 archive.json 확정 스키마 누적 후보로 같이 뽑는다(상세는 `--archive-plan`).
    """
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    base = date.fromisoformat(args.date) if args.date else now().date()
    items = data.get("items") or []

    buckets = {key: [] for key in CURATION_THEME_ORDER}
    untagged = []
    for item in items:
        themes = item_curation_themes(item)
        if not themes:
            untagged.append(item)
        for key in themes:
            buckets.setdefault(key, []).append(item)

    # 발행 팩(insta-pack-*.json) 제목도 같은 규칙으로 본다
    pack_bundle_hits = []
    for path in sorted(HERE.glob("insta-pack-*.json")):
        try:
            pack = json.loads(path.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        for piece in pack.get("items") or []:
            if not isinstance(piece, dict):
                continue
            issue = seller_bundle_issue(piece.get("title") or "")
            if issue:
                pack_bundle_hits.append((path.name, piece.get("id") or "", issue))
    item_bundle_hits = [(item.get("id") or "", seller_bundle_issue(item.get("title") or ""))
                        for item in items if seller_bundle_issue(item.get("title") or "")]
    archive = archive_candidates(items)

    lines = ["# %s 큐레이션 테마·아카이브 점검표" % base.isoformat(), "",
             "- 원칙: %s." % SELLER_BUNDLE_RULE,
             "- 축: 시즌 테마(`season_themes`)·상품 역할(`role`)과 별개로 `curation_themes` 를 쓴다(한 상품에 여럿 가능).",
             "- 아카이브: %s · 경로 `%s` · 2026년 이후 %d건 후보(확정 스키마 12필드 · 후보 JSON 은 `--archive-plan`)." % (
                 ARCHIVE_SCHEMA_STATUS, ARCHIVE_PATH, len(archive)), ""]
    lines.append("## 1. 테마별 묶음")
    lines.append("")
    lines.append("| 테마 | 항목 |")
    lines.append("|---|---|")
    for key in CURATION_THEME_ORDER:
        rows = buckets.get(key) or []
        names = ", ".join((row.get("title") or row.get("id") or "")[:34] for row in rows[:6])
        lines.append("| %s(%s) | %d%s |" % (
            CURATION_THEMES[key]["label"], key, len(rows),
            (" — " + names + (" …" if len(rows) > 6 else "")) if rows else ""))
    lines.append("")
    if untagged:
        lines.append("- 테마 미분류 %d건: %s" % (
            len(untagged), ", ".join((row.get("title") or row.get("id") or "")[:26] for row in untagged[:8])))
        lines.append("")
    lines.append("## 2. 판매처 묶음 제목 경고")
    lines.append("")
    if not item_bundle_hits and not pack_bundle_hits:
        lines.append("- 없음 — 전부 테마 기준으로 묶여 있습니다.")
    for item_id, issue in item_bundle_hits:
        lines.append("- `%s` %s" % (item_id, issue))
    for name, piece_id, issue in pack_bundle_hits:
        lines.append("- %s `%s` %s" % (name, piece_id, issue))
    lines.append("")
    lines.append("## 3. 아카이브(archive.json) 누적 후보")
    lines.append("")
    if not archive:
        lines.append("- 2026년 이후 항목이 없습니다.")
    else:
        lines.append("| 연·월 | 분류 | 제목 | 근거 |")
        lines.append("|---|---|---|---|")
        for row in archive[:40]:
            lines.append("| %s | %s(%s) | %s | %s |" % (
                row["year_month"], row.get("kind") or "", row.get("category") or "",
                row["title"][:40], row["basis"]))
        if len(archive) > 40:
            lines.append("| … |  | %d건 더 |  |" % (len(archive) - 40))
    lines.append("")

    path = DAILY_DIR / ("%s-curation-plan.md" % base.isoformat())
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("=" * 78)
    print("큐레이션 테마 점검 · %s" % base.isoformat())
    print("-" * 78)
    for key in CURATION_THEME_ORDER:
        print("  %-18s %3d건" % (CURATION_THEMES[key]["label"], len(buckets.get(key) or [])))
    print("  미분류 %d건 · 판매처 묶음 경고 %d건 · 아카이브 후보 %d건" % (
        len(untagged), len(item_bundle_hits) + len(pack_bundle_hits), len(archive)))
    for item_id, issue in item_bundle_hits[:6]:
        print("  [!] %s — %s" % (item_id, issue))
    print("저장: %s" % path.relative_to(HERE))
    print("=" * 78)
    return 0


def cmd_archive_plan(args):
    """--archive-plan: archive.json 확정 스키마(12필드) 후보 생성 + (선택) append-only 병합.

    - 후보는 항상 `daily/YYYY-MM-DD-archive-candidates.json` 에 확정 스키마 형식으로 먼저 쌓는다.
      (본체를 바로 고치지 않아 동시 푸시 충돌이 나지 않는다)
    - `--archive-merge` 를 주면 로컬 archive.json 이 있을 때만 검증을 통과한 후보를 append 한다.
      같은 id 는 건너뛰고 기존 항목은 건드리지 않으며, 쓰기 전에 collected/backup/ 에 백업한다.
    - 병합 뒤 `tools/build_archive.py` 가 이 폴더에 있으면 실행해 archive.html 을 재생성한다.
    """
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    base = date.fromisoformat(args.date) if args.date else now().date()
    source_items = [item for item in (data.get("items") or []) if isinstance(item, dict)]
    collected_note = ""
    from_collected = getattr(args, "from_collected", None)
    if from_collected:
        queue_path = pathlib.Path(from_collected)
        if not queue_path.is_absolute():
            queue_path = HERE / from_collected
        if not queue_path.exists():
            queue_path = COLLECTED_DIR / ("%s.json" % base.isoformat())
        if queue_path.exists():
            queue = json.loads(queue_path.read_text(encoding="utf-8"))
            extra = [c for c in (queue.get("candidates") or []) if isinstance(c, dict)]
            source_items += extra
            collected_note = "%s 후보 %d건 포함" % (queue_path.name, len(extra))
        else:
            print("[!] 수집 큐를 찾지 못했습니다: %s" % from_collected, file=sys.stderr)

    rows, seen = [], set()
    for row in archive_candidates(source_items):
        if row.get("id") in seen:
            continue
        seen.add(row.get("id"))
        rows.append(row)
    path = write_archive_candidates(rows, base, "collect_news.py --archive-plan")
    ready = [row for row in rows if row.get("ready")]
    by_category = {}
    for row in rows:
        by_category[row["category"]] = by_category.get(row["category"], 0) + 1

    print("=" * 78)
    print("아카이브 후보 · %s (확정 스키마 %s)" % (base.isoformat(), ARCHIVE_SCHEMA_VERSION))
    print("-" * 78)
    print("항목 12필드: " + " · ".join(ARCHIVE_ITEM_FIELDS))
    print("분류: " + " · ".join("%s(%s) %d" % (ARCHIVE_CATEGORIES[key], key, by_category.get(key, 0))
                              for key in ARCHIVE_CATEGORY_ORDER))
    print("후보 %d건 · 바로 병합 가능 %d건 · 보완 필요 %d건" % (len(rows), len(ready), len(rows) - len(ready)))
    if collected_note:
        print("수집 큐: " + collected_note)
    for row in rows[:20]:
        state = "준비" if row.get("ready") else "보완(" + ", ".join(row.get("missing") or []) + ")"
        print("  %-42s %s %-12s %s" % (row["id"][:42], row["date_label"], row["category"], state))
    if len(rows) > 20:
        print("  … %d건 더" % (len(rows) - 20))
    print("후보 저장: %s" % path.relative_to(HERE))

    if getattr(args, "archive_merge", False):
        archive_file = HERE / ARCHIVE_PATH
        if not archive_file.exists():
            print("[!] 로컬 %s 이 없어 병합을 건너뜁니다 — 후보 JSON 만 남겼습니다." % ARCHIVE_PATH)
            print("    저장소 사본에서 `git pull --rebase` 후 %s 를 이 폴더에 두고 다시 실행하세요." % ARCHIVE_PATH)
        else:
            current = json.loads(archive_file.read_text(encoding="utf-8"))
            before = archive_file_problems(current)
            BACKUP_DIR.mkdir(parents=True, exist_ok=True)
            backup = BACKUP_DIR / ("import-archive-%s.json" % now().strftime("%Y%m%dT%H%M%S"))
            backup.write_text(json.dumps(current, ensure_ascii=False, indent=2), encoding="utf-8")
            merged, added, skipped = archive_merge_data(current, rows, base)
            after = archive_file_problems(merged)
            new_problems = [p for p in after if p not in before]
            if added and not new_problems:
                archive_file.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
                print("병합: %d건 추가 (id: %s)" % (len(added), ", ".join(added)))
                print("백업: %s" % backup.relative_to(HERE))
            else:
                print("병합 보류: 추가 0건 또는 검증 실패 %d건 — archive.json 을 쓰지 않았습니다." % len(new_problems))
                for problem in new_problems[:5]:
                    print("  [문제] %s" % problem)
            if skipped:
                print("건너뜀 %d건:" % len(skipped))
                for entry_id, reason in skipped[:10]:
                    print("  - %s — %s" % (entry_id, reason))
                if len(skipped) > 10:
                    print("  … %d건 더" % (len(skipped) - 10))
            build_script = HERE / ARCHIVE_BUILD_SCRIPT
            if added and build_script.exists():
                result = subprocess.run([sys.executable, ARCHIVE_BUILD_SCRIPT], cwd=str(HERE),
                                        capture_output=True, text=True, check=False)
                print("build_archive.py: %s" % ("성공" if result.returncode == 0 else "실패(%d)" % result.returncode))
                for line in (result.stdout or "").strip().split("\n")[-6:]:
                    print("  " + line)
                if result.returncode:
                    print("  [stderr] %s" % (result.stderr or "")[:300])
            elif added:
                print("다음: 저장소 사본에서 `python3 %s` 로 archive.html 을 재생성하세요." % ARCHIVE_BUILD_SCRIPT)
    print("=" * 78)
    return 0


# ---------------------------------------------------------------------------
# 매니챗 키워드 → 직통 DM 매칭표 (#1 · #3)
# ---------------------------------------------------------------------------


def cmd_dm_sheet(args):
    """--dm-sheet: data.json 전체를 키워드별 직통 DM 표(JSON/MD)로 뽑는다.

    ManyChat 자동화는 이 표의 키워드로 '그 상품 링크 1개'만 보낸다(메인 페이지 금지).
    """
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    base = date.fromisoformat(args.date) if args.date else now().date()
    entries = []
    for item in data.get("items") or []:
        keyword = item.get("dm_keyword") or dm_keyword_for(item.get("content_type"))
        entries.append({
            "id": item.get("id"),
            "title": item.get("title"),
            "keyword": keyword,
            "content_type": item.get("content_type") or "sale",
            "store": item.get("store") or "",
            "price": item.get("price") or "",
            "direct_url": direct_url(item.get("id")),
            "dm_link": dm_link_for(item),
            "affiliate": bool(item_affiliate_links(item)),
            "message": dm_message_for(item),
        })
    keywords = {}
    for entry in entries:
        keywords.setdefault(entry["keyword"], []).append(entry["id"])
    # 팝업·콜라보의 연결 상품(products[])도 카테고리 키워드로 DM 표에 넣는다.
    #  → 특집 편([언더웨어]·[파자마] 등)마다 그 카테고리 상품 링크만 나가게 하는 근거.
    for item in data.get("items") or []:
        for product in item.get("products") or []:
            if not isinstance(product, dict) or not product.get("link"):
                continue
            if product.get("id") in {e.get("id") for e in entries}:
                continue  # 최상위 아이템으로도 수록된 콜라보 상품은 중복 제거
            category = collab_category_of(product.get("name") or "", product.get("category") or "")
            parent_link = direct_url(item.get("id"))
            term = dm_search_term(product.get("name") or "", product.get("search_term") or "")
            entry = {
                "id": product.get("id"),
                "title": product.get("name"),
                "keyword": category,
                "content_type": "collab",
                "store": product.get("store") or "",
                "price": product.get("price") or "가격 미확인",
                "search_term": term,
                # 제휴 연동 전: 외부 몰 링크 대신 내 사이트(팝업 항목 직통)만 보낸다.
                "direct_url": parent_link,
                "dm_link": parent_link,
                "affiliate": False,
                "parent": item.get("id"),
                "message": dm_message_for_piece(category, [{
                    "name": product.get("name") or "",
                    "price": product.get("price") or "가격 미확인",
                    "store": product.get("store") or "",
                    "search_term": term,
                }], parent_link),
            }
            entries.append(entry)
            keywords.setdefault(category, []).append(entry["id"])
    payload = {
        "generated_at": now().strftime("%Y-%m-%d %H:%M:%S"),
        "hub": HUB_BASE,
        "rule": "키워드 → 그 상품 직통 링크 1개만 발송(메인 페이지 발송 금지)",
        "keyword_catalog": DM_KEYWORD_CATALOG,
        "keywords": keywords,
        "items": entries,
    }
    json_path = HERE / ("dm-keywords-%s.json" % base.isoformat())
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = ["# %s 매니챗 직통 DM 표" % base.isoformat(), "",
             "- 규칙: 댓글 키워드 → **그 상품 링크 1개만** DM 발송 (메인 페이지 금지)",
             "- 링크 우선순위: 상품 제휴 직링크 → 허브 직통 URL `%s/#<item_id>`" % HUB_BASE,
             "- 키워드 분기: " + " · ".join("[%s] %s" % (k, v) for k, v in DM_KEYWORD_CATALOG.items()), "",
             "| 키워드 | 상품 | 가격 | 판매처 | 직통 링크 |", "|---|---|---|---|---|"]
    for entry in entries:
        lines.append("| [%s] | %s | %s | %s | %s |" % (
            entry["keyword"], (entry["title"] or "").replace("|", "/")[:38],
            entry["price"] or "-", entry["store"] or "-", entry["dm_link"]))
    md_path = HERE / ("dm-keywords-%s.md" % base.isoformat())
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("=" * 78)
    print("직통 DM 표 · 키워드 %d종 · 상품 %d건" % (len(keywords), len(entries)))
    for keyword, ids in keywords.items():
        print("  [%s] %d건" % (keyword, len(ids)))
    print("저장: %s" % json_path.relative_to(HERE))
    print("      %s" % md_path.relative_to(HERE))
    print("=" * 78)
    return 0


# ---------------------------------------------------------------------------
# daily 초안
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# 인스타 18곳 명령 (2026-12-13 확정)
#   --ig-accounts : 감시 계정 명부(daily/<날짜>-ig-accounts.md·json)
#   --ig-plan     : 회차 확인 절차·선별 기준·반영 경로(daily/<날짜>-ig-plan.md)
#   --ig-ingest   : 브라우저에서 확인한 게시물 JSON → collected/<날짜>-ig.json + 아카이브 후보
# ---------------------------------------------------------------------------

IG_INGEST_TEMPLATE = {
    "posts": [
        {
            "handle": "hellokitty_korea",
            "url": "https://www.instagram.com/p/<shortcode>/",
            "caption": "게시물 캡션 원문 그대로",
            "published": "2026-12-13",
            "likes": 1200,
            "comments": 40,
            "store": "(선택) 캡션에 판매처가 없을 때만 적는다",
            "image": "(선택) 로컬 이미지 경로 — 공식·판매처 이미지로 보완한 경우"
        }
    ]
}


def _ig_md_cell(value) -> str:
    return str(value if value is not None else "").replace("|", "\\|").strip()


def ig_accounts_markdown(base: date = None) -> str:
    base = base or now().date()
    lines = [
        "# 인스타 핵심 계정 18곳 — 감시 명부",
        "",
        "- 확인: %s · 익명(비로그인) 브라우저로 18곳 전부 프로필 헤더·최근 게시물 그리드·게시물 상세 열람" % IG_WATCH_VERIFIED_AT,
        "- 팔로워 수는 확인 시점 화면 표기 그대로(반올림 표기 포함)",
        "- 전문(kitty) = 계정 자체가 키티·산리오 계정 / 종합(aggregate) = 키티·산리오 게시물만 선별",
        "",
        "| 구분 | 핸들 | 계정 | 범위 | 팔로워 | URL |",
        "|---|---|---|---|---|---|",
    ]
    for group in IG_GROUP_ORDER:
        for account in ig_accounts(group=group):
            lines.append("| %s | @%s | %s | %s | %s | %s |" % (
                _ig_md_cell(ig_group_label(group)), _ig_md_cell(account["handle"]),
                _ig_md_cell(account["name"]), _ig_md_cell(ig_scope_label(account["scope"])),
                _ig_md_cell(account.get("followers", "")), ig_profile_url(account["handle"])))
    lines += ["", "## 계정별 볼 것", ""]
    for account in IG_WATCH_ACCOUNTS:
        lines.append("- `@%s` — %s" % (account["handle"], account.get("note", "")))
    lines.append("")
    return "\n".join(lines)


def ig_plan_markdown(base: date = None) -> str:
    base = base or now().date()
    aggregate = ig_aggregate_handles()
    lines = [
        "# 인스타 18곳 회차 플랜 · %s" % base.isoformat(),
        "",
        "## 1. 접근 결과(실측 %s)" % IG_WATCH_VERIFIED_AT,
        "",
        "- 18곳 전부 비로그인으로 열람됨: 프로필 헤더(이름·팔로워·소개) + 최근 게시물 그리드 12건 + 게시물 상세(캡션·게시일·좋아요·댓글)",
        "- 로그인 벽·404·비공개·차단 0건. 없는 핸들은 'Profile을(를) 이용할 수 없습니다'로 구분됨(대조 확인)",
        "- 로그인이 필요한 것은 좋아요·댓글 쓰기·스토리 등 상호작용뿐이다(수집에는 불필요)",
        "",
        "## 2. 회차 확인 순서",
        "",
    ]
    lines += ["%s" % step for step in IG_CHECK_STEPS]
    lines += [
        "",
        "## 3. 계정과 선별 기준",
        "",
        "| 구분 | 핸들 | 범위 | 필터 |",
        "|---|---|---|---|",
    ]
    for account in IG_WATCH_ACCOUNTS:
        rule = ("본문(해시태그 제외)에 헬로키티·산리오 + 상품/팝업/밈 단서"
                if account["scope"] == IG_SCOPE_AGGREGATE else "계정 전문 주제 — 게시물 그대로 참고")
        lines.append("| %s | @%s | %s | %s |" % (_ig_md_cell(ig_group_label(account["group"])),
                                              _ig_md_cell(account["handle"]),
                                              _ig_md_cell(ig_scope_label(account["scope"])), rule))
    lines += [
        "",
        "- 종합 계정(선별 대상 %d곳): %s" % (len(aggregate), ", ".join("@" + h for h in aggregate)),
        "- 종합 계정 게시물은 키티·산리오가 해시태그에만 있으면 제외한다(해시태그 걷어낸 본문 기준).",
        "",
        "## 4. 엄격 필터(strict_relevance) — 이래서 버린다",
        "",
        "| 사유 | 기준 |",
        "|---|---|",
        "| `spam` | 재택알바·부업·도박·대출·텔레그램 등 무관 스팸 단어 |",
        "| `offbrand` | 키티포터리·챠미키티·키티버니처럼 '키티'가 들어간 동명 브랜드·일반명사 |",
        "| `hashtag_only` | 해시태그를 걷어낸 본문에 키티·산리오가 없는 글(도배·태그만 붙인 광고) |",
        "| `ad` | 협찬·체험단·공구 같은 광고 표기가 있는데 가격·판매처·신상 단서가 없는 글 |",
        "| `fishing` | '지금 클릭'·'무료로 드립니다' 같은 납시 문구만 있고 상품 단서가 없는 글 |",
        "- 광고·납시 표기가 있어도 가격·판매처·신상 단서가 있으면 살리고 `spam_flags: [\"ad\"]` 로 표시한다(대가성 고지 확인용).",
        "",
        "## 5. 채택분 반영 경로",
        "",
    ]
    lines += ["- %s" % rule for rule in IG_REFLECT_RULES]
    lines += [
        "",
        "입력 JSON 틀(브라우저에서 확인한 게시물만 적는다):",
        "",
        "```json",
        json.dumps(IG_INGEST_TEMPLATE, ensure_ascii=False, indent=2),
        "```",
        "",
        "```bash",
        "# 1) 게시물 적재 → collected/<날짜>-ig.json + daily/<날짜>-ig-archive-candidates.json",
        "python3 work/hellokitty-hub/collect_news.py --ig-ingest work/hellokitty-hub/collected/ig-posts.json",
        "# 2) 확인된 상품(신상·판매처·가격·이미지·원문 링크)을 data.json 에 등록",
        "python3 work/hellokitty-hub/collect_news.py --ig-ingest work/hellokitty-hub/collected/ig-posts.json --apply",
        "# 3) 아카이브 후보 병합(append-only · 같은 id 건너뜀)",
        "python3 work/hellokitty-hub/collect_news.py --archive-plan --from-collected collected/%s-ig.json" % base.isoformat(),
        "```",
        "",
    ]
    return "\n".join(lines)


def cmd_ig_accounts(args):
    base = date.fromisoformat(args.date) if args.date else now().date()
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    md_path = DAILY_DIR / ("%s-%s" % (base.isoformat(), IG_ACCOUNTS_SUFFIX))
    md_path.write_text(ig_accounts_markdown(base), encoding="utf-8")
    json_path = DAILY_DIR / ("%s-%s" % (base.isoformat(), IG_ACCOUNTS_SUFFIX.replace(".md", ".json")))
    payload = {
        "verified_at": IG_WATCH_VERIFIED_AT,
        "access": "공개(비로그인 열람) — 18/18",
        "total": len(IG_WATCH_ACCOUNTS),
        "by_group": {group: len(ig_accounts(group=group)) for group in IG_GROUP_ORDER},
        "aggregate_handles": ig_aggregate_handles(),
        "accounts": [dict(account, profile=ig_profile_url(account["handle"]))
                     for account in IG_WATCH_ACCOUNTS],
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("=" * 78)
    print("인스타 핵심 계정 %d곳 · %s" % (len(IG_WATCH_ACCOUNTS), IG_WATCH_VERIFIED_AT))
    print("-" * 78)
    for group in IG_GROUP_ORDER:
        rows = ig_accounts(group=group)
        print("%s: %d곳 — %s" % (ig_group_label(group), len(rows),
                                  ", ".join("@" + row["handle"] for row in rows)))
    print("전문 %d · 종합(선별) %d" % (len(ig_accounts(scope=IG_SCOPE_KITTY)),
                                     len(ig_accounts(scope=IG_SCOPE_AGGREGATE))))
    print("명부: %s" % md_path.relative_to(HERE))
    print("JSON: %s" % json_path.relative_to(HERE))
    print("=" * 78)
    return 0


def cmd_ig_plan(args):
    base = date.fromisoformat(args.date) if args.date else now().date()
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    path = DAILY_DIR / ("%s-%s" % (base.isoformat(), IG_PLAN_SUFFIX))
    path.write_text(ig_plan_markdown(base), encoding="utf-8")
    print("=" * 78)
    print("인스타 회차 플랜 · %s" % base.isoformat())
    print("-" * 78)
    print("계정 %d곳(공식 %d · 한국 굿즈 %d · 밈·컬렉터 %d) · 종합(선별) %d곳" % (
        len(IG_WATCH_ACCOUNTS), len(ig_accounts(group="official")),
        len(ig_accounts(group="kr_goods")), len(ig_accounts(group="creator")),
        len(ig_accounts(scope=IG_SCOPE_AGGREGATE))))
    for step in IG_CHECK_STEPS:
        print("  " + step)
    print("플랜: %s" % path.relative_to(HERE))
    print("=" * 78)
    return 0


def cmd_ig_ingest(args):
    source = args.ig_ingest
    path = pathlib.Path(source)
    if not path.is_absolute():
        path = HERE / source
    if not path.exists():
        print("[!] 입력 파일을 찾지 못했습니다: %s" % source, file=sys.stderr)
        print("    틀: %s" % json.dumps(IG_INGEST_TEMPLATE, ensure_ascii=False), file=sys.stderr)
        return 2
    loaded = json.loads(path.read_text(encoding="utf-8"))
    posts = loaded.get("posts") if isinstance(loaded, dict) else loaded
    base = date.fromisoformat(args.date) if args.date else now().date()
    rows, rejected = ig_posts_to_rows(posts, base)
    candidates, rejected2 = ig_rows_to_candidates(rows, base)
    # data.json 과 대조 — 이미 올린 상품·같은 사건은 다시 넣지 않는다.
    existing_data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    candidates, dup_dropped = ig_dedupe_against_data(candidates, existing_data.get("items") or [])

    COLLECTED_DIR.mkdir(parents=True, exist_ok=True)
    ig_path = COLLECTED_DIR / ("%s-%s" % (base.isoformat(), IG_COLLECTED_SUFFIX))
    payload = {
        "date": base.isoformat(),
        "generated_at": now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": "instagram",
        "accounts": [{"handle": account["handle"], "group": account["group"],
                       "scope": account["scope"], "name": account["name"]}
                      for account in IG_WATCH_ACCOUNTS],
        "input": source,
        "posts_seen": len([p for p in (posts or []) if isinstance(p, dict)]),
        "kept": len(rows),
        "rejected": rejected + rejected2,
        "duplicates": dup_dropped,
        "candidates": candidates,
        "counts": {
            "by_handle": {h: len([c for c in candidates if c.get("handle") == h])
                          for h in sorted({c.get("handle") for c in candidates if c.get("handle")})},
            "by_content_type": {ct: len([c for c in candidates if c.get("content_type") == ct])
                                for ct in CONTENT_TYPES
                                if any(c.get("content_type") == ct for c in candidates)},
            "merge_eligible": [c["id"] for c in candidates if ig_merge_eligible(c)],
        },
        "reflect": list(IG_REFLECT_RULES),
    }
    ig_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    archive_rows = archive_candidates(candidates)
    archive_path = write_archive_candidates(archive_rows, base,
                                            "collect_news.py --ig-ingest", suffix=IG_ARCHIVE_SUFFIX)

    print("=" * 78)
    print("인스타 신호 적재 · %s" % base.isoformat())
    print("-" * 78)
    print("게시물 %d건 → 채택 %d건 · 제외 %d건" % (payload["posts_seen"], len(rows),
                                              len(rejected) + len(rejected2)))
    for entry in rejected[:10]:
        print("  [제외] @%s %s — %s" % (entry.get("handle"), (entry.get("url") or "")[-24:],
                                     entry.get("reason")))
    print("상품 후보 %d건 (data.json 등록 가능 %d건 · 중복 제외 %d건)" % (
        len(candidates), len(payload["counts"]["merge_eligible"]), len(dup_dropped)))
    for entry in dup_dropped[:8]:
        print("  [중복] %s — %s%s" % (entry.get("id"), entry.get("reason"),
                                    (" (기존 %s)" % entry["same"]) if entry.get("same") else ""))
    for cand in candidates[:12]:
        gate = "등록가능" if ig_merge_eligible(cand) else "후보"
        print("  [%s] @%s %s %s %s" % (gate, cand.get("handle"), cand.get("content_type"),
                                     cand.get("price") or "가격 미확인", cand["title"][:34]))
    if len(candidates) > 12:
        print("  … %d건 더" % (len(candidates) - 12))
    print("아카이브 후보 %d건 (12필드 · 준비 %d건) → %s" % (
        len(archive_rows), len([row for row in archive_rows if row.get("ready")]),
        archive_path.relative_to(HERE)))
    print("수집 큐: %s" % ig_path.relative_to(HERE))

    rc = 0
    if args.apply:
        data = existing_data
        merged, build_result, error = merge_into_data({"candidates": candidates}, data, base,
                                                      args.max_apply, allow_existing_problems=True)
        if error:
            print("[!] 병합 실패: %s" % error)
            rc = 1
        elif not merged:
            print("병합: 0건 — 신상·판매처·가격·이미지·원문 링크가 모두 확인된 건만 등록합니다.")
        else:
            print("병합: %d건 (%s) · 백업 %s" % (len(merged), ", ".join(item["id"] for item in merged),
                                             (build_result or {}).get("backup", "")))
            gate = (build_result or {}).get("gate") or {}
            print("등록 품질 게이트: 통과 %d · 미달 %d" % (len(gate.get("pass") or []),
                                                     len(gate.get("fail") or [])))
            legacy = (build_result or {}).get("existing_problems") or 0
            if legacy:
                print("참고: 기존 항목의 검증 문제 %d건은 병합을 막지 않았다(`--verify`로 따로 정리할 것)" % legacy)
    print("=" * 78)
    return rc


# ---------------------------------------------------------------------------
# 캡션 규칙 — 첫 줄 검색 키워드 + 저장 유도 필수 (2026-12-13 확정 · 영구 규칙)
# ---------------------------------------------------------------------------
#  ① 캡션 **맨 첫 줄은 해시태그가 아니라 실제로 검색하는 말**이다.
#     탐색 탭·검색은 첫 줄을 먼저 읽으므로 "다이소 헬로키티 파우치 품번",
#     "세븐일레븐 헬로키티 다이어리 재입고" 처럼 판매처 + 상품 + 찾는 말을 넣는다.
#  ② 캡션에 **저장 유도 문구를 반드시 한 줄** 넣는다. 다만 종결어미 반복 금지 규칙과
#     부딪히므로 SAVE_CTA_LINES 중 앞뒤 문장과 다른 어미의 문구를 골라 쓴다.
#  검사는 caption_gate() 하나가 하고, `--caption-check <파일>` 로 실제 캡션에도 돌린다.
CAPTION_FIRST_LINE_MIN = 6
CAPTION_FIRST_LINE_MAX = 40
SEARCH_INTENT_WORDS = {
    "품번": ("품번", "상품번호"),
    "재입고": ("재입고", "2차", "재출시", "추가 판매"),
    "팝업": ("팝업", "전시", "오픈런"),
    "발매일": ("발매", "발매일"),
    "출시일": ("출시", "런칭", "오픈"),
    "오픈런": ("오픈런", "웨이팅", "대기"),
    "화제": ("화제", "실물", "득템"),
    "콜라보": ("콜라보", "협업"),
    "밈": ("밈", "짤"),
    "가격": ("가격", "얼마", "원", "신상"),
}
KITTY_SEARCH_TERMS = ("헬로키티", "헬로 키티", "산리오", "키티", "쿠로미", "마이멜로디",
                      "시나모롤", "한교동", "포챠코", "폼폼푸린", "리틀트윈스타")
CAPTION_FILLER_WORDS = ("품번", "상품번호", "가격", "출시", "발매", "재입고", "재출시", "2차",
                        "1차", "판매", "런칭", "오픈", "신상", "모음", "특집", "정리",
                        "이번", "이번주", "주말", "오늘", "내일", "현장", "온라인")
GENERIC_STORE_NAMES = ("", "여러 판매처", "여러 곳", "여러곳", "미확인", "-", "공식몰")

# 저장 유도 문구 — 종결어미를 서로 다르게 준비해 앞뒤 문장과 반복되지 않게 고른다.
# (고정 1문장만 쓰면 '~세요' 문장이 연속돼 종결어미 반복 규칙에 걸린다)
SAVE_CTA_LINES = (
    "매장 갈 때 하나씩 확인할 수 있게 저장해 두세요",
    "이번 주말에 보러 갈 거라면 저장해 두면 편해요",
    "나중에 찾을 때 헤매지 않게 지금 저장해 두시고요",
    "사러 갈 날 바로 꺼내 보실 수 있게 저장해 두시길",
)
SAVE_MARKERS = ("저장해 두", "저장해두", "저장해 놓", "저장해놓", "저장하시", "저장해 주",
                "저장 부탁", "저장!")

# 종결어미 분류 — 같은 어미가 두 문장 이상 연달아 나오면 잡는다.
ENDING_PATTERNS = (
    ("습니다", r"습니다$"),
    ("입니다", r"입니다$"),
    ("거든요", r"거든요$"),
    ("네요", r"네요$"),
    ("예요", r"(예요|이에요)$"),
    ("세요", r"세요$"),
    ("해요", r"(해요|드려요|드릴게요|할게요)$"),
    ("어요", r"어요$"),
    ("아요", r"아요$"),
    ("죠", r"죠$"),
    ("다", r"다$"),
)


# ---------------------------------------------------------------------------
# 개발·내부 시스템 용어 금지 (2026-12-13 강종구 님 지시 · 영구 규칙)
# ---------------------------------------------------------------------------
#  릴스 화면에 `(data.json 기준)` 처럼 내부 파일·스크립트 이름이 그대로 찍혀 나온 일이
#  있어, **카드 슬라이드·캡션·고정 댓글·meta.json 외부 노출 문구**에는 아래 용어를 쓰지
#  않는다. 출처·기준일이 필요하면 `(12.12 확인 기준)`, `(오늘의키티 확인 기준)`처럼
#  일반 독자가 읽는 말로만 쓰고, 필요 없으면 생략한다.
#  검사는 dev_term_hits() 하나가 하고, caption_gate · `--caption-check` · `--ssot-check` ·
#  `render_cards.py --verify` · `publish_instagram.py` 발행 전 검사가 모두 이 함수를 쓴다.
#  (URL·도메인·메일 주소는 검사 전에 걷어 내 todaykitty.kr 같은 표기가 걸리지 않는다)
DEV_TERM_RULES = (
    ("내부 파일 이름", r"(?<![A-Za-z])(?:data|archive|meta)\s*[._ -]?\s*json(?![A-Za-z])"),
    ("JSON", r"(?<![A-Za-z])JSON(?![A-Za-z])"),
    ("HTML", r"(?<![A-Za-z])HTML(?![A-Za-z])"),
    ("API", r"(?<![A-Za-z])API(?![A-Za-z])"),
    ("DB", r"(?<![A-Za-z])DB(?![A-Za-z])"),
    ("SSOT", r"(?<![A-Za-z0-9_-])SSOT(?![A-Za-z0-9_-])"),
    ("코드 파일 확장자", r"\.(?:py|sh|html?|css|js|ts)(?![A-Za-z0-9_])"),
    ("스크립트", r"스크립트"),
    ("크롤링", r"크롤링"),
    ("파이프라인", r"파이프라인"),
    ("렌더", r"렌더"),
    ("로컬", r"로컬"),
    ("서버", r"서버"),
)
DEV_TERM_HINT = ("출처·기준일은 '(12.12 확인 기준)'·'(오늘의키티 확인 기준)' 같은 "
                 "일반 독자용 표현으로 바꾸고, 필요 없으면 지웁니다")
# 검사 전에 걷어 낼 공개 표기(URL·도메인·메일·핸들) — todaykitty.kr·#item 링크는 오탐이 아니다.
DEV_PUBLIC_TOKEN = re.compile(
    r"(?:https?://\S+|www\.\S+|[0-9A-Za-z._%+-]+@[0-9A-Za-z.-]+|"
    r"[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*\."
    r"(?:kr|com|co|me|ly|net|org|io|shop|store|link|site|page|app|tv|be|fm)(?:/\S*)?)")


def _public_text_only(text) -> str:
    """URL·도메인·메일을 지운 나머지 문구 — 화면에 남는 말만 검사한다."""
    return DEV_PUBLIC_TOKEN.sub(" ", str(text or ""))


# 문구가 아닌 내부 키 — 검사에서 건너뛴다(파일 경로·id·링크·레이아웃 이름 등).
DEV_TEXT_SKIP_KEYS = frozenset({
    "id", "ids", "link", "links", "url", "urls", "image", "images", "img", "file", "files",
    "path", "paths", "dir", "hub", "handle", "email", "contact", "ssot", "sources", "ref",
    "layout", "type", "kind", "angle", "topic", "format", "caption_mode", "cover_style",
    "date", "generated_at", "recommended_slot", "growth_parts", "rule", "edit_prompt",
    "art", "art_rel", "cover_image", "affiliate_links", "direct_url", "profile",
    "profile_link", "series_no", "series_total", "growth_score", "viral_score",
    "caption_blocks", "next_id", "next_piece", "item_id", "piece_id", "seed",
    "fit", "chip", "crop", "focus",
})


def dev_term_hits(text) -> list:
    """화면·캡션 문구에 남은 개발·내부 시스템 용어를 찾는다(대소문자 무시 · URL 제외).

    반환: [{"term": 표시 이름, "match": 걸린 표기, "snippet": 앞뒤 12자}] — 없으면 빈 목록.
    """
    scan = _public_text_only(text)
    if not scan.strip():
        return []
    found = []
    for label, pattern in DEV_TERM_RULES:
        for match in re.finditer(pattern, scan, re.IGNORECASE):
            found.append((match.start(), match.end(), label, match.group(0)))
    # 같은 자리를 두 규칙이 물면(예: data.json 안의 json) 넓은 쪽 하나만 남긴다.
    found.sort(key=lambda row: (row[0], -(row[1] - row[0])))
    hits, seen, covered = [], set(), []
    for start, end, label, match_text in found:
        if any(begin <= start and end <= finish and (finish - begin) > (end - start)
               for begin, finish in covered):
            continue
        snippet = scan[max(0, start - 12):end + 12]
        snippet = re.sub(r"\s+", " ", snippet).strip()
        key = (label, match_text.lower(), snippet)
        covered.append((start, end))
        if key in seen:
            continue
        seen.add(key)
        hits.append({"term": label, "match": match_text.strip(), "snippet": snippet})
    return hits


def dev_term_ok(text) -> bool:
    """문구 하나가 개발·내부 용어를 포함하지 않는지."""
    return not dev_term_hits(text)


def dev_term_problems(text, label: str = "캡션") -> list:
    """문구 하나를 검사해 사람이 읽는 문제 목록으로 돌려준다(검수 게이트 공용)."""
    return ["%s에 개발·내부 용어 '%s' 노출: …%s… (%s)" % (label, hit["match"], hit["snippet"], DEV_TERM_HINT)
            for hit in dev_term_hits(text)]


def reader_texts(obj, path: str = "") -> list:
    """편·슬라이드·meta 에서 **일반 독자가 읽는 문구만** (경로, 문자열)로 뽑는다."""
    out = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            name = str(key)
            low = name.strip().lower()
            # 내부 키(경로·id·링크·레이아웃·생성 규칙)는 문구가 아니므로 건너뛴다.
            if low in DEV_TEXT_SKIP_KEYS or low.endswith("_rule") or low.startswith("pack_"):
                continue
            out.extend(reader_texts(value, "%s.%s" % (path, name) if path else name))
    elif isinstance(obj, (list, tuple)):
        for index, value in enumerate(obj):
            out.extend(reader_texts(value, "%s[%d]" % (path, index) if path else "[%d]" % index))
    elif isinstance(obj, str) and obj.strip():
        out.append((path, obj))
    return out


def reader_dev_problems(obj, label: str = "문구", skip_keys=()) -> list:
    """편·슬라이드 구조 전체에서 개발·내부 용어 노출을 찾는다(중복 문구는 한 번만)."""
    skip = {str(key) for key in skip_keys}
    problems, seen = [], set()
    for field, text in reader_texts(obj):
        if field.split(".")[-1].split("[")[0] in skip:
            continue
        for hit in dev_term_hits(text):
            key = (hit["match"].lower(), hit["snippet"])
            if key in seen:
                continue
            seen.add(key)
            where = ("%s %s" % (label, field)).strip()
            problems.append("%s에 개발·내부 용어 '%s' 노출: …%s… (%s)"
                            % (where, hit["match"], hit["snippet"], DEV_TERM_HINT))
    return problems


def caption_search_intent(cand) -> str:
    """첫 줄 끝에 붙일 '사람들이 실제로 검색하는 말'을 고른다(품번·재입고·팝업·가격…)."""
    cand = cand or {}
    text = " ".join(str(cand.get(key) or "")
                    for key in ("title", "subtitle", "badge", "sale_note", "phase_basis"))
    ct = (cand.get("content_type") or "sale").strip()
    # 편이 고른 '찾는 말'이 있으면 그대로 쓴다(SSOT 다각도 팩의 `search_intent`)
    explicit_intent = (cand.get("search_intent") or "").strip()
    if explicit_intent in SEARCH_INTENT_WORDS:
        return explicit_intent
    if any(word in text for word in SEARCH_INTENT_WORDS["품번"]):
        return "품번"
    if any(word in text for word in SEARCH_INTENT_WORDS["재입고"]):
        return "재입고"
    if ct == "popup":
        return "팝업"
    if ct == "global":
        return "발매일"
    if ct == "fandom":
        return "화제"
    if (cand.get("phase") or "") in ("D-N", "D-Day"):
        return "출시일"
    return "가격"


def caption_product_words(title: str, limit: int = 3):
    """제목에서 브랜드·수식어를 걼어내고 상품을 가리키는 끝쪽 어절만 남긴다."""
    text = re.sub(r"[\[\](){}<>·,/|+~]", " ", title or "")
    words = [w for w in text.split() if w]
    core = []
    for word in words:
        if any(term in word for term in KITTY_SEARCH_TERMS):
            continue
        if re.fullmatch(r"[\d,.]+\s*(원|엔|개|종|곳|건|ml|g)?", word):
            continue
        if re.fullmatch(r"\d+\s*(종|곳|개|건|차)", word):
            continue
        if word in CAPTION_FILLER_WORDS:
            continue
        core.append(word)
    if not core:
        # 상품명을 못 가려냈으면(팩 제목 등) 숫자·단위만 걼어낸 끝쪽 어절을 그대로 쓴다
        core = [w for w in words if not re.fullmatch(r"\d+\s*(종|곳|개|건|차|종류)", w)][-2:]
    return core[-max(1, limit):]


def caption_search_line(cand) -> str:
    """캡션 맨 첫 줄 — 판매처 + 캐릭터 + 상품 + 찾는 말을 한 줄(40자 이내)로 조립한다.

    예: `다이소 헬로키티 파우치 품번` · `세븐일레븐 헬로키티 다이어리 재입고`
    """
    cand = cand or {}
    store = (cand.get("store") or "").strip()
    if not (cand.get("title") or "").strip() and not store:
        return ""   # 재료가 없으면 비워 둘다(호출하는 쪽이 날짜·기본 문구로 대신한다)
    if store in GENERIC_STORE_NAMES or not store:
        store = (cand.get("venue") or "").strip() or ""
    store = re.split(r"\s*[·/]\s*", store)[0].strip()
    if store in GENERIC_STORE_NAMES or store.startswith("@") or store.startswith("X "):
        # X 핸들·'여러 판매처' 같은 값은 검색어의 판매처가 아니다(그대로 두면 검색이 안 된다)
        store = ""
    words = caption_product_words(cand.get("title") or "")
    # 상품 어절에 이미 캐릭터명이 있으면(쿠로미·시나모롤…) 그 말을 살리고 '헬로키티'를 겹쳐 넣지 않는다
    brand_in_words = any(any(term in word for term in KITTY_SEARCH_TERMS) for word in words)
    head = ([store] if store else []) + ([] if brand_in_words else ["헬로키티"])
    core = [word for word in words if not (store and word in store)]
    intent = caption_search_intent(cand)
    # 제목·판매처에 이미 있는 말을 끝에 또 붙이지 않는다(예: '팝업 성수 팝업')
    tail = [] if intent in ((cand.get("title") or "") + " " + store) else [intent]
    for cut in range(len(core), 0, -1):
        line = " ".join(head + core[-cut:] + tail)
        if len(line) <= CAPTION_FIRST_LINE_MAX:
            return line
    line = " ".join(head + core[-1:] + tail)
    return line[:CAPTION_FIRST_LINE_MAX].strip()


_caption_search_line_base = caption_search_line


def caption_search_line(cand) -> str:
    """캡션 첫 줄 — 편이 `search_line` 을 정했으면 그 문구를 쓴다(SSOT 다각도 편).

    지정이 없으면 기존 조립식(판매처 + 캐릭터 + 상품어 + 찾는 말)을 그대로 쓰고,
    시리즈 편(`series_mark`)이면 40자 안에서 끝에 ①·②·③ 번호를 붙인다.
    """
    cand = cand or {}
    explicit = str(cand.get("search_line") or "").strip()
    if len(explicit) >= CAPTION_FIRST_LINE_MIN:
        line = explicit[:CAPTION_FIRST_LINE_MAX].strip()
    else:
        line = _caption_search_line_base(cand)
    return series_numbered_line(line, cand.get("series_mark"))


def series_numbered_line(line: str, mark: str = "") -> str:
    """첫 줄 끝에 시리즈 번호(①·②·③)를 붙인다 — 40자 제한을 넘으면 앞 어절을 덜어 낸다."""
    line = (line or "").strip()
    mark = str(mark or "").strip()
    if not line or not mark or mark in line:
        return line
    tail = " " + mark
    if len(line) + len(tail) <= CAPTION_FIRST_LINE_MAX:
        return line + tail
    words = line.split()
    while words and len(" ".join(words)) + len(tail) > CAPTION_FIRST_LINE_MAX:
        words.pop()
    return ((" ".join(words)).strip() + tail).strip()


def save_cta_line(key: str = "") -> str:
    """저장 유도 문구 — key(편 id·제목)로 고정 선택해 같은 편은 항상 같은 문구가 나온다."""
    if not key:
        return SAVE_CTA_LINES[0]
    seed = sum(ord(char) for char in str(key))
    return SAVE_CTA_LINES[seed % len(SAVE_CTA_LINES)]


# ---------------------------------------------------------------------------
# 시리즈성 넘버링 · 다음 편 예고 · 저장/팔로우 유도 · 공유·저장 포맷
#   (2026-12-13 확정 · 인스타 팔로워 성장 전략 2가지 · 영구 규칙)
# ---------------------------------------------------------------------------
#  ① 시리즈로 이어지는 주제(신상·팝업·콜라보·새 키티)는 편 제목·표지·캡션 첫 줄·랩업에
#     ①·②·③ 번호를 붙인다. 밈·화제(fandom·meme)는 단발 소식이라 번호를 붙이지 않는다.
#  ② 캡션과 마지막 장에는 **다음 편 예고**와 **저장·팔로우 유도**를 함께 넣는다.
#  ③ 친구·연인에게 보낼 선물 리스트, 발매 D-day 알람 저장처럼 **공유·저장을 부르는 포맷**을
#     편 컨셉에 맞춰 하나씩 붙인다(저장 유도 문구와는 다른 한 줄).
SERIES_MARKS = ("①", "②", "③", "④", "⑤", "⑥", "⑦", "⑧", "⑨", "⑩",
                "⑪", "⑫", "⑬", "⑭", "⑮", "⑯", "⑰", "⑱", "⑲", "⑳")
SERIES_TOPICS = ("sale", "popup", "collab", "new")
SERIES_RULE = ("시리즈로 이어지는 주제(신상 sale·팝업 popup·콜라보 collab·새 키티 new)는 편 제목·표지·"
               "캡션 첫 줄·랩업에 ①·②·③ 번호를 붙이고, 캡션과 마지막 장에 다음 편 예고 + 저장·팔로우 "
               "유도를 함께 넣는다. 밈·화제(fandom·meme)는 단발 소식이라 번호를 붙이지 않는다.")
NEXT_PREVIEW_FORMAT = "다음 편은 %s 편이 올라옵니다"
FOLLOW_CTA_LINES = (
    "새 신상 놓치지 않게 팔로우해 두시면 좋아요",
    "다음 편도 올라오니 팔로우해 두시고요",
    "매일 새 소식 올라오니 팔로우해 두세요",
)
# 공유·저장 포맷 — '저장해 두세요'와는 다른 각도로 공유·저장을 부르는 한 줄.
SHARE_SAVE_FORMATS = (
    {"key": "gift_list", "label": "친구·연인 선물 리스트",
     "line": "친구나 연인에게 보낼 선물 리스트로 저장해 두면 고르기 편해요"},
    {"key": "dday_alarm", "label": "발매 D-day 알람 저장",
     "line": "발매일 놓치지 않게 D-day 알람 저장용으로 담아 두세요"},
    {"key": "weekend_route", "label": "주말 동선 저장",
     "line": "이번 주말 동선 짤 때 꺼내 보면 바로 쓸 수 있어요"},
    {"key": "budget_pick", "label": "예산별 비교 저장",
     "line": "예산 맞춰 고를 때 비교표처럼 쓰시면 됩니다"},
)
SHARE_SAVE_KEYS = tuple(row["key"] for row in SHARE_SAVE_FORMATS)
SHARE_SAVE_BY_KEY = {row["key"]: row for row in SHARE_SAVE_FORMATS}
# 편 컨셉별 기본 포맷 — 카드(표·체크)는 선물 리스트·예산 비교, 릴스는 알람·동선.
SHARE_SAVE_BY_ANGLE = {
    "visual": "dday_alarm", "price": "budget_pick", "guide": "weekend_route",
    "pricetable": "gift_list", "checklist": "gift_list", "summary": "weekend_route",
}
SHARE_SAVE_TOPIC_OVERRIDE = {("popup", "checklist"): "weekend_route",
                             ("collab", "checklist"): "weekend_route"}


def series_mark(number: int) -> str:
    """시리즈 번호 → ①·②·③… (20편을 넘으면 (21) 형태로 남긴다)."""
    try:
        number = int(number or 0)
    except (TypeError, ValueError):
        return ""
    if 1 <= number <= len(SERIES_MARKS):
        return SERIES_MARKS[number - 1]
    return "(%d)" % number if number > 0 else ""


def series_badge(piece) -> str:
    """표지·랩업에 쓰는 시리즈 표기 — 예: `키티 신상 ①/⑤`."""
    piece = piece or {}
    mark = str(piece.get("series_mark") or "").strip()
    if not mark:
        return ""
    total = piece.get("series_total")
    head = str(piece.get("hook_noun") or "").strip()
    if head and head != "새 키티":
        head = "키티 " + head
    badge = ("%s %s" % (head, mark)).strip()
    if isinstance(total, int) and total > 1:
        badge += "/%s" % series_mark(total)
    return badge


def share_save_format(piece) -> dict:
    """편 컨셉에 맞는 공유·저장 포맷 하나(결정적·재현 가능)."""
    piece = piece or {}
    explicit = str(piece.get("share_save_key") or "").strip()
    if explicit in SHARE_SAVE_BY_KEY:
        return dict(SHARE_SAVE_BY_KEY[explicit])
    angle = str(piece.get("angle") or "").strip()
    key = SHARE_SAVE_TOPIC_OVERRIDE.get((piece.get("topic") or "", angle)) \
        or SHARE_SAVE_BY_ANGLE.get(angle) or ""
    if key in SHARE_SAVE_BY_KEY:
        return dict(SHARE_SAVE_BY_KEY[key])
    seed = sum(ord(char) for char in str(piece.get("id") or piece.get("title") or ""))
    return dict(SHARE_SAVE_BY_KEY[SHARE_SAVE_KEYS[seed % len(SHARE_SAVE_KEYS)]])


def follow_cta_line(key: str = "") -> str:
    """저장·팔로우 유도 — key로 고정 선택해 같은 편은 항상 같은 문구가 나온다."""
    if not key:
        return FOLLOW_CTA_LINES[0]
    seed = sum(ord(char) for char in str(key))
    return FOLLOW_CTA_LINES[seed % len(FOLLOW_CTA_LINES)]


def next_preview_line(piece, nxt) -> str:
    """다음 편 예고 한 줄 — 팩에 실제로 있는 다음 편 제목만 쓴다(없으면 비운다)."""
    if not isinstance(nxt, dict):
        return ""
    if str(nxt.get("id") or "") and str(nxt.get("id")) == str((piece or {}).get("id") or ""):
        return ""
    title = str(nxt.get("title") or "").strip()
    if not title:
        return ""
    return NEXT_PREVIEW_FORMAT % title


def apply_series(pieces) -> list:
    """편 목록에 시리즈 총편수·다음 편 예고·팔로우 유도를 붙인다.

    번호는 주제 안에서 1부터 순서대로 매기고(SERIES_TOPICS 만), 다음 편은 같은 주제의
    바로 다음 편 → 없으면 팩의 다음 편 순서로 고른다.
    """
    pieces = [p for p in (pieces or []) if isinstance(p, dict)]
    totals = {}
    for piece in pieces:
        if piece.get("series_mark"):
            topic = piece.get("topic") or ""
            totals[topic] = totals.get(topic, 0) + 1
    for piece in pieces:
        topic = piece.get("topic") or ""
        piece["series_total"] = totals.get(topic, 0) if piece.get("series_mark") else 0
    for index, piece in enumerate(pieces):
        nxt = next((p for p in pieces[index + 1:]
                    if (p.get("topic") or "") == (piece.get("topic") or "")), None)
        if nxt is None and index + 1 < len(pieces):
            nxt = pieces[index + 1]
        piece["next_id"] = (nxt or {}).get("id") or ""
        piece["next_title"] = (nxt or {}).get("title") or ""
        piece["next_preview"] = next_preview_line(piece, nxt)
        piece["follow_cta"] = follow_cta_line(piece.get("id") or "")
        piece["series_badge"] = series_badge(piece)
    return pieces


# ---------------------------------------------------------------------------
# 10장 총정리(roundup) 포맷 · 댓글 DM 전환 규칙 (2026-12-13 확정 · 영구 규칙)
# ---------------------------------------------------------------------------
#  테마·특집·다이어리/팝업 '총정리' 편은 6~7장 팩이 아니라 **10장 고정** 구성으로 만든다.
#   1장 표지(제품 컷 + 가격 스티커 + 상단 EVENT 배지 + 리드 1줄 + 타이틀 2줄)
#   2장 날짜·가격표(날짜별·가격 우측 정렬 리스트)
#   3~7장 제품 상세 5장(단독샷 + 가격 + 포인트 2~3개 + 출시일)
#   8장 예산·선물 가이드(2만/5만/7만 등 예산·대상별 추천)
#   9장 사는 법 3단계(앱 재고찾기 → 매장·링크 → 2차 입고일)
#  10장 엔딩(참여 질문 + DM 키워드 + @todaykitty.kr 팔로우 유도)
#  캡션은 **12블록**이고, `caption.txt` 맨 아래에 **고정 댓글 문구**를 구분선과 함께 붙인다
#  (게시 후 첫 댓글로 다는 문구 — 답댓이 없어도 DM이 나가게 하는 전환 장치).
ROUNDUP_VERSION = "2026-12-13"
ROUNDUP_SLIDES = 10
ROUNDUP_DETAIL_SLIDES = 5
ROUNDUP_CAPTION_BLOCKS = 12
ROUNDUP_EVENT_BADGE = "EVENT 댓글에 '키티' 남기면 링크·캘린더 DM"
ROUNDUP_PINNED_COMMENT = "답댓이 안 달려도 팔로우 후 댓글 남기면 DM 자동 발송돼요"
ROUNDUP_PINNED_SEPARATOR = "——— 고정 댓글 · 게시 후 첫 댓글로 달기 ———"
ROUNDUP_DEFAULT_PAGE_HINT = "구성은 4번째 장, 예산별 추천은 8번째 장에 있어요"
ROUNDUP_SLIDE_PLAN = (
    {"no": 1, "layout": "roundup_cover", "role": "표지",
     "needs": "제품 컷·가격 스티커·상단 EVENT 배지·리드 1줄·타이틀 2줄"},
    {"no": 2, "layout": "roundup_table", "role": "날짜·가격표",
     "needs": "날짜별·가격 우측 정렬 리스트"},
    {"no": 3, "layout": "roundup_product", "role": "제품 상세 1",
     "needs": "단독샷·가격·포인트 2~3개·출시일"},
    {"no": 4, "layout": "roundup_product", "role": "제품 상세 2",
     "needs": "단독샷·가격·포인트 2~3개·출시일"},
    {"no": 5, "layout": "roundup_product", "role": "제품 상세 3",
     "needs": "단독샷·가격·포인트 2~3개·출시일"},
    {"no": 6, "layout": "roundup_product", "role": "제품 상세 4",
     "needs": "단독샷·가격·포인트 2~3개·출시일"},
    {"no": 7, "layout": "roundup_product", "role": "제품 상세 5",
     "needs": "단독샷·가격·포인트 2~3개·출시일"},
    {"no": 8, "layout": "roundup_budget", "role": "예산·선물 가이드",
     "needs": "2만/5만/7만 등 예산·대상별 추천"},
    {"no": 9, "layout": "roundup_how", "role": "사는 법 3단계",
     "needs": "앱 재고찾기 → 매장·링크 → 2차 입고일"},
    {"no": 10, "layout": "roundup_closing", "role": "엔딩",
     "needs": "참여 질문 + DM 키워드 + @todaykitty.kr 팔로우 유도"},
)
ROUNDUP_RULE = (
    "테마·특집·다이어리/팝업 총정리 편은 10장 고정 포맷(표지 → 날짜·가격표 → 제품 상세 5장 → "
    "예산·선물 가이드 → 사는 법 3단계 → 엔딩)으로 만들고, 캡션은 12블록(첫 줄 검색어 → 리드 → 저장 → "
    "공유 → 이번 편 팩트 → 장 안내 → 일정·가격 → 사는 법 → 확인된 반응 → 참여 질문·본인 답 → "
    "DM 키워드 → 팔로우·링크)으로 쓴 뒤 `caption.txt` 하단에 고정 댓글 문구를 구분선과 함께 붙인다.")


def is_roundup(piece) -> bool:
    """10장 총정리 편인지 — `format="total_roundup"` 또는 `caption_mode="roundup"`."""
    piece = piece or {}
    return (str(piece.get("format") or "").strip() == "total_roundup"
            or str(piece.get("caption_mode") or "").strip() == "roundup")


def roundup_slide_plan(piece=None) -> list:
    """10장 총정리 장 구성(1~10장 레이아웃·역할) — 렌더·검증이 같은 표를 쓴다."""
    return [dict(row) for row in ROUNDUP_SLIDE_PLAN]


def roundup_cover_badge(cand) -> str:
    """표지 상단 EVENT 배지 — 편의 DM 키워드를 배지 문구에 그대로 넣는다."""
    keyword = str((cand or {}).get("dm_keyword") or "키티").strip() or "키티"
    return ROUNDUP_EVENT_BADGE.replace("'키티'", "'%s'" % keyword)


def pinned_comment_block() -> str:
    """`caption.txt` 하단에 붙이는 고정 댓글 블록(구분선 + 문구)."""
    return "%s\n%s" % (ROUNDUP_PINNED_SEPARATOR, ROUNDUP_PINNED_COMMENT)


def roundup_page_hint(piece) -> str:
    """본문 중간에서 끝까지 넘기게 하는 장 안내 한 줄(총정리 편 기본값 포함)."""
    return str((piece or {}).get("page_hint") or "").strip() or ROUNDUP_DEFAULT_PAGE_HINT


def roundup_dm_line(piece) -> str:
    """DM 키워드 강조 줄 — 댓글 키워드와 보내 줄 것(링크·캘린더)을 함께 적는다."""
    piece = piece or {}
    keyword = str(piece.get("dm_keyword") or "키티").strip() or "키티"
    promise = str(piece.get("dm_promise") or "입고일 캘린더와 상품 링크").strip()
    return "댓글에 '%s' 한 마디만 남겨 주세요\n%s를 DM으로 보내드려요" % (keyword, promise)


def roundup_hashtags(piece) -> str:
    tags = [str(t).strip() for t in ((piece or {}).get("hashtags") or []) if str(t).strip()]
    return " ".join(tags) if tags else "#헬로키티 #산리오 #신상 #굿즈"


def roundup_caption_blocks(piece, save=None, share=None, follow=None) -> list:
    """총정리 캡션 12블록 — ①첫 줄 검색어 ②리드 ③저장 ④공유 ⑤이번 편 팩트 ⑥장 안내

    ⑦일정·가격 ⑧사는 법 ⑨확인된 반응 ⑩참여 질문·본인 답 ⑪DM 키워드 ⑫팔로우·링크.
    """
    piece = piece or {}
    save = save or save_cta_line(piece.get("id") or "")
    share = share or share_save_format(piece)
    follow = follow or (str(piece.get("follow_cta") or "").strip()
                        or follow_cta_line(piece.get("id") or ""))
    blocks = [caption_search_line(piece)]
    lead = str(piece.get("lead") or piece.get("subtitle") or "").strip()
    if lead:
        blocks.append(lead)
    blocks.append(save)
    if isinstance(share, dict) and share.get("line"):
        blocks.append(share["line"])
    facts = [str(f).strip() for f in (piece.get("caption_facts") or []) if str(f).strip()][:4]
    if facts:
        blocks.append("[이번 편]\n" + "\n".join("· " + fact for fact in facts))
    blocks.append(roundup_page_hint(piece))
    schedule = str(piece.get("caption_schedule") or "").strip()
    if schedule:
        blocks.append("[일정·가격]\n" + schedule)
    steps = [str(step).strip() for step in (piece.get("caption_how") or []) if str(step).strip()][:3]
    if steps:
        blocks.append("[사는 법]\n" + "\n".join("%d. %s" % (i, step) for i, step in enumerate(steps, 1)))
    reaction = str(piece.get("caption_reaction") or "").strip()
    if reaction:
        blocks.append("[확인된 반응]\n" + reaction)
    question = str(piece.get("caption_question") or "").strip()
    answer = str(piece.get("caption_answer") or "").strip()
    if question:
        blocks.append(question + (("\n" + answer) if answer else ""))
    blocks.append(roundup_dm_line(piece))
    blocks.append(follow + "\n프로필 링크: %s" % HUB_BASE)
    return [block for block in blocks if str(block).strip()]


def roundup_caption(piece, views=None) -> str:
    """총정리 캡션(12블록 + 해시태그·대가성 고지) — 종결어미가 겹치지 않는 조합을 골라 쓴다."""
    piece = piece or {}
    preferred = share_save_format(piece)
    start = SHARE_SAVE_KEYS.index(preferred["key"]) if preferred.get("key") in SHARE_SAVE_KEYS else 0
    order = [SHARE_SAVE_BY_KEY[SHARE_SAVE_KEYS[(start + i) % len(SHARE_SAVE_KEYS)]]
             for i in range(len(SHARE_SAVE_KEYS))]
    save_line = save_cta_line(piece.get("id") or "")
    saves = [save_line] + [row for row in SAVE_CTA_LINES if row != save_line]
    follow_default = str(piece.get("follow_cta") or "").strip() or follow_cta_line(piece.get("id") or "")
    follows = [follow_default] + [row for row in FOLLOW_CTA_LINES if row != follow_default]
    chosen, blocks, text = order[0], [], ""
    for save in saves:
        for share in order:
            for follow in follows:
                candidate_blocks = roundup_caption_blocks(piece, save, share, follow)
                candidate = ("\n\n".join(candidate_blocks) + "\n\n" + roundup_hashtags(piece)
                             + "\n" + SSOT_DISCLOSURE)[:2200]
                if (len(candidate_blocks) == ROUNDUP_CAPTION_BLOCKS
                        and not caption_ending_repeats(candidate)
                        and caption_gate(candidate)["ok"]):
                    chosen, blocks, text = share, candidate_blocks, candidate
                    break
            if text:
                break
        if text:
            break
    if not text:
        blocks = roundup_caption_blocks(piece, save_line, chosen, follow_default)
        text = ("\n\n".join(blocks) + "\n\n" + roundup_hashtags(piece)
                + "\n" + SSOT_DISCLOSURE)[:2200]
    piece["share_save"] = {"key": chosen["key"], "label": chosen["label"], "line": chosen["line"]}
    piece["caption_block_count"] = len(blocks)
    piece["caption_blocks"] = blocks
    return text


def roundup_problems(piece, data=None) -> list:
    """10장 총정리 편 검증 — 장 구성·표지 요소·상세 5장·예산·사는 법·엔딩·캡션 12블록·팩트 추적."""
    problems = []
    piece = piece or {}
    label = piece.get("id") or "?"
    if not is_roundup(piece):
        return ["%s 총정리(total_roundup) 포맷이 아님" % label]
    slides = [slide for slide in (piece.get("slides") or []) if isinstance(slide, dict)]
    if len(slides) != ROUNDUP_SLIDES:
        problems.append("%s 카드 %d장 — 총정리 포맷은 %d장 고정" % (label, len(slides), ROUNDUP_SLIDES))
    for index, row in enumerate(ROUNDUP_SLIDE_PLAN):
        if index < len(slides) and slides[index].get("layout") != row["layout"]:
            problems.append("%s %d장 레이아웃이 %s 가 아님(%r)" %
                            (label, row["no"], row["layout"], slides[index].get("layout")))
    keyword = str(piece.get("dm_keyword") or "키티").strip()
    cover = slides[0] if slides else {}
    title = str(cover.get("title") or "")
    if len([row for row in title.split("\n") if row.strip()]) != 2:
        problems.append("%s 표지 타이틀이 2줄이 아님" % label)
    if not str(cover.get("lead") or "").strip():
        problems.append("%s 표지 리드 1줄 없음" % label)
    if not str(cover.get("price") or piece.get("price") or "").strip():
        problems.append("%s 표지 가격 스티커 없음" % label)
    badge = str(cover.get("badge") or "")
    if "EVENT" not in badge or keyword not in badge:
        problems.append("%s 표지 EVENT 배지에 DM 키워드(%s)가 없음: %r" % (label, keyword, badge))
    if not str(cover.get("image") or piece.get("image") or "").strip():
        problems.append("%s 표지 제품 컷 없음" % label)
    table = slides[1] if len(slides) > 1 else {}
    rows = [row for row in (table.get("rows") or []) if isinstance(row, dict)]
    if len(rows) < 2:
        problems.append("%s 날짜·가격표 행이 %d개(2개 이상 필요)" % (label, len(rows)))
    for row in rows:
        if not str(row.get("date") or "").strip() or not str(row.get("price") or "").strip():
            problems.append("%s 날짜·가격표 행에 날짜/가격 누락: %r" % (label, row))
    details = slides[2:2 + ROUNDUP_DETAIL_SLIDES]
    for offset, slide in enumerate(details):
        item = slide.get("item") or {}
        no = 3 + offset
        if not str(item.get("image") or "").strip():
            problems.append("%s %d장 상품 사진 없음" % (label, no))
        if not str(item.get("price") or "").strip():
            problems.append("%s %d장 가격 없음" % (label, no))
        if not str(item.get("released") or "").strip():
            problems.append("%s %d장 출시일 없음" % (label, no))
        points = [point for point in (slide.get("points") or []) if str(point).strip()]
        if not (2 <= len(points) <= 3):
            problems.append("%s %d장 포인트가 %d개(2~3개)" % (label, no, len(points)))
    budget = slides[7] if len(slides) > 7 else {}
    budgets = [row for row in (budget.get("budgets") or []) if isinstance(row, dict)]
    if len(budgets) < 2:
        problems.append("%s 예산 가이드가 %d단(2단 이상 필요)" % (label, len(budgets)))
    for row in budgets:
        picks = [pick for pick in (row.get("picks") or []) if isinstance(pick, dict)]
        if not str(row.get("label") or "").strip() or not picks:
            problems.append("%s 예산 가이드 항목에 예산명/추천 누락: %r" % (label, row))
        for pick in picks:
            if not str(pick.get("name") or "").strip() or not str(pick.get("price") or "").strip():
                problems.append("%s 예산 추천에 상품명/가격 누락: %r" % (label, pick))
    how = slides[8] if len(slides) > 8 else {}
    steps = [step for step in (how.get("steps") or []) if isinstance(step, dict)]
    if len(steps) != 3:
        problems.append("%s 사는 법 단계가 %d개(3단계 고정)" % (label, len(steps)))
    for step in steps:
        if not str(step.get("title") or "").strip():
            problems.append("%s 사는 법 단계 제목 누락: %r" % (label, step))
    closing = slides[9] if len(slides) > 9 else {}
    if not str(closing.get("question") or "").strip():
        problems.append("%s 엔딩 참여 질문 없음" % label)
    if not str(closing.get("answer") or "").strip():
        problems.append("%s 엔딩 본인 답 1줄 없음" % label)
    if str(closing.get("dm_keyword") or keyword).strip() != keyword:
        problems.append("%s 엔딩 DM 키워드가 편 키워드와 다름" % label)
    if not str(closing.get("follow") or "").strip():
        problems.append("%s 엔딩 팔로우 유도 없음" % label)
    caption = piece.get("caption") or ""
    gate = caption_gate(caption)
    if not gate["ok"]:
        problems.append("%s 캡션 게이트 실패: %s" % (label, "; ".join(gate["problems"])))
    # 개발·내부 용어 금지 — 10장 슬라이드·표·예산·사는 법·엔딩 문구
    problems += reader_dev_problems({"slides": slides}, "%s 카드" % label)
    blocks = piece.get("caption_blocks") or []
    if len(blocks) != ROUNDUP_CAPTION_BLOCKS:
        problems.append("%s 캡션 블록 %d개(총정리 포맷은 %d블록)" % (label, len(blocks), ROUNDUP_CAPTION_BLOCKS))
    if caption and roundup_page_hint(piece) not in caption:
        problems.append("%s 캡션에 장 안내(중간 넘김) 문구 없음" % label)
    if caption and roundup_dm_line(piece) not in caption:
        problems.append("%s 캡션에 DM 키워드 안내 없음" % label)
    if caption and keyword not in caption:
        problems.append("%s 캡션에 DM 키워드(%s) 없음" % (label, keyword))
    for term in TEASER_FUNNEL_TERMS:
        if term in caption:
            problems.append("%s 캡션에 티저 퍼널 표현 '%s'" % (label, term))
    if data is not None:
        blob = _ssot_source_blob(data)
        rows = [row for row in (data.get("items") or []) if isinstance(row, dict)]
        by_title = {str(row.get("title") or "").strip(): row for row in rows}
        ssot_prices = {str(row.get("price") or "").strip() for row in rows if str(row.get("price") or "").strip()}
        for product in [slide.get("item") or {} for slide in details]:
            name = str(product.get("name") or "").strip()
            price = str(product.get("price") or "").strip()
            for field, value in (("name", name), ("price", price)):
                if value and value.lower() not in blob:
                    problems.append("%s 사실 추적 실패(%s): %s" % (label, field, value))
            source = by_title.get(name)
            if name and source is None:
                problems.append("%s 상세 장 상품이 data.json 에 없음: %s" % (label, name))
            elif source is not None:
                source_price = str(source.get("price") or "").strip()
                if price and source_price and price != source_price:
                    problems.append("%s 상세 장 가격이 SSOT 와 다름: %s ≠ %s" %
                                    (label, price, source_price))
        for row in budgets:
            for pick in row.get("picks") or []:
                value = str((pick or {}).get("price") or "").strip()
                if value and value.lower() not in blob:
                    problems.append("%s 예산 추천 가격이 SSOT 에 없음: %s" % (label, value))
                elif value and value not in ssot_prices:
                    problems.append("%s 예산 추천 가격이 SSOT 상품가와 다름: %s" % (label, value))
    return problems


def caption_sentence_endings(text: str):
    """문장별 종결어미 분류 목록 — 해시태그·링크·코드펜스 줄은 문장이 아니므로 뻐진다."""
    endings = []
    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line or line.startswith("```"):
            continue
        if line.startswith("#") or line.startswith("http"):
            continue
        for chunk in re.split(r"[.!?…]+", line):
            chunk = chunk.strip().strip('"\'”’)]}').strip()
            if len(chunk) < 6:
                continue
            for label, pattern in ENDING_PATTERNS:
                if re.search(pattern, chunk):
                    endings.append(label)
                    break
    return endings


def caption_ending_repeats(text: str):
    """같은 종결어미가 두 문장 이상 연달아 나온 자리 목록(종결어미 반복 금지 규칙)."""
    endings = caption_sentence_endings(text)
    repeats = []
    for index in range(1, len(endings)):
        if endings[index] == endings[index - 1]:
            repeats.append({"ending": endings[index], "at": index + 1})
    return repeats


def caption_gate(text: str, first_line: str | None = None) -> dict:
    """캡션 검수 게이트 — ① 첫 줄 검색어 ② 저장 유도 ③ 종결어미 반복 ④ 개발·내부 용어 금지.

    반환: {ok, problems[], first_line, has_search, has_save, ending_repeats[], dev_terms[]}
    """
    text = text or ""
    lines = [line.strip() for line in text.splitlines()
             if line.strip() and line.strip() != "```"]
    report = {"ok": True, "problems": [], "first_line": "", "has_search": False,
              "has_save": False, "ending_repeats": [], "dev_terms": []}
    if not lines:
        report["ok"] = False
        report["problems"].append("캡션이 비었습니다")
        return report

    first = (first_line or lines[0]).strip()
    report["first_line"] = first
    low = first.lower()
    has_kitty = any(term.lower() in low for term in KITTY_SEARCH_TERMS)
    store_names = [name for name, _ in STORE_HINTS]
    has_store = any(name.lower() in low for name in store_names)
    has_intent = any(word in first for words in SEARCH_INTENT_WORDS.values() for word in words)
    if first.startswith("#"):
        report["problems"].append("첫 줄이 해시태그입니다 — 실제 검색어를 넣으세요")
    if len(first) < CAPTION_FIRST_LINE_MIN:
        report["problems"].append("첫 줄이 너무 짧습니다(%d자) — 검색어로 읽히지 않습니다" % len(first))
    if len(first) > CAPTION_FIRST_LINE_MAX:
        report["problems"].append("첫 줄이 너무 깁니다(%d자) — 검색어는 %d자 이내로" %
                                 (len(first), CAPTION_FIRST_LINE_MAX))
    if not has_kitty:
        report["problems"].append("첫 줄에 헬로키티·산리오 같은 캐릭터 검색어가 없습니다")
    if not (has_store or has_intent):
        report["problems"].append("첫 줄에 판매처나 찾는 말(품번·재입고·가격 등)이 없습니다")
    report["has_search"] = bool(has_kitty and (has_store or has_intent)
                                and not first.startswith("#"))

    report["has_save"] = any(marker in text for marker in SAVE_MARKERS)
    if not report["has_save"]:
        report["problems"].append("저장 유도 문구가 없습니다('저장해 두고 매장 갈 때 확인해 보세요' 등)")

    report["ending_repeats"] = caption_ending_repeats(text)
    for repeat in report["ending_repeats"]:
        report["problems"].append("%d번째 문장이 앞 문장과 같은 종결어미(~%s)입니다" %
                                 (repeat["at"], repeat["ending"]))
    # ④ 개발·내부 시스템 용어 금지 (2026-12-13 확정 · 영구 규칙)
    report["dev_terms"] = [hit["match"] for hit in dev_term_hits(text)]
    report["problems"] += dev_term_problems(text, "캡션")
    report["ok"] = not report["problems"]
    return report


def render_daily(base: date, collected, applied_items, weekly=None):
    if weekly is None:
        weekly = base.weekday() == 5  # 토요일 = 주 1회 저장형 팩 요일
    lines = []
    lines.append("# %s 헬로키티·산리오 신상 브리핑 (자동 초안)" % base.isoformat())
    lines.append("")
    lines.append("- 생성: `python3 work/hellokitty-hub/collect_news.py` (자동화 스크립트)")
    lines.append("- 생성 시각: %s" % now().strftime("%Y-%m-%d %H:%M"))
    lines.append("- 후보 큐: `collected/%s.json`" % base.isoformat())
    lines.append("- 100% 팩트 원칙: 아래 값은 수집 원문 기준입니다. 가격·재고·출시일은 발행 전 원문에서 한 번 더 확인하세요.")
    lines.append("")

    lines.append("## 0. 소스 상태")
    lines.append("")
    lines.append("| 소스 | 상태 | HTTP | 수집 | 신규 | 비고 |")
    lines.append("|---|---|---|---|---|---|")
    for entry in collected["status_log"]:
        lines.append("| %s | %s | %s | %s | %s | %s |" % (
            entry.get("label", entry["source"]),
            entry.get("state", "ok"),
            entry.get("http_status") if entry.get("http_status") is not None else "-",
            entry.get("raw_count", 0),
            entry.get("new_count", 0),
            (entry.get("note") or "").replace("|", "/"),
        ))
    lines.append("")

    store_counts = collected.get("counts", {}).get("by_store") or {}
    if store_counts:
        lines.append("## 0-1. 판매처별 신규 후보")
        lines.append("")
        lines.append("| 판매처 | 후보 | 포착 소스 |")
        lines.append("|---|---|---|")
        for name, count in store_counts.items():
            srcs = sorted({c.get("source", "") for c in collected["candidates"]
                           if (c.get("store") or "미확인") == name})
            lines.append("| %s | %d | %s |" % (name, count, ", ".join(srcs)))
        lines.append("")

    hint_counts = collected.get("counts", {}).get("by_store_hint") or {}
    if hint_counts:
        lines.append("판매처 쿼리 수집(원본·태깅 전): "
                     + " · ".join("%s %d" % (k, v) for k, v in hint_counts.items()))
        lines.append("")

    keyword_counts = collected.get("counts", {}).get("by_dm_keyword") or {}
    if keyword_counts:
        lines.append("## 0-2. 매니챗 키워드 분포 (#1)")
        lines.append("")
        lines.append("| 키워드 | 후보 | 직통 URL 규칙 |")
        lines.append("|---|---|---|")
        for keyword, count in keyword_counts.items():
            lines.append("| [%s] | %d | `%s/#<item_id>` |" % (keyword, count, HUB_BASE))
        lines.append("")

    ga4 = collected.get("ga4")
    if ga4:
        lines.append("## 0-3. GA4 가중치 적용 (#5)")
        lines.append("")
        lines.append("- 기간: %s · 출처: %s" % (ga4.get("period") or "-", ga4.get("source") or "-"))
        if ga4.get("content_type"):
            lines.append("- 영역 비중: " + " · ".join("%s %s" % (k, v) for k, v in ga4["content_type"].items()))
        if ga4.get("keywords"):
            lines.append("- 키워드 클릭: " + " · ".join("%s %s" % (k, v) for k, v in ga4["keywords"].items()))
        lines.append("- 이 비중으로 후보 정렬·영역 선택(`--domains auto`)이 바뀝니다.")
        lines.append("")

    # 상품 역할 3분류 · 시즌 테마 (2026-12-12 확정 영구 규칙)
    role_counts = collected.get("counts", {}).get("by_role") or {}
    theme_counts = collected.get("counts", {}).get("by_season_theme") or {}
    season_labels = collected.get("season_themes") or []
    if role_counts or theme_counts:
        lines.append("## 0-4. 상품 역할 3분류 · 시즌 테마 (영구 규칙)")
        lines.append("")
        if role_counts:
            lines.append("| 역할 | 설명 | 후보 |")
            lines.append("|---|---|---|")
            for key in PRODUCT_ROLE_ORDER:
                info = PRODUCT_ROLES[key]
                lines.append("| %s(%s) | %s | %d |" % (
                    info["label"], key, info["desc"], role_counts.get(key, 0)))
            lines.append("")
        for key in PRODUCT_ROLE_ORDER:
            if role_counts.get(key):
                lines.append("- **%s** — %s" % (PRODUCT_ROLES[key]["label"], PRODUCT_ROLES[key]["rule"]))
        if season_labels:
            line = "- 이번 달 시즌 테마: " + " · ".join(season_labels)
            if theme_counts:
                line += " (후보: " + " · ".join("%s %d건" % (k, v) for k, v in theme_counts.items()) + ")"
            lines.append(line)
        lines.append("- 쿠팡·쇼핑커넥트 대량 보강은 주 1~2회 시즌 테마 단위로 묶어서 진행합니다(화·금 권장).")
        lines.append("")

    # 큐레이션 테마(사용 상황 묶음) · 아카이브 기록 후보 (2026-12-13 확정)
    curation_counts = collected.get("counts", {}).get("by_curation_theme") or {}
    curation_rows = [c for c in collected.get("candidates") or [] if c.get("curation_themes")]
    lines.append("## 0-5. 큐레이션 테마 · 아카이브 기록 후보 (영구 규칙)")
    lines.append("")
    lines.append("- %s." % SELLER_BUNDLE_RULE)
    lines.append("- 이번 회차 후보 중 큐레이션 테마가 붙은 건: %d건." % len(curation_rows))
    if curation_counts:
        ordered = sorted(curation_counts.items(),
                         key=lambda kv: CURATION_THEME_ORDER.index(kv[0])
                         if kv[0] in CURATION_THEME_ORDER else 99)
        for key, count in ordered:
            sample = [c.get("title") or "" for c in curation_rows if key in (c.get("curation_themes") or [])]
            lines.append("- **%s** %d건 — %s%s" % (
                CURATION_THEMES.get(key, {}).get("label", key), count,
                ", ".join(s[:28] for s in sample[:3]), " …" if len(sample) > 3 else ""))
    else:
        lines.append("- 아직 테마로 묶을 만큼 후보가 모이지 않았습니다. 모인 대로 사용 상황 기준으로 묶어 편성합니다.")
    bundle_titles = [(c.get("title") or "") for c in collected.get("candidates") or []
                     if seller_bundle_issue(c.get("title") or "")]
    if bundle_titles:
        lines.append("- [!] 판매처 묶음 제목 %d건(테마 기준으로 다시 묶기): %s" % (
            len(bundle_titles), ", ".join(t[:24] for t in bundle_titles[:4])))
    archive_rows = archive_candidates([c for c in collected.get("candidates") or []
                                       if isinstance(c, dict)])
    lines.append("")
    lines.append("### 아카이브(archive.json) 확정 스키마 누적 — 2026-12-13 확정")
    lines.append("")
    lines.append("- 스키마: %s · 경로 `%s` · 재생성 `python3 %s`." % (
        ARCHIVE_SCHEMA_STATUS, ARCHIVE_PATH, ARCHIVE_BUILD_SCRIPT))
    lines.append("- 항목 12필드: " + " · ".join(ARCHIVE_ITEM_FIELDS) + " (선택: related · fit).")
    lines.append("- 분류: " + " · ".join("%s=%s" % (key, ARCHIVE_CATEGORIES[key])
                                    for key in ARCHIVE_CATEGORY_ORDER) + " — 2026년 이후 사건만.")
    lines.append("- 후보는 `daily/%s-%s` 에 확정 스키마 형식으로 먼저 쌓고, 본체 병합은 append-only(`--archive-plan --archive-merge`)로 한다." % (
        base.isoformat(), ARCHIVE_CANDIDATE_SUFFIX))
    if archive_rows:
        for row in archive_rows[:8]:
            state = "" if row.get("ready") else " · 보완 " + ", ".join(row.get("missing") or [])
            lines.append("  - %s · %s(%s) · %s%s" % (
                row["date_label"], row.get("kind") or row["category"], row["category"],
                row["title"][:36], state))
        if len(archive_rows) > 8:
            lines.append("  - … %d건 더" % (len(archive_rows) - 8))
        lines.append("- 도슨트 해설·이미지·이미지 출처는 확인된 값만 채운다(자동 생성 금지). `data.json` 항목의 `archive` 객체에 적어 두면 그 값이 우선한다.")
    else:
        lines.append("- 이번 회차 아카이브 후보 없음.")
    lines.append("")

    buckets = {"D-N": [], "D-Day": [], "D+N": [], "unknown": []}
    for cand in collected["candidates"]:
        buckets.setdefault(cand["phase"], []).append(cand)

    def section(phase, heading, guide):
        rows = buckets.get(phase) or []
        lines.append("## %s %s (%d건)" % (phase, heading, len(rows)))
        lines.append("")
        lines.append("> " + guide)
        lines.append("")
        if not rows:
            lines.append("- 오늘은 해당 단계 신규 후보가 없습니다.")
            lines.append("")
            return
        for cand in rows[:12]:
            price = cand.get("price") or "가격 미확인"
            lines.append("- **%s** — %s · %s · %s" % (
                cand["title"], price, cand.get("release_date") or cand.get("published") or "일자 미확인",
                cand.get("press") or cand["source"]))
            lines.append("  - 링크: %s" % cand["link"])
            lines.append("  - 매니챗: [%s] · 직통 %s" % (
                cand.get("dm_keyword") or dm_keyword_for(cand.get("content_type")),
                cand.get("direct_url") or direct_url(cand["id"])))
            if cand.get("subtitle"):
                lines.append("  - 요약: %s" % cand["subtitle"][:160])
        lines.append("")

    section("D-N", "발매 전 (기대감·예약 일정)", "사전예약/응모 일정과 예상 판매처를 정리하고, 오픈 시각을 캡션 첫 줄에 넣습니다.")
    section("D-Day", "발매 당일 (오늘 오픈)", "판매처 직통 링크·정가·선착순 여부를 확정해 카드 2장(가격표)을 먼저 올립니다.")
    section("D+N", "발매 후 (후기·재고)", "실물 후기와 재고 조회 팁을 묶어 저장 유도형 콘텐츠로 만듭니다.")

    best_rows = [c for c in collected["candidates"] if (c.get("content_type") or "") == "bestseller"]
    lines.append("## 2-B. 베스트셀러·상시 인기 트랙 (%d건)" % len(best_rows))
    lines.append("")
    lines.append("> 신상이 아니라 '지금도 잘 팔리는' 상품입니다. 근거(네이버 쇼핑 노출 순위·리뷰·구매)를 카드 3장에 그대로 적고, 카드·DM에는 그 상품 직통 링크만 씁니다.")
    lines.append("")
    if not best_rows:
        lines.append("- 오늘은 새로 잡힌 베스트셀러 후보가 없습니다.")
    for cand in best_rows[:10]:
        pop = cand.get("popularity") or {}
        lines.append("- **%s** — %s · %s" % (cand["title"], cand.get("price") or "가격 미확인", cand.get("store") or "-"))
        lines.append("  - 근거: %s" % (pop.get("basis") or "네이버 쇼핑 인기 지표"))
        lines.append("  - 매니챗: [%s] · 직통 %s" % (cand.get("dm_keyword") or "베스트", cand.get("direct_url") or direct_url(cand["id"])))
        lines.append("  - 원문: %s" % cand["link"])
    lines.append("")

    # 팝업·콜라보 = 실물 상품 세트 동반 (2026-12-12 확정 규칙)
    lines.append("## 2-C. 팝업·콜라보 — 상품 세트 동반 점검")
    lines.append("")
    lines.append("> 일정·장소만으로 팝업 카드를 만들지 않는다. 실제 판매 상품(명·가격·링크·사진)을 `products[]`로 연결한 뒤 올린다.")
    lines.append("> 상품 5종 이상이면 ① 총정리 + ② 카테고리 특집 편으로 나뉜다(점검: `collect_news.py --collab-plan`).")
    lines.append("")
    try:
        hub_data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        hub_data = {"items": []}
    collab_rows = [it for it in (hub_data.get("items") or [])
                   if not it.get("collab_product")
                   and ((it.get("content_type") or "") == "popup" or it.get("collab_size"))]
    if not collab_rows:
        lines.append("- 등록된 팝업·콜라보 항목이 없습니다.")
    for it in collab_rows:
        plan = collab_plan(it)
        state = ("분할 %d편" % len(plan["editions"]) if plan["needs_split"] else
                 "단일 편" if plan["size"] else "상품 세트 미연결 · 발행 보류")
        lines.append("- `%s` %s — 상품 %d종 · %s · [%s] %s" % (
            it.get("id"), it.get("title"), plan["size"], state,
            it.get("dm_keyword") or "팝업", direct_url(it.get("id"))))
    lines.append("")

    # ----------------------------------------------------------------
    # 주 1회 저장형 팩 (#3) — 토요일 또는 --weekly
    # ----------------------------------------------------------------
    if weekly:
        lines.append("## 2-D. 주 1회 저장형 팩 (이번 주 토요일)")
        lines.append("")
        lines.append("> 저장·재방문용 포맷입니다. 신상 단발이 아니라 '이번 주말 어디를 어떤 순서로 돌지'와 '다음 주 재입고 날짜'를 한 장에 담아 저장하게 만듭니다.")
        lines.append("")
        lines.append("### 편성 (5장)")
        lines.append("1. 표지: 이번 주말 키티 동선 N곳 (지역·요일)")
        lines.append("2. 주말 동선 지도형: 팝업·매장 3곳을 거리 순으로 (운영시간·예약 여부)")
        lines.append("3. 재입고 캘린더: 이번 주 확인된 재입고·2차 판매 날짜만 (미확인은 넣지 않음)")
        lines.append("4. 예산별 선택: 1,000원대 / 1만원대 / 3만원 이상")
        lines.append("5. 저장 CTA: '다음 주 재입고 날짜는 여기서 계속 업데이트' + 직통 DM 키워드")
        lines.append("")
        lines.append("### 이번 주 소재 (수집 결과에서 자동 추림)")
        popup_rows = [c for c in collected["candidates"] if (c.get("content_type") or "") == "popup"][:3]
        best_rows = [c for c in collected["candidates"] if (c.get("content_type") or "") == "bestseller"][:3]
        day_rows = [c for c in collected["candidates"] if c.get("phase") in ("D-N", "D-Day")][:4]
        if popup_rows:
            lines.append("- 팝업·전시: " + " · ".join("%s(%s)" % (c["title"][:24], (c.get("period_end") or "기간 확인")) for c in popup_rows))
        if best_rows:
            lines.append("- 상시 인기: " + " · ".join("%s %s" % (c["title"][:20], c.get("price") or "가격 확인") for c in best_rows))
        if day_rows:
            lines.append("- 일정: " + " · ".join("%s %s" % (c["title"][:18], c.get("release_date") or c.get("published") or "") for c in day_rows))
        if not (popup_rows or best_rows or day_rows):
            lines.append("- 이번 주 저장형 팩에 넣을 새 소재가 없습니다. 지난주 팩을 갱신하거나 건너뜁니다.")
        lines.append("")
        lines.append("### 저장형 캡션 틀")
        lines.append("```text")
        lines.append("이번 주말 헬로키티 팝업·재입고 동선")
        lines.append("")
        lines.append("1. (지역) 팝업 — 기간·운영시간·예약 여부")
        lines.append("2. (매장) 재입고 — 날짜·물량 근거")
        lines.append("3. 예산별로 고르는 기준")
        lines.append("")
        lines.append("다음 주 재입고 날짜는 이 게시물에 계속 업데이트합니다")
        lines.append("가기 전에 저장해 두고 하나씩 체크해 보세요")
        lines.append("댓글에 [주말] 남겨주시면 이번 주 동선 링크만 DM으로 보내드려요")
        lines.append("```")
        lines.append("")

    lines.append("## 4. data.json 추가 JSON 블록")
    lines.append("")
    if applied_items:
        lines.append("아래 항목은 `--apply` 로 `data.json` 에 병합되었습니다(need_review=true).")
        lines.append("")
        lines.append("```json")
        lines.append(json.dumps(applied_items, ensure_ascii=False, indent=2))
        lines.append("```")
    else:
        lines.append("병합된 신규 항목이 없습니다. 검수 후 아래 형식으로 직접 추가하거나 `--apply` 로 다시 실행하세요.")
    lines.append("")

    top = (collected["candidates"] or [{}])[0]
    top_keyword = top.get("dm_keyword") or dm_keyword_for(top.get("content_type"))
    top_link = top.get("direct_url") or direct_url(top.get("id") or "")
    # 2026-12-13 확정: 캡션 첫 줄은 해시태그가 아니라 실제 검색어, 저장 유도 문구는 필수
    search_line = caption_search_line(top) or "%s 헬로키티 신상" % base.strftime("%m.%d")
    save_line = save_cta_line(top.get("id") or top.get("title") or "")
    caption_text = "\n".join([
        search_line,
        "",
        "1. %s" % (top.get("title") or "오늘의 대표 신상"),
        "2. 실물 디테일과 출시 일정까지 한 번에 정리해 뒀어요",
        "",
        "가격과 재고는 매장마다 달라요",
        "%s." % save_line,
        "",
        "전체 품목과 상세 정보·재고 팁은 프로필 링크(todaykitty.kr) 또는 팔로우 + 댓글 [%s] 남기시면 "
        "DM으로 바로 보내드려요! (DM이 안 보이면 메시지 요청함 확인)" % top_keyword,
        "프로필 링크: todaykitty.kr",
        "제휴·문의: %s" % CONTACT_EMAIL,
        "",
        "#헬로키티 #산리오 #신상 #굿즈 #콜라보",
        "(대가성 고지: 본 게시물은 제휴 링크를 포함할 수 있습니다)",
    ])
    caption_check = caption_gate(caption_text)
    lines.append("## 5. 인스타그램 캡션 초안 (순수 텍스트 · 스토리텔링 원칙)")
    lines.append("")
    lines.append("> 첫 줄은 **실제 검색어**(판매처 + 상품 + 찾는 말)이고, 저장 유도 문구가 한 줄 들어간다(2026-12-13 확정 규칙).")
    lines.append("")
    lines.append("```text")
    lines.extend(caption_text.splitlines())
    lines.append("```")
    lines.append("")
    lines.append("- 캡션 검수: 첫 줄 검색어 %s · 저장 유도 %s · 종결어미 반복 %d건" % (
        "확인" if caption_check["has_search"] else "미달",
        "포함" if caption_check["has_save"] else "빠짐",
        len(caption_check["ending_repeats"])))
    for problem in caption_check["problems"]:
        lines.append("  - 보완: %s" % problem)
    lines.append("- DM 키워드 `[%s]` → `%s` (메인 페이지가 아니라 그 상품 직통 URL)" % (top_keyword, top_link))
    lines.append("")

    lines.append("## 6. 네이버 블로그 SEO 원고 틀 (순수 텍스트)")
    lines.append("")
    lines.append("> 주 1회 이상 발행. 인스타(단발·저장형)와 달리 검색 유입용이라 제목·소제목에 검색어를 그대로 박고, 표와 링크로 체류 시간을 만든다.")
    lines.append("")
    lines.append("```text")
    lines.append("제목(택1): %s 헬로키티 신상 총정리 | 가격·판매처·재고 확인법" % base.strftime("%Y년 %m월 %d일"))
    lines.append("         헬로키티 (상품명) 어디서 사지? 가격·재고·오픈런 후기 정리")
    lines.append("")
    lines.append("도입 3줄(첫 문단에 핵심 검색어 + 결론):")
    lines.append("- 오늘 확인된 키티 신상 N건과 가격대를 먼저 말한다.")
    lines.append("- 품절·재입고 여부를 한 줄로 단정한다(확인된 것만).")
    lines.append("")
    lines.append("소제목 1. 오늘 새로 나온 헬로키티 신상 (D-Day/D-N)")
    lines.append("본문: 검수 완료 항목 2~3개 · 각 항목에 출시일·가격·판매처·원문 링크")
    lines.append("")
    lines.append("소제목 2. 가격 비교표 (표 필수)")
    lines.append("본문: | 상품 | 가격 | 판매처 | 재고/일정 | · 미확인 가격은 '판매처 문의'")
    lines.append("")
    lines.append("소제목 3. 어디서 사야 가장 싼가 (채널별 차이)")
    lines.append("본문: 온라인몰·앱·매장 차이와 배송비 합산 기준")
    lines.append("")
    lines.append("소제목 4. 재고 확인 순서 (헛걸음 줄이기)")
    lines.append("본문: 판매처 앱 재고찾기 → 매장 전화 → 방문 · 캡처 대신 단계 설명")
    lines.append("")
    lines.append("소제목 5. 이번 주말 동선 (팝업·매장)")
    lines.append("본문: 지역·운영시간·예약 여부 · 지도 링크(네이버 지도)")
    lines.append("")
    lines.append("마무리: 다음 주 재입고 일정 예고 + 허브 직통 링크 %s/#<item_id>" % HUB_BASE)
    lines.append("이미지: 카드 5장을 순서대로 넣고 각 이미지 대체텍스트(alt)에 '상품명 + 가격'을 적는다.")
    lines.append("태그(10개): 헬로키티신상, 산리오굿즈, 헬로키티가격, 편의점신상, 콜라보굿즈, 키티팝업, 다이소헬로키티,")
    lines.append("        올리브영헬로키티, 무신사산리오, 키티재입고")
    lines.append("```")
    lines.append("")

    lines.append("## 7. 카드 렌더 · 발행 (검수 후)")
    lines.append("")
    top_id = (collected["candidates"] or [{}])[0].get("id")
    lines.append("```bash")
    lines.append("# 1) 카드 5장 JPEG 렌더 (1080x1350)")
    lines.append("python3 work/hellokitty-hub/render_cards.py --id %s --date %s" % (top_id or "<아이템 id>", base.isoformat()))
    lines.append("")
    lines.append("# 2) 5장 + caption.txt 검수 (가격·재고·대가성 고지)")
    lines.append("")
    lines.append("# 3) 발행 전 검증 (아무것도 올라가지 않음)")
    lines.append("python3 work/hellokitty-hub/publish_instagram.py --date %s --check-urls" % base.isoformat())
    lines.append("")
    lines.append("# 4) 강종구 님 승인 후 실제 발행")
    lines.append("python3 work/hellokitty-hub/publish_instagram.py --date %s --live" % base.isoformat())
    lines.append("```")
    lines.append("")
    lines.append("### 직통 DM · 매니챗 (#1)")
    lines.append("")
    lines.append("- 키워드 → **그 상품 링크 1개만** 발송한다(메인 페이지 금지).")
    lines.append("- 매칭표 생성: `python3 work/hellokitty-hub/collect_news.py --dm-sheet`")
    lines.append("- 상품별 직통 URL: `%s/#<item_id>` · 제휴 직링크가 있으면 그 링크가 우선" % HUB_BASE)
    lines.append("")
    lines.append("> 발행은 승인 후에만. 루틴은 렌더·검증까지만 하고 멈춘다.")
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 메인 파이프라인
# ---------------------------------------------------------------------------

FETCHERS = {
    "naver_news": fetch_naver_news,
    "google_news": fetch_google_news,
    "x": fetch_x,
    "naver_shopping": fetch_naver_shopping,
    "naver_shopping_store": fetch_naver_shopping_stores,
    "google_news_store": fetch_google_news_stores,
    "naver_news_store": fetch_naver_news_stores,
    # 비(非)세일 3개 영역 (2026-12-12 추가)
    "popup_news": fetch_popup_news,
    "popup_popply": fetch_popup_popply,
    "popup_popga": fetch_popup_popga,
    "fandom_x": fetch_fandom_x,
    "global_sanrio": fetch_global_sanrio,
    "global_news": fetch_global_news,
    "global_prtimes": fetch_global_prtimes,
    # 상시 인기·베스트셀러 트랙 (2026-12-12 추가)
    "bestseller_shop": fetch_bestseller,
}

# 영역(도메인)별 소스 묶음 — --domains 로 고를 수 있다.
DOMAIN_SOURCES = {
    "sale": ["naver_news", "google_news", "x", "naver_shopping",
             "naver_shopping_store", "google_news_store", "naver_news_store"],
    "popup": ["popup_news", "popup_popply", "popup_popga"],
    "fandom": ["fandom_x"],
    "global": ["global_sanrio", "global_news", "global_prtimes"],
    "bestseller": ["bestseller_shop"],
}

# 판매처 보완 소스(쿼리 단위로 상한을 이미 걸었음)
STORE_SOURCES = ("naver_shopping_store", "google_news_store", "naver_news_store")


def run(args):
    started_at = now()
    # 매 회차 시작: 기각(드랍) 로그를 먼저 읽어 이번 회차 소재·컨셉에서 제외한다(0-11).
    reject_log = load_rejected_log()
    if not getattr(args, "quiet", False):
        print(reject_log_banner(reject_log))
    base = date.fromisoformat(args.date) if args.date else started_at.date()
    ctx = {"base_date": base, "timeout": args.timeout, "popup_scan": getattr(args, "popup_scan", 40)}

    domains = [d.strip() for d in (getattr(args, "domains", "") or "").split(",") if d.strip()]
    weights = load_ga4_weights(getattr(args, "ga4_weights", None))
    if not domains:
        domains = list(CONTENT_TYPES)
    if "auto" in domains:
        # --domains auto: GA4 클릭·전환 비중이 큰 영역부터(최소 상위 3개 + sale)
        auto_domains = domains_from_weights(weights)
        domains = [d for d in domains if d != "auto"] + auto_domains
        seen_domains, unique = set(), []
        for d in domains:
            if d not in seen_domains:
                seen_domains.add(d)
                unique.append(d)
        domains = unique
    unknown = [d for d in domains if d not in DOMAIN_SOURCES]
    if unknown:
        print("[!] 알 수 없는 영역: %s (sale,popup,fandom,global,bestseller)" % ",".join(unknown), file=sys.stderr)
        domains = [d for d in domains if d in DOMAIN_SOURCES]

    sources = [s.strip() for s in (args.sources or "").split(",") if s.strip()]
    if not sources:
        sources = []
        for domain in domains:
            sources += DOMAIN_SOURCES.get(domain, [])
        if "sale" in domains:
            # 판매처 보완 경로(차단된 판매처를 공개 검색으로 보완 수집)
            if args.no_store_search:
                sources = [s for s in sources if s not in STORE_SOURCES]
            if not args.no_retail:
                sources.append("retail")

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    data_items = data.get("items", [])
    existing_count = len(data_items)
    ids, links, titles = build_dedupe_index(data_items)

    status_log = []
    raw_all = []

    for source in sources:
        if source == "retail":
            probes = probe_retail(ctx, args.limit)
            for probe in probes:
                status_log.append({
                    "source": probe["source"],
                    "label": probe["label"],
                    "state": probe["state"],
                    "http_status": probe["http_status"],
                    "raw_count": 0,
                    "new_count": 0,
                    "note": probe["note"],
                    "endpoint": probe["endpoint"],
                    "elapsed_ms": probe["elapsed_ms"],
                })
            continue

        fetcher = FETCHERS.get(source)
        if fetcher is None:
            status_log.append({"source": source, "label": source, "state": "skipped",
                               "http_status": None, "raw_count": 0, "new_count": 0,
                               "note": "알 수 없는 소스 이름"})
            continue

        began = time.time()
        try:
            result = fetcher(ctx, args.limit)
        except Exception as exc:  # noqa: BLE001 - 한 소스 실패가 전체를 막지 않게
            status_log.append({
                "source": source, "label": source, "state": "error",
                "http_status": None, "raw_count": 0, "new_count": 0,
                "note": "%s: %s" % (type(exc).__name__, exc),
                "elapsed_ms": int((time.time() - began) * 1000),
            })
            continue

        raw_items = result.get("raw_items") or []
        state = result.get("force_state") or "ok"
        note = result.get("error") or ""
        q_total, q_failed = result.get("queries_total"), result.get("queries_failed") or 0
        if q_total and q_failed:
            note = ("쿼리 %d/%d 실패" % (q_failed, q_total)) + ((" · " + note) if note else "")
        if result.get("http_status") in (403, 401):
            state = "blocked"
        elif result.get("force_state"):
            state = result["force_state"]
        elif q_total and q_failed >= q_total and not raw_items:
            state = "error"
        elif result.get("http_status") in (0, None) and not raw_items:
            state = "network_fail" if result.get("http_status") == 0 else "empty"
            if source == "x":
                state = "error" if result.get("error") else "empty"
        elif not raw_items:
            state = "empty"
        status_log.append({
            "source": source,
            "label": result.get("label", source),
            "state": state,
            "http_status": result.get("http_status"),
            "raw_count": len(raw_items),
            "new_count": 0,
            "note": note,
            "queries": ("%d/%d" % (q_total - q_failed, q_total)) if q_total else None,
            "endpoint": result.get("endpoint"),
            "elapsed_ms": result.get("elapsed_ms") or int((time.time() - began) * 1000),
        })
        # 기존 소스는 종전과 같은 상한(limit×3)을 유지해 결과가 갑자기 늘지 않게 한다.
        # 판매처 보완 소스는 쿼리 단위 상한을 이미 걸었으므로 그대로 통과시킨다
        # (여기서 또 자르면 뒤쪽 판매처 쿼리인 CU·GS25·KREAM 결과가 통째로 날아간다).
        if source in STORE_SOURCES:
            selected = raw_items
        else:
            selected = raw_items[: max(args.limit * 3, args.limit)]
        for raw in selected:
            raw["_source"] = source
            raw_all.append(raw)

    # 후보 변환 + 중복 제거
    #  → 중복이 겹칠 때 '출시일이 파싱되는 후보'가 살아남도록 먼저 그쪽을 통과시킨다.
    converted = []
    duplicates, offtopic = {}, 0
    for raw in raw_all:
        source = raw.get("_source", "?")
        try:
            cand, reason = to_candidate(raw, source, ctx)
        except Exception:  # noqa: BLE001
            offtopic += 1
            continue
        if cand is None:
            offtopic += 1
            continue
        cand["source"] = source
        cand["ga4_bonus"] = ga4_bonus(cand, weights)
        converted.append(cand)

    converted.sort(key=lambda c: (c.get("release_date") is None, not c.get("store"), -c["score"]))

    candidates, seen_links, seen_titles = [], set(), set()
    # 중복으로 밀린 후보가 판매처 정보를 갖고 있으면, 이미 채택된 같은 기사에 판매처만 보탠다.
    # (일반 뉴스 쿼리가 먼저 집은 기사를 판매처 쿼리 결과가 보강하는 경우)
    kept_by_link, kept_by_title = {}, {}
    for cand in converted:
        if args.keep_duplicates:
            candidates.append(cand)
            continue
        dup = is_duplicate(cand, ids, links, titles, seen_links, seen_titles)
        if dup:
            if cand.get("store"):
                owner = find_owner(cand, kept_by_link, kept_by_title, candidates)
                if owner is not None and not owner.get("store"):
                    owner["store"] = cand["store"]
                    owner["store_basis"] = cand["store_basis"]
                    owner["store_hint"] = owner.get("store_hint") or cand.get("store_hint", "")
                    if cand.get("store_basis") == "mall":
                        owner["mall"] = cand.get("mall") or owner.get("mall", "")
            duplicates[dup] = duplicates.get(dup, 0) + 1
            continue
        lkey = link_key(cand.get("link", ""), cand.get("source_kind", ""))
        seen_links.add(lkey)
        seen_titles.add(norm_text(cand["title"]))
        if lkey:
            kept_by_link.setdefault(lkey, cand)
        kept_by_title.setdefault(norm_text(cand["title"]), cand)
        candidates.append(cand)

    # 단계(D-Day → D-N → D+N → 미분류) 우선, 같은 단계 안에서는 점수 내림차순·최신 보도 순
    # GA4 가중치가 있으면 '점수 + GA4 가산점'으로 정렬한다(수집 우선순위·콘텐츠 비중 조정).
    candidates.sort(key=lambda c: (PHASE_ORDER.get(c["phase"], 9),
                                   -(c["score"] + (c.get("ga4_bonus") or 0)),
                                   c.get("published") or "", c.get("release_date") or ""))

    if args.check_links and candidates:
        verify_links(candidates, ctx)

    # 소스별 신규 건수 집계
    per_source_new = {}
    for cand in candidates:
        per_source_new[cand["source"]] = per_source_new.get(cand["source"], 0) + 1
    for entry in status_log:
        entry["new_count"] = per_source_new.get(entry["source"], 0)

    by_phase = {"D-N": 0, "D-Day": 0, "D+N": 0, "unknown": 0}
    for cand in candidates:
        by_phase[cand["phase"]] = by_phase.get(cand["phase"], 0) + 1

    # 영역(content_type)별 후보 건수 — 세일/팝업/팬덤/글로벌/베스트 수집이 실제로 돌았는지 보는 값
    by_content_type = {}
    for cand in candidates:
        key = cand.get("content_type") or "sale"
        by_content_type[key] = by_content_type.get(key, 0) + 1

    # 매니챗 키워드별 후보 건수 (#1) — 편성 전에 어떤 키워드가 두꺼운지 본다
    by_dm_keyword = {}
    for cand in candidates:
        key = cand.get("dm_keyword") or dm_keyword_for(cand.get("content_type"))
        by_dm_keyword[key] = by_dm_keyword.get(key, 0) + 1

    # 상품 역할(미끼/수익/차별화)·시즌 테마별 후보 건수 (2026-12-12 확정 영구 규칙)
    by_role = {}
    for cand in candidates:
        key = cand.get("role") or role_for(cand.get("content_type"), cand.get("title"),
                                           cand.get("subtitle"), cand.get("store"),
                                           cand.get("source_kind") or "")
        by_role[key] = by_role.get(key, 0) + 1
    by_season_theme = {}
    for cand in candidates:
        for theme in cand.get("season_themes") or []:
            by_season_theme[theme] = by_season_theme.get(theme, 0) + 1
    # 큐레이션 테마(사용 상황 묶음)별 후보 건수 — 판매처 묶음 대신 이 축으로 편성한다
    by_curation_theme = {}
    for cand in candidates:
        for theme in cand.get("curation_themes") or []:
            by_curation_theme[theme] = by_curation_theme.get(theme, 0) + 1

    # 판매처별 신규 후보 건수(브리핑·비교용)
    by_store = {}
    for cand in candidates:
        key = cand.get("store") or "미확인"
        by_store[key] = by_store.get(key, 0) + 1
    by_store = dict(sorted(by_store.items(), key=lambda kv: -kv[1]))

    # 판매처 쿼리(store_hint)별 원본 수집 건수 — 태깅 전 단계라, 기사 제목에 판매처명이 없어
    # 판매처가 비워진 건도 여기에는 포함된다(검수자가 '이 판매처 쿼리가 살아 있는지'를 본다).
    by_store_hint = {}
    for raw in raw_all:
        hint = raw.get("store_hint") or ""
        if not hint:
            continue
        by_store_hint[hint] = by_store_hint.get(hint, 0) + 1
    by_store_hint = dict(sorted(by_store_hint.items(), key=lambda kv: -kv[1]))

    COLLECTED_DIR.mkdir(parents=True, exist_ok=True)
    collected = {
        "date": base.isoformat(),
        "generated_at": started_at.strftime("%Y-%m-%d %H:%M:%S"),
        "generator": "collect_news.py",
        "queries": {
            "naver_news": NAVER_NEWS_QUERIES,
            "google_news": GOOGLE_NEWS_QUERIES,
            "x": [X_QUERY],
            "naver_shopping": SHOPPING_QUERIES,
            "naver_shopping_store": {hint: qs for hint, qs in STORE_SHOPPING},
            "google_news_store": ["%s %s" % (g, w) for _h, g, w, _n in STORE_NEWS],
            "naver_news_store": [n for _h, _g, _w, n in STORE_NEWS if n],
            "popup_news": POPUP_NEWS_QUERIES,
            "popup_popply": "sitemap 최신 %d건 스캔" % ctx["popup_scan"],
            "fandom_x": [FANDOM_X_QUERY],
            "global_sanrio": [SANRIO_NEWS_URL],
            "global_news": GLOBAL_NEWS_QUERIES,
            "global_prtimes": [PRTIMES_RSS_URL],
            "bestseller_shop": {group: qs for group, qs in BESTSELLER_QUERIES.items()},
            "season": season_queries(base),
        },
        "domains": domains,
        "season_themes": active_season_themes(base),
        "ga4": ({"period": weights.get("period"), "source": weights.get("source"),
                 "content_type": weights.get("content_type"),
                 "keywords": weights.get("keywords"),
                 "path": weights.get("path")} if weights else None),
        "existing_items": existing_count,
        "counts": {
            "raw": len(raw_all),
            "kept": len(candidates),
            "duplicates": sum(duplicates.values()),
            "duplicate_breakdown": duplicates,
            "offtopic": offtopic,
            "by_phase": by_phase,
            "by_content_type": by_content_type,
            "by_dm_keyword": by_dm_keyword,
            "by_role": by_role,
            "by_season_theme": by_season_theme,
            "by_curation_theme": by_curation_theme,
            "by_store": by_store,
            "by_store_hint": by_store_hint,
        },
        "status_log": status_log,
        "candidates": candidates,
    }
    # 아카이브 후보(확정 스키마) — 이번 회차 발견분을 daily/YYYY-MM-DD-archive-candidates.json 에 먼저 쌓는다.
    #  본체 archive.json 은 건드리지 않는다(동시 푸시 충돌 방지 · 병합은 --archive-plan --archive-merge).
    archive_rows = archive_candidates(candidates)
    by_archive_category = {}
    for row in archive_rows:
        by_archive_category[row["category"]] = by_archive_category.get(row["category"], 0) + 1
    collected["counts"]["by_archive_category"] = by_archive_category
    archive_file = (write_archive_candidates(archive_rows, base, "collect_news.py run")
                    if archive_rows else None)
    collected["archive"] = {
        "schema_version": ARCHIVE_SCHEMA_VERSION,
        "schema_status": ARCHIVE_SCHEMA_STATUS,
        "candidates": len(archive_rows),
        "ready": sum(1 for row in archive_rows if row.get("ready")),
        "file": (str(archive_file.relative_to(HERE)) if archive_file else None),
    }
    collected_path = COLLECTED_DIR / ("%s.json" % base.isoformat())
    collected_path.write_text(json.dumps(collected, ensure_ascii=False, indent=2), encoding="utf-8")

    applied_items = []
    build_result = None
    if args.apply or args.daily:
        if args.apply:
            applied_items, build_result, merge_error = merge_into_data(
                collected, data, base, args.max_apply)
            if merge_error:
                print("[!] 병합 중단: %s" % merge_error, file=sys.stderr)
            if applied_items:
                # #2: 새로 병합된 항목 중 image 가 빈 것만 바로 보완한다(기존 이미지는 보존).
                try:
                    fill = fill_missing_images(data, base,
                                               only_ids=[it.get("id") for it in applied_items])
                    build_result["images_filled"] = fill["filled"]
                    build_result["images_failed"] = fill["failed"]
                except Exception as exc:  # noqa: BLE001
                    print("[!] 이미지 보완 생략: %s" % exc, file=sys.stderr)
        daily_text = render_daily(base, collected, applied_items,
                                  weekly=(True if getattr(args, "weekly", False) else None))
        DAILY_DIR.mkdir(parents=True, exist_ok=True)
        daily_path = DAILY_DIR / ("%s.md" % base.isoformat())
        daily_path.write_text(daily_text, encoding="utf-8")
    else:
        daily_path = None

    if not args.quiet:
        print_summary(collected, collected_path, applied_items, build_result,
                      daily_path if (args.apply or args.daily) else None)

    if not raw_all and all(e["state"] not in ("ok",) for e in status_log if e["source"] in FETCHERS):
        return 2
    return 0


def merge_eligible(cand):
    """자동 병합 최소 기준: (a) 보도 기사 + 제목에 캐릭터·브랜드 + 신상/발매 신호
    또는 (b) bestseller 트랙의 마켓 상품 + 실측 인기 근거(노출 순위·리뷰 수).

    본문에만 스치듯 언급된 유통·연예 기사가 허브에 들어가지 않게 한다.
    (후보 큐에는 남기고, 사람이 보고 --apply 하거나 직접 추가한다)
    """
    content_type = cand.get("content_type") or "sale"
    title = (cand.get("title") or "").lower()
    # (c) 인스타 신호 — 신상·판매처·가격·이미지·원문 링크가 모두 확인된 상품(2026-12-13)
    if content_type in ("sale", "bestseller") and ig_merge_eligible(cand):
        return any(term.lower() in title for term in CORE_TERMS)
    if content_type == "bestseller":
        if cand.get("source_kind") != "price":
            return False
        if not any(t.lower() in title for t in STRONG_CORE_TERMS):
            return False
        pop = cand.get("popularity") or {}
        return bool(cand.get("link")) and bool(pop.get("review_count") or pop.get("rank"))
    if cand.get("source_kind") != "news":
        return False
    if content_type != "sale":
        return False
    if not any(t.lower() in title for t in CORE_TERMS):
        return False
    if not any(s in title for s in STRONG_SIGNALS):
        return False
    return bool(cand.get("link"))


def merge_into_data(collected, data, base, max_apply, allow_existing_problems=False):
    """수집 후보 중 '보도 기사(source_kind=news)'만 허브 항목으로 병합한다.

    - X 게시물(social)·마켓 상품(price)은 후보 큐에만 남기고 자동 병합하지 않는다.
      (단, 인스타 신호 상품은 ig_merge_eligible() 을 통과하면 예외 — 2026-12-13)
    - 병합 항목은 need_review=true / verified=false 로 표시된다.
    - allow_existing_problems=True 이면 **기존 항목의 검증 문제(card_slides 누락 등)** 는 병합을 막지 않고,
      이번에 들어가는 **신규 항목의 문제만** 막는다(인스타 상품 등록 경로 전용).
    """
    new_items = []
    skipped = {"social": 0, "price": 0, "not_product": 0, "same_store": 0}
    used_stores = set()
    for cand in collected["candidates"]:
        if len(new_items) >= max_apply:
            break
        kind = cand.get("source_kind")
        content_type = cand.get("content_type") or "sale"
        if kind in ("social", "price") and not merge_eligible(cand):
            skipped[kind] = skipped[kind] + 1
            continue
        if not merge_eligible(cand):
            skipped["not_product"] = skipped["not_product"] + 1
            continue
        store = cand.get("store") or ""
        if store and store in used_stores and content_type != "bestseller":
            # 같은 판매처의 같은 보도 묶음은 대표 1건만 올린다(기사만 다른 중복 방지)
            # bestseller 는 같은 몰의 다른 상품도 각각 의미가 있으므로 막지 않는다.
            skipped["same_store"] = skipped["same_store"] + 1
            continue
        try:
            item = to_hub_item(cand, base)
        except Exception:  # noqa: BLE001
            continue
        if store:
            used_stores.add(store)
        new_items.append(item)

    if not new_items:
        return [], None, None

    # 사람이 넣은 값(제휴 직링크·이미지·가격표)은 같은 id 가 다시 들어와도 보존한다.
    preserved = preserve_item_fields(new_items, data["items"])

    existing_ids = {item.get("id") for item in data["items"]}
    for item in new_items:
        while item["id"] in existing_ids:
            item["id"] = item["id"] + "x"
        existing_ids.add(item["id"])

    before = len(data["items"])
    candidate_data = dict(data)
    candidate_data["items"] = new_items + data["items"]
    candidate_data["updated"] = base.isoformat()
    preserved += guard_existing_items(candidate_data["items"], data["items"])
    problems = validate_data(candidate_data)
    existing_problems = 0
    if problems and allow_existing_problems:
        blocking = []
        for problem in problems:
            match = re.search(r"items\[(\d+)\]", problem)
            if match and int(match.group(1)) >= len(new_items):
                existing_problems += 1
                continue
            blocking.append(problem)
        problems = blocking
    if problems:
        return [], None, "; ".join(problems[:5])

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP_DIR / ("data-%s.json" % now().strftime("%Y%m%d-%H%M%S"))
    shutil.copy2(DATA_PATH, backup_path)

    DATA_PATH.write_text(json.dumps(candidate_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    inline_changed = sync_inline_fallback(candidate_data)

    build_result = {"ok": False, "stdout": "", "stderr": ""}
    try:
        proc = subprocess.run([sys.executable, str(BUILD_PY)], cwd=str(HERE),
                              capture_output=True, text=True, timeout=120, check=False)
        build_result = {"ok": proc.returncode == 0,
                        "stdout": (proc.stdout or "").strip(),
                        "stderr": (proc.stderr or "").strip()}
    except Exception as exc:  # noqa: BLE001
        build_result = {"ok": False, "stdout": "", "stderr": "%s: %s" % (type(exc).__name__, exc)}

    data["items"] = candidate_data["items"]
    data["updated"] = candidate_data["updated"]
    build_result["before"] = before
    build_result["added"] = len(new_items)
    build_result["backup"] = str(backup_path.relative_to(HERE))
    build_result["skipped"] = skipped
    build_result["preserved"] = preserved
    # 등록 품질 게이트 리포트(병합분만) — 미달 항목은 홈 상단에서 내린다.
    build_result["gate"] = {
        "pass": [it["id"] for it in new_items if (it.get("quality_gate") or {}).get("ok")],
        "fail": [it["id"] for it in new_items if not (it.get("quality_gate") or {}).get("ok")],
    }
    build_result["inline"] = inline_changed
    build_result["existing_problems"] = existing_problems
    return new_items, build_result, None


def print_summary(collected, collected_path, applied_items, build_result, daily_path):
    print("=" * 78)
    print("헬로키티 신상 수집 · %s" % collected["date"])
    print("=" * 78)
    print("%-16s %-8s %-6s %-5s %-5s %s" % ("소스", "상태", "HTTP", "수집", "신규", "비고"))
    print("-" * 78)
    for entry in collected["status_log"]:
        print("%-16s %-8s %-6s %-5s %-5s %s" % (
            entry.get("label", entry["source"])[:16],
            entry.get("state", "ok"),
            entry.get("http_status") if entry.get("http_status") is not None else "-",
            entry.get("raw_count", 0),
            entry.get("new_count", 0),
            (entry.get("note") or "")[:60],
        ))
    counts = collected["counts"]
    print("-" * 78)
    print("원본 %d건 → 중복 %d건 제외, 무관 %d건 제외 → 후보 %d건" % (
        counts["raw"], counts["duplicates"], counts["offtopic"], counts["kept"]))
    print("단계: D-N %d · D-Day %d · D+N %d · 미분류 %d" % (
        counts["by_phase"].get("D-N", 0), counts["by_phase"].get("D-Day", 0),
        counts["by_phase"].get("D+N", 0), counts["by_phase"].get("unknown", 0)))
    ct_counts = counts.get("by_content_type") or {}
    if ct_counts:
        print("영역: " + " · ".join("%s %d" % (k, v) for k, v in ct_counts.items()))
    kw_counts = counts.get("by_dm_keyword") or {}
    if kw_counts:
        print("매니챗 키워드: " + " · ".join("[%s] %d" % (k, v) for k, v in kw_counts.items()))
    role_counts = counts.get("by_role") or {}
    if role_counts:
        ordered = sorted(role_counts.items(),
                         key=lambda kv: PRODUCT_ROLE_ORDER.index(kv[0]) if kv[0] in PRODUCT_ROLE_ORDER else 9)
        print("상품 역할: " + " · ".join("%s(%s) %d" % (role_label(k) or k, k, v) for k, v in ordered))
    theme_counts = counts.get("by_season_theme") or {}
    season_themes = collected.get("season_themes") or []
    if theme_counts:
        print("시즌 테마: " + " · ".join("%s %d" % (k, v) for k, v in theme_counts.items()))
    elif season_themes:
        print("시즌 테마: " + " · ".join(season_themes) + " (후보 없음)")
    curation_counts = counts.get("by_curation_theme") or {}
    if curation_counts:
        ordered_curation = sorted(curation_counts.items(),
                                  key=lambda kv: CURATION_THEME_ORDER.index(kv[0])
                                  if kv[0] in CURATION_THEME_ORDER else 99)
        print("큐레이션 테마: " + " · ".join("%s %d" % (k, v) for k, v in ordered_curation))
        print("  → 편성은 판매처가 아니라 이 테마로 묶는다(판매처 묶음 제목 금지) — `--curation-plan` 로 점검")
    bundle_hits = [c for c in collected.get("candidates") or []
                   if seller_bundle_issue(c.get("title") or "")]
    if bundle_hits:
        print("[!] 판매처 묶음 제목 %d건 — 테마 기준으로 다시 묶는다: %s%s" % (
            len(bundle_hits), ", ".join((c.get("title") or "")[:24] for c in bundle_hits[:3]),
            " …" if len(bundle_hits) > 3 else ""))
    archive = collected.get("archive") or {}
    archive_counts = counts.get("by_archive_category") or {}
    if archive:
        print("아카이브 후보: %d건 (준비 %d건%s) — %s" % (
            archive.get("candidates", 0), archive.get("ready", 0),
            (", " + " · ".join("%s %d" % (k, v) for k, v in archive_counts.items())) if archive_counts else "",
            archive.get("file") or "파일 없음"))
    ga4 = collected.get("ga4")
    if ga4:
        print("GA4 가중치: %s (%s) · %s" % (
            ga4.get("period") or "-", ga4.get("source") or "-",
            ", ".join("%s %s" % (k, v) for k, v in (ga4.get("content_type") or {}).items())))
    elif collected.get("domains"):
        print("GA4 가중치: 없음(ga4-weights.json 미제공) · 기존 점수 순서" )
    store_counts = counts.get("by_store") or {}
    if store_counts:
        print("판매처: " + " · ".join("%s %d" % (k, v) for k, v in store_counts.items()))
    hint_counts = counts.get("by_store_hint") or {}
    if hint_counts:
        print("판매처 쿼리 수집: " + " · ".join("%s %d" % (k, v) for k, v in hint_counts.items()))
    print("후보 큐: %s" % collected_path.relative_to(HERE))
    if applied_items:
        print("병합: %d건 → data.json (need_review=true)" % len(applied_items))
    if build_result:
        state = "성공" if build_result.get("ok") else "실패"
        print("build.py: %s · %d건 → %d건 · 백업 %s" % (
            state, build_result.get("before", 0),
            build_result.get("before", 0) + build_result.get("added", 0),
            build_result.get("backup", "-")))
        skipped = build_result.get("skipped") or {}
        if any(skipped.values()):
            print("  자동 병합 제외: X게시물 %d · 마켓상품 %d · 상품성 판단보류 %d · 같은 판매처 중복 %d" % (
                skipped.get("social", 0), skipped.get("price", 0),
                skipped.get("not_product", 0), skipped.get("same_store", 0)))
        if build_result.get("preserved"):
            print("  보존한 사람 입력값: %d항목 (affiliate_links·image·price_table)" % build_result["preserved"])
        gate = build_result.get("gate") or {}
        if gate:
            fails = gate.get("fail") or []
            print("  등록 품질 게이트: 통과 %d건 · 미달 %d건%s" % (
                len(gate.get("pass") or []), len(fails),
                (" (" + ", ".join(fails[:6]) + ")") if fails else ""))
            if fails:
                print("  → 미달 항목은 홈 상단에서 내리고 사진·가격·판매처를 보완해 올린다(품질 게이트 규칙)")
        filled = build_result.get("images_filled")
        if filled:
            print("  이미지 보완: %d건 (%s)" % (len(filled), ", ".join(e["id"] for e in filled[:6])))
        failed_images = build_result.get("images_failed") or []
        if failed_images:
            print("  이미지 보류: %d건" % len(failed_images))
        if build_result.get("inline"):
            print("  인라인 폴백 갱신: %s" % ", ".join(build_result["inline"]))
        if not build_result.get("ok"):
            print("  [stderr] %s" % (build_result.get("stderr") or "")[:300])
    if daily_path:
        print("daily 초안: %s" % daily_path.relative_to(HERE))
    print("=" * 78)


# ---------------------------------------------------------------------------
# 기각(드랍) 학습 로그 — rejected_log.json (2026-12-13 확정)
# ---------------------------------------------------------------------------
#  - 발행 대기실·사용자가 기각(드랍)한 콘텐츠는 즉시 내리고, 여기에 누적한다.
#  - 매 회차 생성(collect_news.py · render_cards.py · render_reels.py)은 시작할 때 이 파일을 먼저 읽어
#    기각된 항목 ID · 컨셉(topic/angle) · 피해야 할 패턴(금지 키워드·톤)을 자동으로 제외한다.
#  - 파일이 없거나 깨져 있으면 빈 스키마로 안전하게 초기화한다(생성은 계속된다).
REJECT_LOG_FILE = "rejected_log.json"
REJECT_LOG_VERSION = 1
REJECT_REASON_CODES = {
    "wrong_price": "가격 오류",
    "wrong_date": "날짜·일정 오류",
    "wrong_store": "판매처 오류",
    "off_topic": "주제·연관성 낮음",
    "weak_info": "실전 정보 부족",
    "teaser": "티저 퍼널·정보 쪼개기",
    "ai_tone": "AI 말투·감성 멘트",
    "bad_image": "이미지 불일치·부실",
    "seller_bundle": "판매처 묶음",
    "repetitive": "다른 편과 복붙",
    "low_save": "저장할 이유 없음",
    "other": "기타",
}
REJECT_KINDS = ("content", "product", "concept")
REJECT_PATTERN_MIN = 2


def reject_log_path(path=None) -> pathlib.Path:
    """기각 로그 경로 — 명시값 > 환경변수 HK_REJECT_LOG > 저장소 기본 경로."""
    if path:
        return pathlib.Path(path)
    env = (os.environ.get("HK_REJECT_LOG") or "").strip()
    if env:
        return pathlib.Path(env)
    return HERE / REJECT_LOG_FILE


def empty_reject_log() -> dict:
    return {"version": REJECT_LOG_VERSION, "updated": "", "entries": []}


def load_rejected_log(path=None) -> dict:
    """기각 로그를 읽는다. 파일이 없거나 깨졌으면 빈 스키마를 돌려준다(예외 없음)."""
    target = reject_log_path(path)
    try:
        if not target.exists():
            return empty_reject_log()
        data = json.loads(target.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 - 로그가 깨져도 생성은 계속한다
        return empty_reject_log()
    if isinstance(data, list):
        data = {"version": REJECT_LOG_VERSION, "entries": data}
    if not isinstance(data, dict):
        return empty_reject_log()
    entries = [row for row in (data.get("entries") or []) if isinstance(row, dict)]
    return {"version": int(data.get("version") or REJECT_LOG_VERSION),
            "updated": str(data.get("updated") or ""), "entries": entries}


def save_rejected_log(log, path=None) -> pathlib.Path:
    """기각 로그를 정규화해 저장한다(스키마 고정 · 사람이 읽을 수 있는 JSON)."""
    target = reject_log_path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": int((log or {}).get("version") or REJECT_LOG_VERSION),
               "updated": str((log or {}).get("updated") or ""),
               "entries": [row for row in ((log or {}).get("entries") or []) if isinstance(row, dict)]}
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return target


def reject_reason_code(reason: str, code: str = "") -> str:
    """기각 사유 코드 — 명시값이 유효하면 그대로, 아니면 사유 문장에서 추정한다."""
    code = (code or "").strip()
    if code in REJECT_REASON_CODES:
        return code
    text = reason or ""
    for key, label in REJECT_REASON_CODES.items():
        if label and label in text:
            return key
    return "other"


def reject_patterns(value) -> list:
    """피해야 할 패턴 목록 — 쉼표·줄바꿈·가운뎃점으로 나누고 2자 미만은 버린다."""
    if isinstance(value, (list, tuple)):
        raw = [str(v or "") for v in value]
    else:
        raw = re.split(r"[,，\n·|]+", str(value or ""))
    out = []
    for item in raw:
        text = item.strip().strip('"\'')
        if len(text) >= REJECT_PATTERN_MIN and text not in out:
            out.append(text)
    return out


def make_rejection(entry_id: str, reason: str, patterns=None, date_value: str = "",
                   kind: str = "content", topic: str = "", angle: str = "",
                   code: str = "", source: str = "cli", note: str = "") -> dict:
    """기각 로그 1건 — 항목 ID · 날짜 · 사유 · 피해야 할 패턴(+종류·컨셉)."""
    return {
        "id": str(entry_id or "").strip(),
        "kind": kind if kind in REJECT_KINDS else "content",
        "date": (date_value or "").strip() or now().date().isoformat(),
        "reason": str(reason or "").strip() or "사유 미기재",
        "reason_code": reject_reason_code(reason, code),
        "patterns": reject_patterns(patterns),
        "topic": str(topic or "").strip(),
        "angle": str(angle or "").strip(),
        "source": str(source or "cli").strip() or "cli",
        "note": str(note or "").strip(),
    }


def record_rejection(entry_id: str, reason: str, patterns=None, date_value: str = "",
                     kind: str = "content", topic: str = "", angle: str = "",
                     code: str = "", source: str = "cli", note: str = "",
                     path=None):
    """기각 1건을 로그에 누적한다(같은 id·날짜·사유는 중복 저장하지 않는다)."""
    log = load_rejected_log(path)
    entry = make_rejection(entry_id, reason, patterns, date_value, kind, topic, angle,
                           code, source, note)
    if not entry["id"]:
        raise ValueError("기각할 항목 ID 가 필요합니다")
    key = (entry["id"], entry["date"], entry["reason"])
    exists = any((e.get("id"), e.get("date"), e.get("reason")) == key for e in log["entries"])
    if not exists:
        log["entries"].append(entry)
    log["updated"] = entry["date"]
    target = save_rejected_log(log, path)
    return entry, target, exists


def rejected_ids(log=None) -> set:
    log = log or load_rejected_log()
    return {str(row.get("id") or "").strip() for row in log.get("entries") or []
            if str(row.get("id") or "").strip()}


def rejected_avoid_patterns(log=None) -> list:
    log = log or load_rejected_log()
    out = []
    for row in log.get("entries") or []:
        for pattern in row.get("patterns") or []:
            text = str(pattern or "").strip()
            if text and text not in out:
                out.append(text)
    return out


def rejected_concepts(log=None) -> list:
    """기각된 컨셉(topic/angle) 목록 — 같은 방향의 새 편을 만들지 않는다."""
    log = log or load_rejected_log()
    out = []
    for row in log.get("entries") or []:
        if (row.get("kind") or "content") != "concept":
            continue
        key = (row.get("topic") or "", row.get("angle") or "")
        if key != ("", "") and key not in out:
            out.append(key)
    return out


def _collect_strings(obj, out=None) -> list:
    """객체 안의 모든 문자열을 모은다(기각 패턴 대조용)."""
    out = out if out is not None else []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for value in obj.values():
            _collect_strings(value, out)
    elif isinstance(obj, (list, tuple)):
        for value in obj:
            _collect_strings(value, out)
    return out


def rejection_hits(obj, log=None, scope: str = "render") -> list:
    """기각 로그와 겹치는지 본다.

    - 항목 ID 일치(편·상품) → 차단
    - scope="pack" 이면 편이 참조한 SSOT 원본 ID 와 기각 컨셉(topic/angle)까지 본다
    - 피해야 할 패턴이 편의 문구(제목·훅·캡션·카드 문구)에 있으면 차단
    """
    log = log or load_rejected_log()
    obj = obj or {}
    if not log.get("entries"):
        return []
    piece_id = str(obj.get("id") or "").strip()
    ssot = obj.get("ssot") or {}
    source_ids = set()
    for key in ("data", "archive"):
        for value in ssot.get(key) or []:
            text = str(value or "").strip()
            if text:
                source_ids.add(text)
    blob = " ".join(_collect_strings(obj)).lower()
    hits = []
    for row in log.get("entries") or []:
        entry_id = str(row.get("id") or "").strip()
        reason = row.get("reason") or ""
        if entry_id and piece_id and entry_id == piece_id:
            hits.append({"kind": "id", "value": entry_id, "reason": reason, "entry": row})
            continue
        if scope == "pack" and entry_id and entry_id in source_ids:
            hits.append({"kind": "source_id", "value": entry_id, "reason": reason, "entry": row})
            continue
        if scope == "pack" and (row.get("kind") or "content") == "concept":
            topic = str(row.get("topic") or "").strip()
            angle = str(row.get("angle") or "").strip()
            if (topic and topic == (obj.get("topic") or "")) or \
                    (angle and angle == (obj.get("angle") or "")):
                hits.append({"kind": "concept", "value": "%s/%s" % (topic, angle),
                             "reason": reason, "entry": row})
                continue
        for pattern in row.get("patterns") or []:
            text = str(pattern or "").strip()
            if len(text) >= REJECT_PATTERN_MIN and text.lower() in blob:
                hits.append({"kind": "pattern", "value": text, "reason": reason, "entry": row})
                break
    # 같은 (kind, value) 중복 정리
    unique = []
    seen = set()
    for hit in hits:
        key = (hit["kind"], hit["value"])
        if key in seen:
            continue
        seen.add(key)
        unique.append(hit)
    return unique


def rejection_block(obj, log=None, scope: str = "render") -> dict:
    """차단 판정 + 사람이 읽는 사유 목록."""
    hits = rejection_hits(obj, log, scope)
    reasons = []
    for hit in hits:
        if hit["kind"] == "pattern":
            reasons.append("기각 패턴 '%s' 포함(%s)" % (hit["value"], hit["reason"] or "사유 미기재"))
        elif hit["kind"] == "concept":
            reasons.append("기각된 컨셉 %s(%s)" % (hit["value"], hit["reason"] or "사유 미기재"))
        elif hit["kind"] == "source_id":
            reasons.append("기각된 소재 %s(%s)" % (hit["value"], hit["reason"] or "사유 미기재"))
        else:
            reasons.append("기각된 항목 %s(%s)" % (hit["value"], hit["reason"] or "사유 미기재"))
    return {"blocked": bool(hits), "hits": hits, "reasons": reasons}


def reject_log_banner(log=None) -> str:
    """매 회차 시작에 남기는 사전 학습 한 줄."""
    log = log or load_rejected_log()
    entries = log.get("entries") or []
    patterns = rejected_avoid_patterns(log)
    return "기각 로그 학습: %d건 · 제외 패턴 %d개 · 경로 %s" % (
        len(entries), len(patterns), reject_log_path())


def cmd_reject_log(args):
    """--reject-log / --reject-list / --reject-remove: 기각 로그 기록·조회·해제."""
    path = args.reject_path
    log = load_rejected_log(path)
    if args.reject_list:
        print("=" * 78)
        print("기각 로그 · %s · %d건" % (reject_log_path(path), len(log["entries"])))
        print("-" * 78)
        if not log["entries"]:
            print("  (비어 있음 — 기각된 콘텐츠 없음)")
        for row in log["entries"]:
            print("  [%s] %s · %s · %s%s" % (
                row.get("kind") or "content", row.get("date") or "-", row.get("id") or "-",
                row.get("reason") or "-",
                (" · 패턴 " + ", ".join(row.get("patterns") or [])) if row.get("patterns") else ""))
        if rejected_avoid_patterns(log):
            print("  피해야 할 패턴: %s" % ", ".join(rejected_avoid_patterns(log)))
        print("=" * 78)
        return 0
    if args.reject_remove:
        before = len(log["entries"])
        log["entries"] = [row for row in log["entries"]
                          if str(row.get("id") or "") not in set(args.reject_remove)]
        log["updated"] = now().date().isoformat()
        save_rejected_log(log, path)
        print("기각 로그 해제: %d건 → %d건 (%s)" % (before, len(log["entries"]), reject_log_path(path)))
        return 0
    if not args.reject_log:
        print("[x] --reject-log <항목 ID> --reject-reason <사유> 가 필요합니다")
        return 2
    recorded = 0
    for entry_id in args.reject_log:
        entry, target, existed = record_rejection(
            entry_id, args.reject_reason or "", args.reject_pattern,
            date_value=args.reject_date, kind=args.reject_kind, topic=args.reject_topic,
            angle=args.reject_angle, code=args.reject_code,
            source=args.reject_source, note=args.reject_note, path=path)
        recorded += 0 if existed else 1
        print("%s %s · %s · %s" % ("이미 기록됨" if existed else "기각 기록", entry["id"],
                                    entry["reason"], ", ".join(entry["patterns"]) or "패턴 없음"))
        print("  저장: %s" % target)
    print("-" * 78)
    print("기각 학습 누적: %d건 새 기록 · 전체 %d건 · 제외 패턴 %d개" % (
        recorded, len(load_rejected_log(path)["entries"]),
        len(rejected_avoid_patterns(load_rejected_log(path)))))
    print("발행 대기실에서 내릴 때: python3 collect_news.py --reject-log <편 ID> --reject-reason \"<사유>\" --reject-pattern \"<피할 패턴>\"")
    return 0


# ---------------------------------------------------------------------------
# SSOT 다각도 변주 팩 (2026-12-13 확정) — 저장(Save) 중심 피벗
# ---------------------------------------------------------------------------
# 목표를 '사이트 유입'에서 **'인스타 릴스·게시물이 터지고 저장되는 것'**으로 옮긴다.
#  - 모든 편은 나중에 다시 꺼내 볼 실전 꿀정보(가격표·판매처·오픈 시간·대기 팁·비교표·재고 조회 순서)를
#    본편 안에 담는다(티저 퍼널 금지). 저장/공유가 1순위 CTA, 사이트·DM 키워드는 보조.
#  - 주제별로 각기 다른 컨셉·레이아웃·훅·정보 구성의 편을 넉넉히 만든다.
#      신상품·상품 판매(sale): 릴스 3 + 카드뉴스 2
#      밈·콜라보·팝업·테마관(fandom/collab/meme/new): 릴스 2 + 카드뉴스 2
#  - 값은 전부 `data.json`(상품·가격·판매처·실물 사진)과 `archive.json`(연대기·밈·콜라보 사건)에서만 뽑는다(SSOT·100% 팩트).
SSOT_PACK_VERSION = "2026-12-13"
SSOT_GOAL = ("사이트 유입보다 인스타 릴스·게시물이 터지고 저장(Save)되는 것을 1순위 목표로 둔다. "
             "모든 편은 다시 꺼내 볼 실전 꿀정보(가격표·판매처·오픈 시간·대기 팁·비교표·재고 조회 순서)를 "
             "본편 안에 담고, 저장·공유가 1순위 CTA, 사이트(todaykitty.kr)·DM 키워드는 보조 수단이다.")
SSOT_TOPIC_ORDER = ("sale", "popup", "fandom", "collab", "meme", "new")
SSOT_TOPIC_LABELS = {
    "sale": "신상품·상품 판매",
    "popup": "팝업·테마관",
    "fandom": "화제·팬덤",
    "collab": "콜라보·오픈런",
    "meme": "바이럴 밈",
    "new": "새 키티·신규 디자인",
}
SSOT_TOPIC_CONTENT_TYPE = {"sale": "sale", "popup": "popup", "fandom": "fandom",
                           "collab": "popup", "meme": "fandom", "new": "global"}
SSOT_TOPIC_NOUN = {"sale": ("신상", "종"), "popup": ("팝업", "곳"), "fandom": ("화제", "건"),
                   "collab": ("콜라보", "건"), "meme": ("밈", "건"), "new": ("새 키티", "건")}
SSOT_CATEGORY = {"sale": "신상", "popup": "팝업·전시", "fandom": "팬덤",
                 "collab": "팝업·전시", "meme": "팬덤", "new": "글로벌"}
SSOT_VOLUME = {topic: ({"reels": 3, "cards": 2} if topic == "sale" else {"reels": 2, "cards": 2})
               for topic in SSOT_TOPIC_ORDER}
SSOT_MIN_CARDS = 6
SSOT_ITEMS_PER_TOPIC = 4

# 릴스 연출 템플릿 (2026-12-13 확정 · 3가지 창의적 연출 믹스 1안)
#  같은 주제 안에서 릴스 편은 서로 다른 연출을 쓴다(복붙 금지) — render_reels.py --template 이 해석한다.
SSOT_REEL_TEMPLATES = ("split_compare", "dynamic_zoom", "fast_tempo")
SSOT_REEL_TEMPLATE_SPEC = {
    "split_compare": {"label": "분할 비교형", "cuts": "2.2~2.5초", "duration": "7~18초"},
    "dynamic_zoom": {"label": "다이내믹 줌인 쇼케이스", "cuts": "2.2~2.5초", "duration": "7~18초"},
    "fast_tempo": {"label": "빠른 템포 숏폼", "cuts": "0.8~1.2초", "duration": "6~10초"},
}
# 신상품(sale) 릴스 3편은 컨셉에 맞춰 세 가지를 하나씩 쓴다.
SSOT_ANGLE_REEL_TEMPLATES = {
    "sale": {"visual": "dynamic_zoom", "price": "split_compare", "guide": "fast_tempo"},
}
SSOT_REEL_TEMPLATE_RULE = ("주제별 릴스 편마다 서로 다른 연출 템플릿(분할 비교·다이내믹 줌·빠른 템포)을 "
                           "1편씩 배정한다 — 신상 3편 = 3종 전부, 테마 2편 = 서로 다른 2종. "
                           "컷 길이는 fast_tempo 만 0.8~1.2초(총 6~10초), 나머지는 2.2~2.5초(총 7~18초).")
TEASER_FUNNEL_TERMS = ("티저", "전체 중", "먼저 보여 준", "먼저 보여드린", "사이트에서 확인",
                       "나머지 전체", "일부만", "3건 먼저", "3개만 먼저")
SSOT_DISCLOSURE = ("본 게시물은 제휴(어필리에이트) 링크를 포함할 수 있으며, "
                    "이를 통한 구매 시 일정 수수료를 받을 수 있습니다.")
SSOT_CAPTION_INTROS = {
    "visual": "새로 나온 것부터 순서대로 담았어요",
    "price": "가격과 품번을 먼저 볼 수 있게 정리했어요",
    "guide": "어디서 사고 언제까지인지 한 줄씩 적었어요",
    "pricetable": "전 품목 가격과 판매처를 표로 묶었어요",
    "checklist": "사기 전에 확인할 것만 추려서 담았어요",
    "summary": "무엇이 열리고 어디서 하는지 정리했어요",
}


def ssot_reel_template_pick(topic: str, used, index: int = 0) -> str:
    """토픽·이미 쓴 템플릿을 보고 다음 연출을 고른다(같은 주제 안 중복 금지).

    주제별 시작점을 달리해 팩 안 여러 주제가 같은 순서로 반복되지 않게 한다.
    """
    start = SSOT_TOPIC_ORDER.index(topic) if topic in SSOT_TOPIC_ORDER else 0
    rotation = SSOT_REEL_TEMPLATES[start % len(SSOT_REEL_TEMPLATES):] + \
        SSOT_REEL_TEMPLATES[:start % len(SSOT_REEL_TEMPLATES)]
    for name in rotation:
        if name not in used:
            return name
    return rotation[index % len(rotation)]  # 템플릿 수보다 릴스가 많으면 순환


def assign_reel_templates(pieces) -> dict:
    """릴스 편에 연출 템플릿을 배정하고 편 JSON(`reel_template`)에 남긴다(결정적·재현 가능)."""
    by_topic = {}
    for piece in pieces or []:
        if not isinstance(piece, dict) or piece.get("format") != "reel":
            continue
        by_topic.setdefault(piece.get("topic") or "", []).append(piece)
    assigned = {}
    for topic, rows in by_topic.items():
        fixed = SSOT_ANGLE_REEL_TEMPLATES.get(topic) or {}
        used = set()
        for piece in rows:
            name = fixed.get(piece.get("angle") or "")
            if name in SSOT_REEL_TEMPLATES and name not in used:
                piece["reel_template"] = name
                used.add(name)
        for i, piece in enumerate(rows):
            if piece.get("reel_template") in SSOT_REEL_TEMPLATES:
                continue
            piece["reel_template"] = ssot_reel_template_pick(topic, used, i)
            used.add(piece["reel_template"])
        assigned[topic] = [piece.get("reel_template") for piece in rows]
    return assigned


def ssot_fill(text, n: int, unit: str, noun: str) -> str:
    return (str(text or "").replace("{n}", str(n)).replace("{unit}", unit)
            .replace("{noun}", noun))


def ssot_angles(topic: str) -> list:
    """주제별 다각도 변주 정의 — 편마다 목적·훅·레이아웃·정보 구성이 실제로 다르다."""
    topic = topic if topic in SSOT_TOPIC_LABELS else "sale"
    noun, unit = SSOT_TOPIC_NOUN[topic]
    head = ("%s {n}%s" % (noun, unit)) if topic == "new" else ("키티 %s {n}%s" % (noun, unit))
    if topic == "sale":
        return [
            {"key": "visual", "label": "신상 비주얼·핵심 요약", "format": "reel", "cuts": 4,
             "purpose": "새로 나온 것이 무엇인지 첫 화면에서 보여 준다",
             "save_reason": "새 신상 목록을 나중에 다시 보려고",
             "title": head, "cover_title": "새로 나온\n키티 신상",
             "subtitle": "가격·판매처·실물 사진을 한 번에",
             "badge": "신상", "pill": "신상", "keyword": "신상", "intent": "신상",
             "reel_hook": "새로 나온\n키티 {noun}", "reel_hook_sub": "",
             "order": "date", "practical_skip": [],
             "search_line": "{store} 키티 신상 {n}종"},
            {"key": "price", "label": "가격·옵션 한눈에", "format": "reel", "cuts": 4,
             "purpose": "얼마인지·품번이 뭔지 첫 화면에서 확인한다",
             "save_reason": "살 때 가격을 바로 확인하려고",
             "title": head + " 가격", "cover_title": "가격부터\n확인",
             "subtitle": "가격·품번·판매처를 첫 화면에",
             "badge": "가격", "pill": "가격", "keyword": "가격", "intent": "가격",
             "reel_hook": "가격부터\n확인하세요", "reel_hook_sub": "가격 · 품번 · 판매처",
             "order": "price", "practical_skip": [],
             "search_line": "{store} 키티 신상 {n}종 가격"},
            {"key": "guide", "label": "구매처·오픈런·마감 팁", "format": "reel", "cuts": 3,
             "purpose": "어디서·언제 사는지, 언제까지인지 알려 준다",
             "save_reason": "매장 가기 전에 확인하려고",
             "title": head + " 구매처", "cover_title": "어디서\n사는지",
             "subtitle": "판매처·일정·재고 확인 순서",
             "badge": "구매처", "pill": "구매처", "keyword": "구매처", "intent": "오픈런",
             "reel_hook": "어디서\n사는지", "reel_hook_sub": "판매처 · 일정 · 마감",
             "order": "viral", "practical_skip": ["price", "sku"],
             "search_line": "{store} 키티 신상 {n}종 구매처"},
            {"key": "pricetable", "label": "전 품목 가격·옵션 저장표", "format": "card",
             "purpose": "전 품목 가격·옵션을 표 한 장에 담는다",
             "save_reason": "장 볼 때 표만 꺼내 보려고",
             "title": head + " 가격표", "cover_title": "가격표\n한 장에",
             "subtitle": "{n}{unit} 가격·옵션을 표로", 
             "badge": "가격표", "pill": "저장표", "keyword": "가격표", "intent": "가격",
             "order": "price", "practical_skip": [],
             "search_line": "{store} 키티 신상 {n}종 가격표"},
            {"key": "checklist", "label": "구매 전 확인 체크리스트", "format": "card",
             "purpose": "사기 전에 확인할 것(가격·판매처·재고·일정)을 모은다",
             "save_reason": "매장·앱에서 하나씩 체크하려고",
             "title": head + " 사기 전 확인", "cover_title": "사기 전\n확인 4가지",
             "subtitle": "가격·판매처·재고·일정 체크",
             "badge": "체크", "pill": "체크", "keyword": "체크", "intent": "가격",
             "order": "date", "practical_skip": [],
             "search_line": "{store} 키티 신상 {n}종 사기 전 확인"},
        ]
    guide_suffix = {"popup": "일정·장소", "fandom": "원문", "collab": "일정·장소",
                    "meme": "원문", "new": "발매일"}[topic]
    summary_suffix = {"popup": "핵심"}.get(topic, "한눈에")
    check_suffix = {"popup": "확인 목록"}.get(topic, "저장 카드")
    checklist_title = {"popup": "키티 팝업 확인 목록"}.get(topic, head + " " + check_suffix)
    base_intent = "신상" if topic == "new" else ("팝업" if topic == "popup" else "화제")
    guide_intent = "발매일" if topic == "new" else ("오픈런" if topic in ("popup", "collab") else "화제")
    visual_hook = {"popup": "이번 주말\n키티 팝업", "fandom": "지금 키티\n화제",
                   "collab": "키티 콜라보\n{n}{unit}", "meme": "이번 주\n키티 밈",
                   "new": "새로 나온\n키티"}[topic]
    guide_hook = {"popup": "팝업 가기 전\n확인할 것", "fandom": "원문부터\n확인",
                  "collab": "콜라보\n일정·장소", "meme": "밈 원문\n어디서 봤나",
                  "new": "새 키티\n발매일부터"}[topic]
    return [
        {"key": "visual", "label": "현장·비주얼 요약", "format": "reel", "cuts": 4,
         "purpose": "무엇이 열렸고 어디서 하는지 첫 화면에서 보여 준다",
         "save_reason": "주말 동선·일정을 짜려고",
         "title": head, "cover_title": visual_hook,
         "subtitle": "장소·기간·혜택을 한 번에" if topic == "popup" else "원문·날짜·반응을 한 번에",
         "badge": noun, "pill": "요약", "keyword": noun.replace(" ", ""), "intent": base_intent,
         "reel_hook": visual_hook, "reel_hook_sub": "",
         "order": "date", "practical_skip": [],
         "search_line": {"popup": "키티 팝업 {n}곳", "fandom": "키티 화제 {n}건",
                           "collab": "키티 콜라보 {n}건", "meme": "키티 밈 {n}건",
                           "new": "새 키티 신상 {n}건"}[topic]}, 
        {"key": "guide", "label": "일정·장소·원문 저장", "format": "reel", "cuts": 3,
         "purpose": "가기 전에 확인할 일정·장소·원문을 짚어 준다",
         "save_reason": "방문 전에 일정·장소를 확인하려고",
         "title": head + " " + guide_suffix, "cover_title": guide_hook,
         "subtitle": "일정·장소·확인 순서",
         "badge": "일정", "pill": "일정", "keyword": noun.replace(" ", "") + "일정",
         "intent": guide_intent,
         "reel_hook": guide_hook, "reel_hook_sub": "일정 · 장소",
         "order": "place", "practical_skip": ["sku"],
         "search_line": {"popup": "키티 팝업 일정", "fandom": "키티 화제 원문",
                           "collab": "키티 콜라보 일정", "meme": "키티 밈 원문",
                           "new": "새 키티 발매일"}[topic]}, 
        {"key": "summary", "label": "핵심 요약 카드", "format": "card",
         "purpose": "무엇이·언제·어디서인지 카드 한 벌로 정리한다",
         "save_reason": "나중에 다시 꺼내 보려고",
         "title": head + " " + summary_suffix, "cover_title": head,
         "subtitle": "{noun} 소식의 핵심만",
         "badge": noun, "pill": "요약", "keyword": noun.replace(" ", "") + "요약",
         "intent": base_intent, "order": "date",
         "search_line": {"popup": "키티 팝업 {n}곳 핵심", "fandom": "키티 화제 {n}건 한눈에",
                           "collab": "키티 콜라보 {n}건 한눈에", "meme": "키티 밈 {n}건 한눈에",
                           "new": "새 키티 신상 소식"}[topic]}, 
        {"key": "checklist", "label": "방문·확인 체크리스트", "format": "card",
         "purpose": "가기 전·사기 전에 확인할 것을 번호 목록으로 모은다",
         "save_reason": "현장에서 하나씩 체크하려고",
         "title": checklist_title, "cover_title": "키티 {noun}\n확인 목록",
         "subtitle": "일정·장소·준비물 체크",
         "badge": "체크", "pill": "체크", "keyword": noun.replace(" ", "") + "체크",
         "intent": base_intent, "order": "place",
         "search_line": {"popup": "키티 팝업 확인 목록", "fandom": "키티 화제 저장",
                           "collab": "키티 콜라보 저장", "meme": "키티 밈 저장",
                           "new": "새 키티 신상 저장"}[topic]}, 
    ]


def ssot_data_views(data, base: date = None) -> list:
    """data.json 항목을 팩 생성용 공통 뷰로 정규화한다(값은 원본 그대로)."""
    out = []
    for item in (data or {}).get("items") or []:
        if not isinstance(item, dict) or not item.get("id"):
            continue
        if item.get("expired"):
            continue
        link = (item.get("link") or "").strip()
        out.append({
            "ref": "data", "id": item["id"], "title": (item.get("title") or "").strip(),
            "subtitle": (item.get("subtitle") or "").strip(),
            "store": (item.get("store") or "").strip(),
            "price": (item.get("price") or "").strip(),
            "image": (item.get("image") or "").split("?")[0],
            "link": link, "link_label": (item.get("link_label") or item.get("store") or "").strip(),
            "date": str(item.get("date") or ""),
            "date_label": (item.get("date_label") or "").strip(),
            "badge": (item.get("badge") or "").strip(),
            "note": (item.get("note") or "").strip(),
            "content_type": (item.get("content_type") or "").strip(),
            "sale_note": (item.get("sale_note") or "").strip(),
            "sale_method": (item.get("sale_method") or "").strip(),
            "channel_type": (item.get("channel_type") or "").strip(),
            "dday": item.get("dday") or {}, 
            "venue": (item.get("venue") or "").strip(),
            "specs": [row for row in (item.get("specs") or []) if isinstance(row, (list, tuple))],
            "price_table": [row for row in (item.get("price_table") or []) if isinstance(row, dict)],
            "stock_guide": item.get("stock_guide") or {},
            "curation_themes": item_curation_themes(item),
            "season_themes": [t for t in (item.get("season_themes") or []) if t],
            "tags": [t for t in (item.get("tags") or []) if t],
            "raw_facts": [], "summary": "",
            "sources": [{"label": (item.get("link_label") or item.get("store") or "상품 페이지"),
                         "url": link}] if link.startswith("http") else [],
            "quality": quality_gate(item),
            "ended": item_ended(item, base) if base else False,
        })
    return out


def ssot_archive_views(archive) -> list:
    """archive.json(연대기·밈·콜라보) 항목을 팩 생성용 공통 뷰로 정규화한다."""
    out = []
    for item in (archive or {}).get("items") or []:
        if not isinstance(item, dict) or not item.get("id"):
            continue
        category = (item.get("category") or "").strip()
        facts = []
        for row in item.get("facts") or []:
            if isinstance(row, (list, tuple)) and len(row) >= 2 and str(row[1]).strip():
                facts.append("%s %s" % (str(row[0]).strip(), str(row[1]).strip()))
        sources = [row for row in (item.get("sources") or []) if isinstance(row, dict) and row.get("url")]
        out.append({
            "ref": "archive", "id": item["id"], "title": (item.get("title") or "").strip(),
            "subtitle": (item.get("summary") or "").strip(), "store": (item.get("place") or "").strip(),
            "price": "", "image": (item.get("image") or "").strip(),
            "link": (sources[0].get("url") if sources else ""),
            "link_label": (sources[0].get("label") if sources else ""),
            "date": str(item.get("date") or ""),
            "date_label": (item.get("date_label") or "").strip(),
            "badge": ARCHIVE_CATEGORIES.get(category, category),
            "content_type": {"collab": "popup", "meme": "fandom", "new": "global"}.get(category, "fandom"),
            "sale_note": "", "sale_method": "", "channel_type": "", "dday": {},
            "venue": (item.get("place") or "").strip(),
            "specs": [], "price_table": [], "stock_guide": {},
            "curation_themes": curation_themes_for(" ".join([item.get("title") or "",
                                                            item.get("summary") or ""])),
            "season_themes": [], "tags": [],
            "raw_facts": facts, "summary": (item.get("summary") or "").strip(),
            "docent": (item.get("docent") or "").strip(),
            "sources": sources, "quality": {"ok": bool(sources), "missing": []},
            "ended": False, "category": category,
        })
    return out


def ssot_topic_match(topic: str, view) -> bool:
    """주제별 소재 조건 — data.json(상품·팝업·화제)과 archive.json(연대기 분류)을 함께 본다."""
    ref = view.get("ref")
    ct = view.get("content_type")
    category = view.get("category") or ""
    blob = " ".join([view.get("title") or "", view.get("subtitle") or "", view.get("store") or ""])
    if topic == "sale":
        return ref == "data" and ct == "sale"
    if topic == "popup":
        return (ref == "data" and ct == "popup") or (ref == "archive" and category == "collab"
                                                       and ("팝업" in blob or "전시" in blob or "오픈런" in blob))
    if topic == "fandom":
        return (ref == "data" and ct == "fandom") or (ref == "archive" and category == "meme")
    if topic == "collab":
        return ref == "archive" and category == "collab"
    if topic == "meme":
        return ref == "archive" and category == "meme"
    if topic == "new":
        return ref == "archive" and category == "new"
    return False


def ssot_signal_score(view) -> int:
    """화제성 가점 — 원문에 실제로 적힌 표기만 센다(추측 금지)."""
    blob = " ".join([view.get("badge") or "", view.get("sale_note") or "",
                     view.get("title") or "", view.get("subtitle") or ""])
    score = 0
    for word, weight in (("완판", 30), ("대란", 25), ("2차", 20), ("재입고", 20),
                         ("오픈런", 20), ("품절", 15), ("한정", 10), ("단독", 10), ("화제", 10)):
        if word in blob:
            score += weight
    return score


def ssot_price_value(text) -> int:
    match = re.search(r"([\d][\d,]*)\s*(원|엔)", str(text or ""))
    if not match:
        return 10 ** 9
    try:
        return int(match.group(1).replace(",", ""))
    except ValueError:
        return 10 ** 9


def ssot_order(views, order: str = "date") -> list:
    """편마다 다른 순서(최신·가격·장소·화제성)로 소재를 배열한다(같은 복붙 방지)."""
    views = list(views or [])
    if order == "price":
        return sorted(views, key=lambda v: (ssot_price_value(v.get("price")), v.get("title") or ""))
    if order == "place":
        return sorted(views, key=lambda v: (v.get("store") or "", v.get("date") or ""))
    if order == "viral":
        return sorted(views, key=lambda v: (-ssot_signal_score(v), v.get("date") or "", v.get("id") or ""))
    return sorted(views, key=lambda v: (v.get("date") or "", v.get("id") or ""), reverse=True)


def ssot_pick(topic: str, views, limit: int = SSOT_ITEMS_PER_TOPIC, log=None) -> list:
    """주제 소재 고르기 — 기각된 항목 ID 는 처음부터 뺀다."""
    blocked_ids = rejected_ids(log)
    pool = [v for v in views or [] if ssot_topic_match(topic, v) and v.get("id") not in blocked_ids
            and not v.get("ended") and (v.get("title") or "").strip()]
    if topic == "sale":
        primary = [v for v in pool if v.get("quality", {}).get("ok")]
        pool = primary or pool
    pool.sort(key=lambda v: (1 if price_is_known(v.get("price")) else 0,
                             1 if v.get("image") else 0,
                             # 고반응·화제 신호가 확인된 소재를 먼저 — 밈·상품 모두 원문 표기만 센다
                             ssot_signal_score(v) + sum(reaction_from_text(" ".join(v.get("raw_facts") or [])).values()),
                             v.get("date") or "", v.get("id") or ""), reverse=True)
    return pool[:max(1, int(limit or SSOT_ITEMS_PER_TOPIC))]


def ssot_shared_store(views) -> str:
    stores = {(v.get("store") or "").strip() for v in views if (v.get("store") or "").strip()}
    return stores.pop() if len(stores) == 1 else ""


def ssot_shared_value(views, field: str) -> str:
    """모든 소재가 같은 값을 가질 때만 편 대표값으로 쓴다(다르면 비운다)."""
    values = {(v.get(field) or "").strip() for v in views}
    values.discard("")
    return values.pop() if len(values) == 1 else ""


def ssot_shared_stock_guide(views) -> dict:
    """판매처가 하나로 같을 때만 재고·확인 순서를 편에 붙인다(다른 판매처 절차를 섞지 않는다)."""
    if not ssot_shared_store(views):
        return {}
    for view in views:
        guide = view.get("stock_guide") or {}
        if isinstance(guide, dict) and guide.get("steps"):
            return {"app": guide.get("app") or view.get("store") or "판매처 앱",
                    "steps": list(guide.get("steps"))[:4], "tip": guide.get("tip") or ""}
    return {}


def ssot_min_price(views) -> str:
    prices = [v.get("price") for v in views if price_is_known(v.get("price"))]
    if not prices:
        return ""
    if len(prices) == 1:
        return prices[0]
    cheapest = min(prices, key=ssot_price_value)
    if "~" in cheapest or "부터" in cheapest or "각" in cheapest:
        return cheapest
    return "%s부터" % cheapest


def ssot_viral_reason(views) -> str:
    bits = []
    for view in views:
        text = "%s %s" % (view.get("badge") or "", view.get("sale_note") or "")
        for word in ("완판", "2차", "재입고", "오픈런", "한정", "단독", "품절", "대란"):
            if word in text:
                bits.append("%s %s" % ((view.get("title") or "")[:16], word))
                break
    if bits:
        return "원문 표기: " + " · ".join(bits[:3])
    dates = [view.get("date") for view in views if view.get("date")]
    if dates:
        # 일반 독자용 표기만 — 내부 자료 이름(SSOT·data.json)은 화면에 내보내지 않는다.
        return "최근 등록 %s" % max(dates)
    return "최신 등록 기준"


def ssot_bullets(view) -> list:
    """체크리스트 장의 확인 항목 — 원본 필드 값만 쓴다(지어내지 않는다)."""
    out = []
    if price_is_known(view.get("price")):
        out.append("가격 %s" % view["price"])
    if (view.get("store") or "").strip():
        out.append("판매처 %s" % view["store"])
    if (view.get("date_label") or "").strip():
        label = view["date_label"]
        out.append(label if "확인" in label else "확인 %s" % label)
    if (view.get("sale_method") or "").strip():
        out.append("판매 %s" % view["sale_method"])
    note = (view.get("sale_note") or "").strip()
    if note:
        out.append(note[:58])
    for fact in view.get("raw_facts") or []:
        out.append(fact)
    tip = ((view.get("stock_guide") or {}).get("tip") or "").strip()
    if tip:
        out.append(tip[:58])
    for spec in view.get("specs") or []:
        if len(spec) == 2 and str(spec[0]) not in ("가격", "판매가", "판매처", "비고"):
            out.append(("%s %s" % (spec[0], spec[1]))[:58])
    unique = []
    for text in out:
        text = re.sub(r"\s+", " ", str(text or "")).strip()
        if text and text not in unique:
            unique.append(text)
    return unique[:4]


def ssot_shared_facts(views, limit: int = 5) -> list:
    """카드·캡션의 '확인 포인트' — 원본 사실만, 짧게."""
    out = []
    for view in views:
        for fact in view.get("raw_facts") or []:
            out.append(fact)
        label = (view.get("date_label") or "").strip()
        if label and "확인" not in label:
            out.append("확인 %s" % label)
        tip = ((view.get("stock_guide") or {}).get("tip") or "").strip()
        if tip:
            out.append(tip)
    unique = []
    for text in out:
        text = re.sub(r"\s+", " ", str(text or "")).strip()
        if text and len(text) <= 46 and text not in unique:
            unique.append(text)
    return unique[:limit]


def ssot_product(view) -> dict:
    """카드·릴스 공통 상품 1건 — 이름·가격·판매처·사진 모두 SSOT 값."""
    if view.get("ref") == "archive":
        meta = " · ".join(x for x in [view.get("date_label"), view.get("store")] if x)
        desc = [view.get("summary")] if view.get("summary") else []
        fit = "contain"
    else:
        meta = (view.get("sale_note") or view.get("date_label") or "").strip()
        desc = [view.get("subtitle")] if view.get("subtitle") else []
        fit = "cover"
    return {
        "id": view.get("id") or "",
        "name": view.get("title") or "",
        "chip": (view.get("title") or "")[:16],
        "store": view.get("store") or "",
        "price": view.get("price") or "",
        "meta": meta, "desc": desc[:2],
        "bullets": ssot_bullets(view),
        "image": view.get("image") or "",
        "cover_fit": "cover", "fit": fit, "focus": 0.5,
    }


def ssot_release_label(view) -> str:
    """표의 '확인' 칸에 넣을 짧은 날짜 — 긴 상태 문구는 넣지 않는다(칸 넘침 방지)."""
    for text in (view.get("date_label") or "", view.get("sale_note") or "", view.get("date") or ""):
        match = re.search(r"(\d{1,2})\s*[.\-/월]\s*(\d{1,2})", str(text))
        if match:
            return "%d.%d" % (int(match.group(1)), int(match.group(2)))
    return "-"


def ssot_price_rows(views) -> list:
    rows = []
    for view in views:
        rows.append({"name": view.get("title") or "",
                     "released": ssot_release_label(view),
                     "price": view.get("price") or "-",
                     "channel": view.get("store") or "-"})
    return rows


def ssot_page_lines(topic: str, angle) -> list:
    if topic == "sale":
        return ["가격·판매처·재고 한 장에", "새 소식은 todaykitty.kr"]
    return ["원문·날짜·장소를 그대로", "새 소식은 todaykitty.kr"]


def ssot_card_slides(topic: str, angle, views, products, piece) -> list:
    """카드 편 장 구성 — 컨셉마다 레이아웃·정보 구성이 다르다(복붙 금지)."""
    tag = piece.get("category") or ""
    mark = str(piece.get("series_mark") or "").strip()
    if mark:
        # 표지 태그에 시리즈 번호를 붙인다 (① 신상)
        tag = ("%s %s" % (mark, tag)).strip()
    slides = [{"layout": "bundle", "tag": tag,
               "pill": piece.get("pill") or "", "title": piece.get("cover_title") or "",
               "subtitle": piece.get("subtitle") or "", "items": products,
               "summary": "확인 시점 기준 · 결제 전 한 번 더 확인" if angle["key"] == "pricetable" else ""}]
    key = angle["key"]
    if key == "pricetable":
        slides.append({"layout": "table", "title": "전 품목 가격·옵션",
                       "headers": ["품명", "확인", "가격", "판매처"],
                       "note": "%s · 결제 전 한 번 더 확인" % (piece.get("date_label") or "")})
        for product in products:
            slides.append({"layout": "product", "item": product})
    elif key == "checklist":
        for view, product in zip(views, products):
            item = dict(product)
            item["bullets"] = product.get("bullets") or ssot_bullets(view)
            item["note"] = view.get("date_label") or ""
            slides.append({"layout": "checklist", "item": item})
    else:
        for product in products:
            slides.append({"layout": "product", "item": product})
        facts = ssot_shared_facts(views)
        if facts:
            slides.append({"layout": "detail", "title": "확인 포인트", "bullets": facts})
    slides.append({"layout": "closing", "items": products})
    # 최소 6장(표지 1 + 본문 4 + 랩업 1) — 모자라면 SSOT 값으로만 장을 채운다.
    fillers = []
    guide = next((v.get("stock_guide") for v in views
                  if isinstance(v.get("stock_guide"), dict) and v["stock_guide"].get("steps")), None)
    if guide:
        fillers.append({"layout": "guide", "title": "재고·일정 확인 순서",
                        "steps": guide.get("steps")[:4], "tip": guide.get("tip") or ""})
    source_bullets = ["출처 %s" % (v.get("link_label") or v.get("store") or "원문") for v in views
                      if v.get("ref") == "archive"]
    if source_bullets:
        fillers.append({"layout": "detail", "title": "이번 편 근거", "bullets": source_bullets[:5]})
    while len(slides) < SSOT_MIN_CARDS and fillers:
        slides.insert(len(slides) - 1, fillers.pop(0))
    return slides


def _ssot_caption_text(piece, views, share) -> str:
    """캡션 본문 조립 — 첫 줄 · 저장 유도 · 공유/저장 포맷 · 실전 정보 · 다음 편 · DM."""
    first = caption_search_line(piece)
    keyword = piece.get("dm_keyword") or "키티"
    lines = [first, ""]
    lines.append(SSOT_CAPTION_INTROS.get(piece.get("angle") or "visual",
                                         "저장해 두고 다시 보기 좋게 정리했어요"))
    lines.append(save_cta_line(piece.get("id") or ""))
    if isinstance(share, dict) and share.get("line"):
        # 공유·저장을 부르는 포맷 한 줄(저장 유도 문구와는 다른 각도)
        lines.append(share["line"])
    lines.append("")
    lines.append("[이번 편]")
    for product in piece.get("items") or []:
        meta = " · ".join(x for x in [product.get("price") or "가격 미확인",
                                       product.get("store") or "판매처 확인"] if x)
        lines.append("· %s (%s)" % (product.get("name") or "", meta))
    facts = ssot_shared_facts(views, 3)
    if facts:
        lines.append("")
        lines.append("[확인 포인트]")
        for fact in facts:
            lines.append("· %s (원문 기준)" % fact)
    preview = str(piece.get("next_preview") or "").strip()
    follow = str(piece.get("follow_cta") or "").strip()
    if preview or follow:
        lines.append("")
        if preview:
            lines.append("[다음 편]")
            lines.append(preview)
        if follow:
            lines.append(follow)
    lines.append("")
    lines.append("전체 정보: %s" % HUB_BASE)
    lines.append("댓글 [%s] 남기시면 링크 DM으로 보내드려요 (DM이 안 보이면 메시지 요청함 확인)" % keyword)
    lines.append("제휴·문의: %s" % CONTACT_EMAIL)
    lines.append("")
    lines.append("#헬로키티 #산리오 #신상 #굿즈")
    lines.append(SSOT_DISCLOSURE)
    return "\n".join(lines)[:2200]


def ssot_caption(piece, views) -> str:
    """저장 우선 캡션 — 첫 줄 검색어(시리즈 번호) · 저장 유도 · 공유/저장 포맷 ·

    다음 편 예고·팔로우 유도 · 실전 정보 · DM은 보조. 문장 종결어미가 겹치지 않는
    공유/저장 포맷을 골라 쓰고, 고른 포맷은 편 JSON(`share_save`)에 남긴다.
    """
    preferred = share_save_format(piece)
    start = SHARE_SAVE_KEYS.index(preferred["key"]) if preferred.get("key") in SHARE_SAVE_KEYS else 0
    order = [SHARE_SAVE_BY_KEY[SHARE_SAVE_KEYS[(start + i) % len(SHARE_SAVE_KEYS)]]
             for i in range(len(SHARE_SAVE_KEYS))]
    chosen, text = order[0], ""
    for share in order:
        candidate = _ssot_caption_text(piece, views, share)
        if not caption_ending_repeats(candidate) and caption_gate(candidate)["ok"]:
            chosen, text = share, candidate
            break
    if not text:
        text = _ssot_caption_text(piece, views, chosen)
    piece["share_save"] = {"key": chosen["key"], "label": chosen["label"], "line": chosen["line"]}
    return text


# ---------------------------------------------------------------------------
# 2차 창작 화보 표지 · todaykitty.kr 홍보 캡션 · 고반응 2차 창작 기획 (2026-12-13 확정 · 영구 규칙)
# ---------------------------------------------------------------------------
#  ① 표지: `data.json` 제휴 상품 실물 이미지를 이미지 편집(`images --edit`)으로 제품 본체(모양·색·로고)는
#     그대로 두고 시즌 감성 배경(우드 테이블·트리·캔들 등)과 하단 30% 타이포 여백으로 재연출한 '2차 창작
#     화보'를 `render_cards.py` 의 `editorial` 표지로 합성한다(4:5 크롭 → 1080×1350 → y≥930 다크 스크림
#     → 2줄 훅 + #FF4D6D 포인트 + 스트로크 + 드롭 섀도우 → 판매처·가격 서브라인 → 사이트·핸들 표기).
#  ② 캡션: todaykitty.kr 홍보 캡션 8단 구조(훅 타이틀 → 가격·스펙 팩트 → 선물·활용 포인트 → 기준일·링크·
#     DM → 저장·공유 유도 → 사이트 소개 → 다음 편·팔로우 → 해시태그·대가성 고지)를 `promo` 모드로 만든다.
#     `caption_gate`(첫 줄 검색어·저장 유도·종결어미 반복)와 `SAVE_CTA_LINES` 규칙을 그대로 통과해야 한다.
#  ③ 기획: 인스타 18곳(`IG_WATCH_ACCOUNTS`)·`archive.json`·수집 데이터에서 좋아요·댓글 등 반응이 높은
#     밈·트렌드·상품을 먼저 고르고, 그 포맷을 그대로 베끼지 않고 우리 `data.json` 상품 화보로 재기획한다
#     (`creative_seed_rank` · `creative_brief` · `--creative-plan`).
EDITORIAL_VERSION = "2026-12-13"
EDITORIAL_ACCENT = "#FF4D6D"
EDITORIAL_CREDIT = "todaykitty.kr · @todaykitty.kr"
EDITORIAL_SAFE_X = (135, 945)
EDITORIAL_MAX_W = 810
EDITORIAL_SCRIM_TOP = 930
EDITORIAL_ART_DIR = "assets/editorial"
EDITORIAL_SCENE_SPEC = {
    "canvas": [1080, 1350], "crop": "4:5", "scrim_top": EDITORIAL_SCRIM_TOP,
    "scrim_alpha_max": 142, "text_safe_x": list(EDITORIAL_SAFE_X), "text_max_w": EDITORIAL_MAX_W,
    "accent": EDITORIAL_ACCENT, "credit": EDITORIAL_CREDIT,
    "headline_lines": 2, "sub_line": True,
}
EDITORIAL_RULE = (
    "2차 창작 화보 표지: `data.json` 제휴 상품 실물 이미지를 `images --edit` 으로 제품 본체(모양·색·로고)는 "
    "유지한 채 시즌 감성 배경(우드 테이블·트리·캔들 등)과 하단 30% 타이포 여백으로 재연출하고, "
    "`render_cards.py` 가 4:5 크롭 → 1080×1350 → y≥930 다크 스크림 → 2줄 훅(흰색 + #FF4D6D 포인트 + "
    "스트로크 + 드롭 섀도우) → 판매처·가격 서브라인 → `todaykitty.kr · @todaykitty.kr` 순서로 합성한다. "
    "타사 로고·텍스트는 넣지 않으며, 텍스트 블록은 3:4 그리드 안전 여백(x 135~945, 최대 810px) 안에 둔다.")
# 홍보 캡션 8단 구조 (1-captions.txt 검수·승인본)
SITE_INTRO_LINE = ("오늘의키티는 키티 신상과 팝업, 해외 소식을 모아 판매처까지 연결해 두는 페이지입니다.")
COUPANG_DISCLOSURE = ("본 게시물은 쿠팡파트너스 등 제휴 링크를 포함하며, "
                      "구매 시 일정 수수료를 받을 수 있습니다.")
PROMO_HASHTAGS = "#헬로키티 #산리오 #키티선물 #오늘의키티"
PROMO_CAPTION_SECTIONS = ("훅 타이틀(40자 이내·시리즈 번호)", "가격·핵심 스펙 팩트", "선물·활용 포인트",
                          "기준일·프로필 링크·댓글 DM", "저장·공유 유도", "사이트 소개 고정 문구",
                          "다음 편 예고·팔로우", "해시태그·대가성 고지")

# 화보 표지 후보 판정 — 선물·연말·시즌·감성 리빙·인형·굿즈 팩
EDITORIAL_THEME_WORDS = {
    "선물": ("선물", "기프트", "gift", "선물세트"),
    "연말": ("연말", "크리스마스", "산타", "트리", "겨울", "christmas", "holiday"),
    "시즌": ("시즌", "한정"),
    "리빙": ("리빙", "홈리빙", "침구", "이불", "무드등", "조명", "쿠션", "머그", "플레이트",
             "접시", "식기", "테이블", "자취", "데스크"),
    "인형": ("인형", "봉제", "doll", "plush"),
    "굿즈": ("굿즈", "키링", "문구", "파우치", "다이어리"),
}
EDITORIAL_THEME_ORDER = ("선물", "연말", "시즌", "리빙", "인형", "굿즈")
EDITORIAL_HOOK_BY_THEME = {
    "연말": "연말 선물 고민 끝",
    "선물": "선물 고민 끝",
    "시즌": "시즌 한정 선물",
    "인형": "인형 선물 추천",
    "리빙": "집들이 선물",
    "굿즈": "키티 굿즈 선물",
}
EDITORIAL_SCENE_BY_THEME = {
    "연말": "우드 테이블 위에 초를 켜고 트리 전구 보케를 뒤에 둔 따뜻한 연말 리빙 화보",
    "선물": "선물 상자와 리본을 곁들인 우드 테이블 위 선물 화보",
    "시즌": "시즌 소품(트리·리본·전구)을 곁들인 따뜻한 톤 화보",
    "인형": "소파·침대 머리맡에 인형을 앉히고 트리 옆 소품으로 연출한 화보",
    "리빙": "햇살 드는 우드 테이블·선반 위에 놓은 감성 리빙 화보",
    "굿즈": "책상 위 문구·소품과 함께 놓은 감성 데스크 화보",
}


def editorial_themes_for(*texts) -> list:
    """텍스트 묶음에서 화보 표지 테마(선물·연말·시즌·리빙·인형·굿즈)를 뽑는다."""
    blob = " ".join(str(t or "") for t in texts).lower()
    return [theme for theme in EDITORIAL_THEME_ORDER
            if any(word.lower() in blob for word in EDITORIAL_THEME_WORDS[theme])]


def editorial_fit(item, view=None) -> dict:
    """화보 표지 후보인지 — 선물·연말·시즌·감성 리빙·인형·굿즈 단서가 있는 상품만."""
    item = dict(item or {})
    view = view or {}
    themes = editorial_themes_for(
        item.get("title"), item.get("subtitle"), item.get("category"), item.get("badge"),
        item.get("sale_note"), " ".join(item.get("season_themes") or []),
        " ".join(item.get("curation_themes") or []), " ".join(item.get("tags") or []),
        view.get("subtitle"), view.get("category"), view.get("badge"),
        " ".join(view.get("season_themes") or []), " ".join(view.get("curation_themes") or []),
        " ".join(view.get("tags") or []))
    return {"ok": bool(themes), "themes": themes}


def price_band(text) -> str:
    """가격대 표기(2만 원대·3천 원대) — 확인된 가격 숫자에서만 만든다(추정 금지)."""
    if not price_is_known(text):
        return ""
    value = ssot_price_value(text)
    if value >= 10 ** 9 or value <= 0:
        return ""
    if value >= 10000:
        return "%d만 원대" % (value // 10000)
    if value >= 1000:
        return "%d천 원대" % (value // 1000)
    return ""


EDITORIAL_COLOR_WORDS = ("아이보리", "차콜", "화이트", "블랙", "핑크", "블루", "레드", "그린", "베이지",
                         "네이비", "민트", "라벤더", "옐로우", "퍼플", "그레이", "브라운", "실버", "골드", "카키")


def editorial_short_name(title: str) -> str:
    """표지 2번째 줄에 넣을 짧은 상품명 — 색·사이즈·수량 수식을 나긴 끝쪽 핵심 명사만."""
    words = [w for w in caption_product_words(title or "", 4)
             if w.upper() != "X" and w not in EDITORIAL_COLOR_WORDS
             and not re.fullmatch(r"\d+(cm|mm|ml|g|kg|호|개|종|개입|장|매)?", w)]
    name = words[-1] if words else ""
    if not name:
        name = (title or "").strip()[:10]
    return name


def editorial_hook_line(themes) -> str:
    for theme in themes or []:
        if theme in EDITORIAL_HOOK_BY_THEME:
            return EDITORIAL_HOOK_BY_THEME[theme]
    return "키티 선물 추천"


def editorial_scene(themes) -> str:
    for theme in themes or []:
        if theme in EDITORIAL_SCENE_BY_THEME:
            return EDITORIAL_SCENE_BY_THEME[theme]
    return EDITORIAL_SCENE_BY_THEME["선물"]


def editorial_sub_line(store: str, price: str) -> str:
    bits = [x for x in [store, price] if x]
    head = " ".join(bits)
    return (head + " · 프로필 링크에서 확인").strip() if head else "프로필 링크에서 확인"


def editorial_edit_prompt(title: str, themes, price: str = "", store: str = "") -> str:
    """`images --edit` 에 그대로 넣는 화보 재연출 프롬프트(제품 본체 유지·타사 로고 금지)."""
    scene = editorial_scene(themes)
    return ("%s 상품 사진을 2차 창작 화보로 재연출: 제품 본체의 모양·색·로고·비율은 원본 그대로 유지하고, "
            "%s. 배경은 따뜻한 시즌 감성(우드 테이블, 초, 트리 전구 보케)으로 하고, 화면 하단 30%%는 "
            "어둡게 비워 타이포 여백으로 남긴다. 제품은 중앙~하단에 또렷하게, 타사 로고·텍스트·워터마크·"
            "가격표는 넣지 않는다. 4:5 세로 1080×1350, 필름 같은 따뜻한 색감."
            % ((title or "헬로키티 굿즈").strip(), scene)).strip()


def editorial_art_rel(piece_id: str) -> str:
    """이미 만들어 둔 화보 아트가 있으면 허브 기준 상대 경로를 돌려준다(없으면 빈 값)."""
    if not piece_id:
        return ""
    for suffix in (".jpg", ".jpeg", ".png"):
        rel = "%s/%s-editorial%s" % (EDITORIAL_ART_DIR, piece_id, suffix)
        if (HERE / rel).exists():
            return rel
    return ""


def editorial_cover_spec(item, view=None) -> dict:
    """화보 표지 1건의 합성 스펙 — 줄 문구·서브라인·아트 경로·재연출 프롬프트.

    아트가 아직 없으면 `art_status="needs_edit"` 로 남기고, 렌더는 기존 milk 표지로 안전하게 떨어진다.
    """
    item = dict(item or {})
    view = dict(view or {})
    explicit = item.get("editorial_cover") if isinstance(item.get("editorial_cover"), dict) else {}
    prods = [p for p in (item.get("items") or []) if isinstance(p, dict)]
    first = prods[0] if prods else {}
    title = str(first.get("name") or item.get("title") or "").strip()
    price = str(first.get("price") or item.get("price") or "").strip()
    store = str(first.get("store") or item.get("store") or "").strip()
    themes = explicit.get("themes") or editorial_themes_for(
        title, item.get("subtitle"), item.get("badge"), " ".join(item.get("season_themes") or []),
        " ".join(item.get("curation_themes") or []), " ".join(item.get("tags") or []),
        view.get("subtitle"), " ".join(view.get("curation_themes") or []))
    name = editorial_short_name(title)
    band = price_band(price)
    line1 = explicit.get("line1") or editorial_hook_line(themes)
    if band and name:
        line2 = [[band, "rose"], [("키티 " if "키티" not in name else "") + name, "w"]]
    else:
        line2 = [[name or "키티 신상", "w"]]
    lines = explicit.get("lines") or [line1, line2]
    art = str(explicit.get("image") or "").strip() or editorial_art_rel(str(item.get("id") or first.get("id") or ""))
    return {
        "style": "editorial",
        "themes": list(themes),
        "lines": lines,
        "sub": explicit.get("sub") or editorial_sub_line(store, price),
        "credit": explicit.get("credit") or EDITORIAL_CREDIT,
        "accent": explicit.get("accent") or EDITORIAL_ACCENT,
        "scrim_top": int(explicit.get("scrim_top") or EDITORIAL_SCRIM_TOP),
        "max_w": int(explicit.get("max_w") or EDITORIAL_MAX_W),
        "safe_x": list(EDITORIAL_SAFE_X),
        "image": art,
        "art_status": "ready" if art else "needs_edit",
        "source_image": str(first.get("image") or item.get("image") or ""),
        "focus": float(explicit.get("focus") if explicit.get("focus") is not None else 0.5),
        "focus_y": float(explicit.get("focus_y") if explicit.get("focus_y") is not None else 0.5),
        "edit_prompt": explicit.get("edit_prompt") or editorial_edit_prompt(title, themes, price, store),
        "rule": EDITORIAL_RULE,
    }


# --- todaykitty.kr 홍보 캡션 (promo 모드) ------------------------------------
def promo_basis_date(piece, views=None) -> str:
    """기준일 표기 — 가격을 확인한 날만 쓴다(출시일과 섞지 않는다)."""
    piece = piece or {}

    def parse(text):
        for pattern, fmt in ((r"(\d{4})-(\d{2})-(\d{2})", "ymd"),
                             (r"(\d{4})\.(\d{1,2})\.(\d{1,2})", "ymd"),
                             (r"(\d{1,2})\s*[.\-/월]\s*(\d{1,2})", "md")):
            match = re.search(pattern, str(text or ""))
            if match:
                if fmt == "ymd":
                    return "%d월 %d일" % (int(match.group(2)), int(match.group(3)))
                return "%d월 %d일" % (int(match.group(1)), int(match.group(2)))
        return ""

    explicit = str(piece.get("basis_date") or "").strip()
    if explicit:
        return explicit
    # ① 판매처 확인 문구(‘2026-12-13 확인 기준’) → ② 편 기준일(SSOT 생성일) → ③ 원본 날짜
    checked = [piece.get("sale_note"), piece.get("note")]
    for view in views or []:
        checked += [view.get("sale_note"), view.get("note"), view.get("date_label")]
    for text in checked:
        if "확인" in str(text or ""):
            found = parse(text)
            if found:
                return found
    if piece.get("topic"):
        # 팩 편은 생성일이 그 확인일이다(SSOT에서 그날 추출).
        for text in [piece.get("date"), piece.get("date_label")]:
            found = parse(text)
            if found:
                return found
    if not piece.get("topic") and not views:
        # 날짜가 확인되지 않은 단독 상품 — 기준일을 지어내지 않는다(문구는 ‘확인 시점’).
        return ""
    return ""


def promo_price_facts(piece, views=None) -> list:
    """② 가격·핵심 스펙 팩트 — 정가/할인가/판매처 등 확인된 값만."""
    piece = piece or {}
    out = []
    subtitle = re.sub(r"\s+", " ", str(piece.get("subtitle") or "")).strip()
    if subtitle and len(subtitle) <= 64 and ("원" in subtitle or "할인" in subtitle or "구성" in subtitle):
        out.append(subtitle)
    price = str(piece.get("price") or "").strip()
    store = str(piece.get("store") or "").strip()
    if price_is_known(price) and not any(price in row for row in out):
        out.append("판매가 %s%s" % (price, (" · " + store) if store else ""))
    for product in (piece.get("items") or [])[:2]:
        if not isinstance(product, dict):
            continue
        name = str(product.get("name") or "").strip()
        pprice = str(product.get("price") or "").strip()
        if name and price_is_known(pprice) and not any(name in row for row in out):
            out.append("%s %s" % (name, pprice))
    for row in (piece.get("price_table") or [])[:3]:
        if isinstance(row, dict) and row.get("name") and price_is_known(row.get("price")):
            line = "%s %s" % (row["name"], row["price"])
            if line not in out:
                out.append(line)
    return out[:4]


def promo_gift_points(piece, views=None) -> list:
    """③ 선물·활용 포인트 — 원문 사실(가격·구성·테마·스펙)만으로 만든다."""
    piece = piece or {}
    views = [v for v in (views or []) if isinstance(v, dict)]
    out = []
    explicit = str(piece.get("gift_point") or "").strip()
    if explicit:
        out.append(explicit)
    themes = [t for t in (piece.get("season_themes") or []) + (piece.get("curation_themes") or []) if t]
    for view in views:
        themes += [t for t in (view.get("curation_themes") or []) if t]
    themes = [t for i, t in enumerate(themes) if t not in themes[:i]]
    if themes:
        out.append("%s 테마로 묶은 상품" % themes[0])
    price = str(piece.get("price") or "").strip()
    store = str(piece.get("store") or "").strip()
    if price_is_known(price):
        out.append("가격 %s%s" % (price, (" · " + store) if store else ""))
    for text in ssot_shared_facts(views, 2):
        out.append(text)
    subtitle = str(piece.get("subtitle") or "").strip()
    if subtitle and len(subtitle) <= 48 and any(word in subtitle for word in ("+", "구성", "사이즈", "cm", "ml")):
        out.append(subtitle)
    for spec in (piece.get("specs") or [])[:4]:
        if isinstance(spec, (list, tuple)) and len(spec) >= 2 and str(spec[0]) not in ("가격", "판매가", "재고"):
            out.append("%s %s" % (spec[0], spec[1]))
    for product in (piece.get("items") or [])[:2]:
        if not isinstance(product, dict):
            continue
        meta = str(product.get("meta") or "").strip()
        if meta:
            out.append(meta[:58])
        for desc in (product.get("desc") or [])[:1]:
            if desc:
                out.append(str(desc)[:58])
    deduped = []
    for row in out:
        row = re.sub(r"\s+", " ", str(row or "")).strip()
        if row and row not in deduped:
            deduped.append(row)
    return deduped[:3]


def promo_basis_lines(piece, views=None, keyword: str = "키티") -> list:
    """④ 기준일 안내 + 프로필 링크 + 댓글 DM — 어미가 서로 겹치지 않게 만든다."""
    when = promo_basis_date(piece, views)
    store = str((piece or {}).get("store") or "").strip()
    head = " ".join(x for x in [when, store] if x)
    lines = ["가격은 %s 기준이고, 판매자와 쿠폰, 재고에 따라 달라질 수 있어요." % head
             if head else "가격은 확인 시점 기준이고, 판매자와 쿠폰, 재고에 따라 달라질 수 있어요."]
    lines.append("상세 스펙과 판매처 링크는 프로필 링크(todaykitty.kr)에 정리해 뒀습니다.")
    lines.append("댓글에 [%s] 남겨주시면 DM으로도 보내드려요." % (keyword or "키티"))
    return lines


def _fact_key(text) -> str:
    """팩트 중복 판정용 열쇠 — 라벨·기호·공백을 걼어낸 문자열."""
    return re.sub(r"[\s·,/()\[\]{}%~+\-]|판매가|가격|정가|부터", "", str(text or "")).lower()


def _overlaps_fact(line: str, facts) -> bool:
    key = _fact_key(line)
    if not key:
        return False
    return any(key in _fact_key(fact) or _fact_key(fact) in key for fact in facts or [])


def promo_hashtags(piece) -> str:
    """해시태그 — 기본 키티 태그 + 편 태그·테마에서 사실인 말만(최대 6개)."""
    piece = piece or {}
    extra = []
    for tag in (piece.get("tags") or []) + (piece.get("curation_themes") or []) + [piece.get("category")]:
        cleaned = re.sub(r"[^0-9A-Za-z가-힯]", "", str(tag or ""))
        if cleaned and len(cleaned) <= 10 and ("#" + cleaned) not in extra:
            extra.append("#" + cleaned)
    base = ["#헬로키티", "#산리오"]
    out = base + [tag for tag in extra if tag not in base][:3] + ["#오늘의키티"]
    return " ".join(out[:6])


def _promo_caption_text(piece, views, save_line: str, share: dict, follow: str) -> str:
    keyword = str((piece or {}).get("dm_keyword") or "키티")
    lines = [caption_search_line(piece), ""]
    facts = promo_price_facts(piece, views)
    if facts:
        lines += ["[가격·구성]"] + ["· " + row for row in facts] + [""]
    gift = [row for row in promo_gift_points(piece, views) if not _overlaps_fact(row, facts)]
    if gift:
        lines += ["[선물 포인트]"] + ["· " + row for row in gift] + [""]
    lines += promo_basis_lines(piece, views, keyword)
    if save_line:
        lines.append(save_line)
    if isinstance(share, dict) and share.get("line"):
        lines.append(share["line"])
    lines.append("")
    lines.append(SITE_INTRO_LINE)
    preview = str((piece or {}).get("next_preview") or "").strip()
    if preview or follow:
        lines.append("")
        if preview:
            lines.append("[다음 편]")
            lines.append(preview)
        if follow:
            lines.append(follow)
    lines.append("")
    lines.append(promo_hashtags(piece))
    lines.append(COUPANG_DISCLOSURE)
    return "\n".join(lines)[:2200]


def promo_caption(piece, views=None) -> str:
    """todaykitty.kr 홍보 캡션(8단) — 종결어미가 겹치지 않는 저장·공유/팔로우 조합을 골라 쓴다."""
    piece = piece or {}
    views = [v for v in (views or []) if isinstance(v, dict)]
    preferred = share_save_format(piece)
    start = SHARE_SAVE_KEYS.index(preferred["key"]) if preferred.get("key") in SHARE_SAVE_KEYS else 0
    order = [SHARE_SAVE_BY_KEY[SHARE_SAVE_KEYS[(start + i) % len(SHARE_SAVE_KEYS)]]
             for i in range(len(SHARE_SAVE_KEYS))]
    save_line = save_cta_line(piece.get("id") or "")
    saves = [save_line] + [row for row in SAVE_CTA_LINES if row != save_line]
    follow_default = str(piece.get("follow_cta") or "").strip() or follow_cta_line(piece.get("id") or "")
    follows = [follow_default] + [row for row in FOLLOW_CTA_LINES if row != follow_default]
    chosen, text = order[0], ""
    for save in saves:
        for share in order:
            for follow in follows:
                candidate = _promo_caption_text(piece, views, save, share, follow)
                if not caption_ending_repeats(candidate) and caption_gate(candidate)["ok"]:
                    chosen, text = share, candidate
                    break
            if text:
                break
        if text:
            break
    if not text:
        text = _promo_caption_text(piece, views, save_line, chosen, follow_default)
    piece["share_save"] = {"key": chosen["key"], "label": chosen["label"], "line": chosen["line"]}
    return text


# --- 고반응 밈·상품 기반 2차 창작 기획 ----------------------------------------
CREATIVE_REMIX_FORMATS = (
    {"key": "gift_glow_scene", "label": "따뜻한 선물 장면",
     "themes": ("연말", "선물", "리빙"),
     "format_family": "상자·캔들·트리 보케가 함께 있는 따뜻한 선물 장면",
     "hook_family": "연말 선물 고민 끝",
     "scene": "우드 테이블 위에 캔들·트리 보케를 두고 제품을 중앙 하단에 배치",
     "match": ("무드등", "조명", "상자", "선물세트", "세트", "리빙")},
    {"key": "doll_hug_scene", "label": "인형 클로즈업",
     "themes": ("인형", "선물"),
     "format_family": "쿠션·하트를 안은 인형 클로즈업",
     "hook_family": "선물로 보내두면 되는",
     "scene": "소파·침대 머리맡에 인형을 앉히고 트리 옆 소품으로 연출",
     "match": ("인형", "봉제", "쿠션", "doll")},
    {"key": "desk_living_scene", "label": "데스크 리빙",
     "themes": ("리빙", "굿즈", "선물"),
     "format_family": "책상·선반 위 데스크테리어 배치",
     "hook_family": "선물·데스크테리어로",
     "scene": "햇살 드는 책상·선반 위에 제품을 놓고 문구 소품을 곁들임",
     "match": ("데스크", "문구", "머그", "플레이트", "식기", "키링", "파우치", "다이어리")},
    {"key": "season_table_scene", "label": "시즌 테이블",
     "themes": ("시즌", "리빙", "굿즈"),
     "format_family": "시즌 소품과 함께 놓은 테이블 연출",
     "hook_family": "시즌 한정",
     "scene": "리본·전구·미니 트리를 곁들인 시즌 테이블 위 연출",
     "match": ("시즌", "한정", "이불", "침구", "겨울")},
    {"key": "meme_prompt_card", "label": "밈 포맷 재기획",
     "themes": ("굿즈", "선물"),
     "format_family": "밈·짤 포맷을 상품 카드로 재기획(원본 짤은 쓰지 않음)",
     "hook_family": "키티 밈으로 본 신상",
     "scene": "밈의 구도·각도만 참고해 우리 상품 실물을 같은 프레임에 놓기",
     "match": ("밈", "짤", "프사", "챌린지")},
)
CREATIVE_FORMAT_KEYS = tuple(row["key"] for row in CREATIVE_REMIX_FORMATS)
CREATIVE_RULE = (
     "고반응 밈·상품 기반 2차 창작: 인스타 핵심 계정 18곳(IG_WATCH_ACCOUNTS)·`archive.json`·수집 데이터에서 "
    "좋아요·댓글·리포스트 등 반응이 확인된 키티 밈·트렌드·상품을 먼저 고르고(`creative_seed_rank`), "
    "그 포맷을 그대로 베끼지 않고 우리 `data.json` 제휴 상품 실물 화보로 재기획한다(`creative_brief` — "
    "`not_copied`, `our_twist`, 원본 제목 복제 금지). 반응 수치가 없으면 수치를 만들지 않고 "
    "`SSOT 등록일`·`원문 표기`만 근거로 적는다.")


def parse_reaction_number(text) -> int:
    """'1.2만'·'1만4,000'·'5,300' 같은 반응 수치를 정수로 읽는다(없으면 0)."""
    raw = str(text or "").replace(" ", "")
    match = re.search(r"(\d+(?:[.,]\d+)?)만(\d{1,3}(?:,\d{3})*|\d{1,4})?", raw)
    if match:
        base = float(match.group(1).replace(",", "."))
        frac = int(match.group(2).replace(",", "")) if match.group(2) else 0
        return int(base * 10000) + frac
    match = re.search(r"(\d[\d,]*)", raw)
    if match:
        try:
            return int(match.group(1).replace(",", ""))
        except ValueError:
            return 0
    return 0


def human_count(value: int) -> str:
    value = int(value or 0)
    if value >= 10000:
        return ("%.1f만" % (value / 10000)).replace(".0만", "만")
    return "{:,}".format(value)


def reaction_from_text(text) -> dict:
    """문장에서 좋아요·댓글·리포스트·조회 수치를 뽑는다(원문 표기만)."""
    text = str(text or "")
    out = {}
    for label, key in (("좋아요", "likes"), ("댓글", "comments"),
                       ("리포스트", "reposts"), ("조회", "views")):
        match = re.search(label + r"\s*([\d.,]+\s*(?:만\s*\d{0,4}|천)?)", text)
        if match:
            out[key] = max(out.get(key) or 0, parse_reaction_number(match.group(1)))
    return out


def creative_reaction_score(likes=0, comments=0, reposts=0) -> int:
    """반응 점수 — 좋아요 1점 · 댓글 3점 · 리포스트 2점(원문 수치 그대로)."""
    return int(likes or 0) + 3 * int(comments or 0) + 2 * int(reposts or 0)


def creative_seed_rank(ig_posts=None, archive=None, data=None, limit: int = 5) -> list:
    """반응이 높은 키티 밈·트렌드·상품을 먼저 고른다(좋아요·댓글 실측 우선, 없으면 원문 표기)."""
    seeds = []
    for post in ig_posts or []:
        if not isinstance(post, dict):
            continue
        text = " ".join(str(post.get(k) or "") for k in ("caption", "text", "title"))
        react = reaction_from_text(text)
        likes = max(parse_reaction_number(post.get("likes") or post.get("like_count") or ""),
                    react.get("likes") or 0)
        comments = max(parse_reaction_number(post.get("comments") or post.get("comment_count") or ""),
                       react.get("comments") or 0)
        if not (likes or comments):
            continue
        seeds.append({"kind": "ig", "ref": "instagram", "id": str(post.get("id") or ""),
                      "handle": str(post.get("handle") or "").lstrip("@"),
                      "url": str(post.get("url") or post.get("link") or ""),
                      "title": (text.strip() or "")[:60], "likes": likes, "comments": comments,
                      "score": creative_reaction_score(likes, comments),
                      "evidence": "좋아요 %s · 댓글 %s" % (human_count(likes), human_count(comments))})
    for item in (archive or {}).get("items") or []:
        if not isinstance(item, dict):
            continue
        facts = [str(row[1]) for row in item.get("facts") or []
                 if isinstance(row, (list, tuple)) and len(row) >= 2]
        react = reaction_from_text(" ".join(facts))
        likes, comments = react.get("likes") or 0, react.get("comments") or 0
        reposts = react.get("reposts") or 0
        if not (likes or comments or reposts):
            continue
        sources = [s for s in (item.get("sources") or []) if isinstance(s, dict)]
        seeds.append({"kind": "archive", "ref": "archive", "id": str(item.get("id") or ""),
                      "category": str(item.get("category") or ""),
                      "handle": "", "title": str(item.get("title") or "")[:60],
                      "url": (sources[0].get("url") if sources else "") or "",
                      "likes": likes, "comments": comments,
                      "score": creative_reaction_score(likes, comments, reposts),
                      "evidence": "원문 반응 " + " · ".join(
                          x for x in ["좋아요 " + human_count(likes) if likes else "",
                                      "댓글 " + human_count(comments) if comments else "",
                                      "리포스트 " + human_count(reposts) if reposts else ""] if x)})
    for item in (data or {}).get("items") or []:
        if not isinstance(item, dict):
            continue
        signal = ssot_signal_score({"title": item.get("title") or "", "subtitle": item.get("subtitle") or "",
                                    "badge": item.get("badge") or "", "sale_note": item.get("sale_note") or ""})
        if signal <= 0:
            continue
        seeds.append({"kind": "data", "ref": "data", "id": str(item.get("id") or ""),
                      "handle": "", "title": str(item.get("title") or "")[:60],
                      "url": str(item.get("link") or ""), "likes": None, "comments": None,
                      "score": signal, "evidence": "원문 표기 %s" % (item.get("badge") or "화제")})
    seeds.sort(key=lambda row: (-int(row.get("score") or 0), row.get("kind") or "", row.get("id") or ""))
    return seeds[:max(1, int(limit or 5))]


def creative_format_for(text) -> dict:
    """텍스트에 맞는 고반응 포맷(우리 식으로 다시 짜는 틀)을 고른다."""
    blob = str(text or "").lower()
    best, best_hits = CREATIVE_REMIX_FORMATS[0], 0
    for row in CREATIVE_REMIX_FORMATS:
        hits = sum(1 for word in row["match"] if word.lower() in blob)
        if hits > best_hits:
            best, best_hits = row, hits
    return dict(best)


def creative_brief(piece, views=None, seeds=None, fmt=None) -> dict:
    """고반응 포맷 → 우리 상품 화보로 재기획한 브리프(그대로 베끼지 않음 표시 포함)."""
    piece = dict(piece or {})
    views = [v for v in (views or []) if isinstance(v, dict)]
    prods = [p for p in (piece.get("items") or []) if isinstance(p, dict)]
    blob = " ".join(str(x or "") for x in
                    [piece.get("title"), piece.get("subtitle"), piece.get("category"), piece.get("badge")] +
                    [p.get("name") for p in prods] + [v.get("title") for v in views])
    fmt = dict(fmt) if isinstance(fmt, dict) else creative_format_for(blob)
    seed = None
    candidates = [row for row in (seeds or []) if isinstance(row, dict)]
    if candidates:
        seed = dict(candidates[0])
    else:
        best, best_score = None, -1
        for view in views:
            score = ssot_signal_score(view) + (5 if view.get("image") else 0)
            if score > best_score:
                best, best_score = view, score
        if best is not None:
            sources = [s for s in (best.get("sources") or []) if isinstance(s, dict)]
            seed = {"kind": best.get("ref") or "data", "ref": best.get("ref") or "data",
                    "id": str(best.get("id") or ""), "handle": "",
                    "title": str(best.get("title") or "")[:60],
                    "url": (sources[0].get("url") if sources else "") or "",
                    "likes": None, "comments": None, "score": best_score,
                    "evidence": (("원문 표기 %s" % best.get("badge")) if best.get("badge")
                                 else "최근 등록 %s" % (best.get("date") or ""))}
    name = str(piece.get("title") or (prods[0].get("name") if prods else "") or "우리 상품").strip()
    return {
        "kind": "meme_remix" if (seed or {}).get("kind") in ("ig", "archive") else "product_editorial",
        "format_key": fmt["key"], "format_label": fmt["label"],
        "format_family": fmt["format_family"], "hook_family": fmt["hook_family"],
        "scene": fmt["scene"],
        "seed": seed,
        "why": ("원문 반응이 확인된 포맷: " + str((seed or {}).get("evidence") or "최근 등록 기준")),
        "our_twist": ("같은 '%s' 포맷의 구도만 참고하고 원본 이미지는 쓰지 않습니다. 우리 등록 상품 '%s' 실물을 "
                      "새로 연출합니다 — %s. 하단 30%%에는 오늘의키티 타이포와 todaykitty.kr 안내만 얹습니다."
                      % (fmt.get("label") or fmt.get("format_label") or "2차 창작", name[:34], fmt["scene"])),
        "not_copied": True,
        "source_credit": (("@%s " % seed["handle"]) if (seed or {}).get("handle") else "") + str((seed or {}).get("url") or ""),
    }


def creative_problems(pieces_or_pack) -> list:
    """2차 창작 검수 — 반응 근거·재기획 문장·원본 복제 금지."""
    pieces = pieces_or_pack.get("pieces") if isinstance(pieces_or_pack, dict) else pieces_or_pack
    problems = []
    for piece in pieces or []:
        if not isinstance(piece, dict) or not piece.get("creative_brief"):
            continue
        label = piece.get("id") or "?"
        brief = piece["creative_brief"]
        seed = brief.get("seed") or {}
        if not (seed.get("evidence") or seed.get("id") or seed.get("title")):
            problems.append("%s 2차 창작 근거(반응·원문) 없음" % label)
        if not brief.get("not_copied"):
            problems.append("%s 2차 창작 '그대로 베끼지 않음' 표시 없음" % label)
        if len(str(brief.get("our_twist") or "")) < 20:
            problems.append("%s 2차 창작 재기획 문장 부족" % label)
        seed_title = str(seed.get("title") or "").strip()
        own = set((piece.get("ssot") or {}).get("data") or []) | set((piece.get("ssot") or {}).get("archive") or [])
        if seed.get("kind") in ("ig", "archive") and len(seed_title) >= 8 and seed.get("id") not in own:
            cover = piece.get("editorial_cover") or {}
            flat = []
            for line in cover.get("lines") or []:
                if isinstance(line, str):
                    flat.append(line)
                else:
                    flat += [str(seg[0]) for seg in line or [] if isinstance(seg, (list, tuple)) and seg]
            hay = " ".join([str(piece.get("cover_title") or ""), str(piece.get("caption") or "")] + flat)
            if seed_title in hay:
                problems.append("%s 원본 제목을 그대로 복제: %s" % (label, seed_title[:20]))
    return problems


# --- 발행 대기실 성장 근거 · 07/11/17/21 넛지 슬롯 (2026-12-13 확정) ---------------
# 발행 대기실은 팩마다 `meta.json`에 아래 3개를 실제 데이터 근거로 받아 정렬한다(추정·랜덤 금지).
#   recommended_slot: "07" 출근길 스낵 릴스 / "11" 점심 저장각 꿀정보 / "17" 퇴근길 구매·방문 전환 / "21" 취침 전 저장·공유 피크
#   growth_score: 0~100 정수 = 발매 임박도(0~40) + 저장각 정보 밀도(0~40) + 비주얼 임팩트(0~20)
#   growth_reason: 왜 그 슬롯이 유리한지 SSOT 값(날짜·품목 수·가격 수)으로 만든 1줄 팩트
GROWTH_SLOTS = {
    "07": "출근길 스낵 릴스",
    "11": "점심 저장각 꿀정보",
    "17": "퇴근길 구매·방문 전환",
    "21": "취침 전 저장·공유 피크",
}
GROWTH_SLOT_ORDER = ("07", "11", "17", "21")
GROWTH_RULE = ("growth_score(0~100) = 발매 임박도(0~40) + 저장각 정보 밀도(0~40) + 비주얼 임팩트(0~20). "
               "값은 data.json·archive.json 필드(디데이·가격·가격표·불릿·사실·이미지)에서만 결정적으로 계산한다.")


def ssot_release_gap(views, base: date):
    """발매·마감까지 남은 날 — dday(`from`/`to`)에 있는 값만 쓴다."""
    best = None
    for view in views:
        dday = view.get("dday") or {}
        for key, word in (("to", "마감"), ("from", "오픈")):
            try:
                when = date.fromisoformat(str(dday.get(key) or ""))
            except (TypeError, ValueError):
                continue
            days = (when - base).days
            if days < 0:
                continue
            if best is None or days < best["days"]:
                best = {"days": days, "date": when, "word": word}
    return best


def ssot_info_score(views, fmt: str = "card") -> int:
    """저장각 정보 밀도(0~40) — 가격·가격표·체크 항목·사실·재고 단계 수.

    카드는 체크 항목을 다 보여 주므로 불릿을 더 세고, 릴스는 화면에 올리는 정보가 적어 상한을 낮춘다.
    """
    prices = sum(1 for v in views if price_is_known(v.get("price")))
    rows = sum(len(v.get("price_table") or []) for v in views)
    bullets = sum(len(ssot_bullets(v)) for v in views)
    facts = sum(len(v.get("raw_facts") or []) for v in views)
    steps = sum(len((v.get("stock_guide") or {}).get("steps") or []) for v in views)
    bullet_cap = 12 if fmt == "card" else 6
    # 가격표 장은 카드에만 있다 → 릴스는 표 행을 밀도로 세지 않는다(화면에 없으니까)
    rows_score = min(rows, 8) * 2 if fmt == "card" else 0
    return min(40, prices * 8 + rows_score + min(bullets, bullet_cap) + min(facts, 8) * 2
               + (6 if steps else 0))


def ssot_visual_score(views) -> int:
    """비주얼 임팩트(0~20) — 편에 들어가는 실물 사진 수(SSOT `image`)."""
    return min(20, sum(1 for v in views if v.get("image")) * 5)


def ssot_slot_for(piece, views=None) -> str:
    """넛지 슬롯 판정 — 편의 목적(구매·방문 전환 / 저장 꿀정보 / 스낵 / 공유 피크)으로 가른다."""
    angle = piece.get("angle") or ""
    fmt = piece.get("format") or "reel"
    topic = piece.get("topic") or "sale"
    if angle == "guide":
        return "17"
    if topic in ("meme", "fandom", "new") and fmt == "card":
        return "21"
    if topic in ("popup", "collab") and angle == "checklist":
        return "17"
    if fmt == "card":
        return "11"
    return "07"


def ssot_growth_reason(piece, views, base: date, slot: str, gap) -> str:
    """슬롯 추천 이유 1줄 — 날짜·품목 수·가격 수를 SSOT 값에서만 만든다."""
    if gap:
        when = gap["date"]
        date_part = "%d.%d %s D-%d" % (when.month, when.day, gap["word"], gap["days"])
    else:
        dates = sorted(v.get("date") for v in views if v.get("date"))
        date_part = ("%s 기록" % dates[-1].replace("-", ".")[5:]) if dates else \
                    (piece.get("date_label") or "오늘 확인")
    prices = sum(1 for v in views if price_is_known(v.get("price")))
    if prices:
        info_part = "%d종 가격·판매처 저장각" % prices
    elif any(v.get("raw_facts") for v in views):
        info_part = "%d건 일정·장소 기록" % len(views)
    else:
        info_part = "%d종 실물 사진" % len(views)
    return "%s + %s → %s" % (date_part, info_part, GROWTH_SLOTS.get(slot, ""))


def ssot_growth(piece, views, base: date) -> dict:
    """편 1건의 발행 슬롯·성장 점수·근거(결정적·재현 가능)."""
    gap = ssot_release_gap(views, base)
    if gap is None:
        urgency = 0
    elif gap["days"] == 0:
        urgency = 40
    elif gap["days"] <= 3:
        urgency = 38
    elif gap["days"] <= 7:
        urgency = 30
    elif gap["days"] <= 14:
        urgency = 22
    elif gap["days"] <= 30:
        urgency = 12
    else:
        urgency = 6
    info = ssot_info_score(views, piece.get("format") or "card")
    visual = ssot_visual_score(views)
    score = max(0, min(100, urgency + info + visual))
    slot = ssot_slot_for(piece, views)
    return {"recommended_slot": slot, "growth_score": int(score),
            "growth_reason": ssot_growth_reason(piece, views, base, slot, gap),
            "growth_parts": {"urgency": urgency, "info": info, "visual": visual}}


def ssot_meta_payload(pack) -> dict:
    """팩 폴더의 `meta.json` — 발행 대기실이 읽는 성장 근거(슬롯·점수·이유)."""
    pieces = []
    slot_counts = {slot: 0 for slot in GROWTH_SLOT_ORDER}
    scores = []
    for piece in (pack or {}).get("pieces") or []:
        row = {"id": piece.get("id"), "topic": piece.get("topic"), "angle": piece.get("angle"),
               "format": piece.get("format"), "title": piece.get("title"),
               "reel_template": piece.get("reel_template"),
               "series_mark": piece.get("series_mark"),
               "series_no": piece.get("series_no"),
               "series_total": piece.get("series_total"),
               "next_preview": piece.get("next_preview"),
               "share_save": piece.get("share_save"),
               "follow_cta": piece.get("follow_cta"),
               "recommended_slot": piece.get("recommended_slot"),
               "growth_score": piece.get("growth_score"),
               "growth_reason": piece.get("growth_reason"),
               "growth_parts": piece.get("growth_parts") or {},
               "dm_keyword": piece.get("dm_keyword")}
        pieces.append(row)
        if row["recommended_slot"] in slot_counts:
            slot_counts[row["recommended_slot"]] += 1
        if isinstance(row["growth_score"], int):
            scores.append(row["growth_score"])
    return {
        "pack": (pack or {}).get("pack_name") or "ssot-pack-%s.json" % ((pack or {}).get("date") or ""),
        "date": (pack or {}).get("date"),
        "generated_at": (pack or {}).get("generated_at"),
        "growth_rule": GROWTH_RULE,
        "slots": GROWTH_SLOTS,
        "slot_counts": slot_counts,
        "average_score": round(sum(scores) / len(scores), 1) if scores else 0,
        "pieces": pieces,
    }


def ssot_piece(topic: str, angle, views, base: date, series_no: int = 0) -> dict:
    """편 1건 — 같은 주제라도 컨셉(훅·순서·레이아웃·키워드)이 실제로 다르다."""
    views = list(views or [])
    n = len(views)
    noun, unit = SSOT_TOPIC_NOUN[topic]
    products = [ssot_product(view) for view in views]
    piece = {
        "id": "ssot-%s-%s-%s" % (base.strftime("%m%d"), topic, angle["key"]),
        "topic": topic, "topic_label": SSOT_TOPIC_LABELS[topic],
        "angle": angle["key"], "angle_label": angle["label"],
        "format": angle["format"], "purpose": angle["purpose"],
        "save_reason": angle["save_reason"],
        "save_promise": "%s (%s)" % (angle["label"], angle["save_reason"]),
        "date": base.isoformat(), "date_label": "%02d.%02d 확인" % (base.month, base.day),
        "badge": angle["badge"], "pill": angle["pill"],
        "category": SSOT_CATEGORY[topic],
        "content_type": SSOT_TOPIC_CONTENT_TYPE[topic],
        "title": ssot_fill(angle["title"], n, unit, noun),
        "cover_title": ssot_fill(angle["cover_title"], n, unit, noun),
        "subtitle": ssot_fill(angle.get("subtitle") or "", n, unit, noun),
        "store": ssot_shared_store(views), "price": ssot_min_price(views),
        "sale_note": "", "icon": "🎀",
        "sale_method": ssot_shared_value(views, "sale_method"),
        "channel_type": ssot_shared_value(views, "channel_type"),
        "stock_guide": ssot_shared_stock_guide(views),
        "dm_keyword": angle["keyword"], "search_intent": angle["intent"],
        "search_line": re.sub(r"\s+", " ", ssot_fill(angle.get("search_line") or "", n, unit, noun)
                               .replace("{store}", ssot_shared_store(views))).strip(), 
        "hook_noun": noun, "hook_unit": unit, "count_unit": unit,
        "series_no": int(series_no or 0),
        "series_mark": series_mark(series_no) if topic in SERIES_TOPICS else "",
        "items": products, "price_table": ssot_price_rows(views),
        "closing": {"title": "저장해 두고\n다시 보기",
                    "page_lines": ssot_page_lines(topic, angle), "cta": "저장 + 팔로우"},
        "min_cards": SSOT_MIN_CARDS,
        "sources": [s for view in views for s in view.get("sources") or [] if s.get("url")][:8],
        "ssot": {"data": [v["id"] for v in views if v.get("ref") == "data"],
                 "archive": [v["id"] for v in views if v.get("ref") == "archive"]},
        "viral_score": sum(ssot_signal_score(view) for view in views),
        "viral_reason": ssot_viral_reason(views),
        "min_cards_rule": SSOT_MIN_CARDS,
    }
    if angle["format"] == "reel":
        piece.update({"reel_hook": ssot_fill(angle.get("reel_hook") or "", n, unit, noun),
                      "reel_hook_sub": ssot_fill(angle.get("reel_hook_sub") or "", n, unit, noun),
                      "practical_skip": list(angle.get("practical_skip") or []),
                      "reel_template": angle.get("reel_template"),
                      "cuts": angle.get("cuts") or 4})
    else:
        piece["slides"] = ssot_card_slides(topic, angle, views, products, piece)
    # 시즌·큐레이션 테마를 편에 모아 둔다 — 화보 표지·선물 포인트·홍보 캡션의 근거.
    piece["season_themes"] = sorted({t for v in views for t in (v.get("season_themes") or []) if t})
    piece["curation_themes"] = sorted({t for v in views for t in (v.get("curation_themes") or []) if t})
    piece["tags"] = sorted({t for v in views for t in (v.get("tags") or []) if t})
    growth = ssot_growth(piece, views, base)
    piece.update({"recommended_slot": growth["recommended_slot"],
                  "growth_score": growth["growth_score"],
                  "growth_reason": growth["growth_reason"],
                  "growth_parts": growth["growth_parts"]})
    # 2차 창작 화보 표지 후보 · 홍보 캡션 · 고반응 재기획 브리프 (2026-12-13 영구 규칙)
    fit = editorial_fit(piece, views[0] if views else None)
    piece["editorial"] = fit
    cover = editorial_cover_spec(piece, views[0] if views else None) if fit["ok"] else {}
    if cover:
        piece["editorial_cover"] = cover
        # 아트(images --edit 재연출)가 아직 없으면 렌더는 기존 milk 표지로 안전하게 떨어진다.
        piece["cover_style"] = "editorial" if cover.get("art_status") == "ready" else "milk"
        if piece.get("slides"):
            piece["slides"][0]["cover_style"] = piece["cover_style"]
            piece["slides"][0]["editorial_cover"] = cover
    else:
        piece["cover_style"] = "milk"
    piece["caption_mode"] = "promo" if fit["ok"] else "ssot"
    piece["creative_brief"] = creative_brief(piece, views)
    piece["caption"] = piece_caption(piece, views)
    piece["series_badge"] = series_badge(piece)
    return piece


def piece_caption(piece, views=None) -> str:
    """편 캡션 — 화보·선물 편은 todaykitty.kr 홍보 캡션(promo), 나머지는 SSOT 저장 캡션."""
    if (piece or {}).get("caption_mode") == "promo":
        return promo_caption(piece, views)
    return ssot_caption(piece, views)


def build_ssot_pack(topics=None, data=None, archive=None, base: date = None, limit: int = None,
                    angle_keys=None, reject_log=None, pack_date: str = "") -> dict:
    """data.json · archive.json SSOT 로 주제별 다각도 팩을 만든다(기각 로그 선학습 포함)."""
    base = base or now().date()
    limit = int(limit or SSOT_ITEMS_PER_TOPIC)
    if not isinstance(data, dict):
        data = json.loads(DATA_PATH.read_text(encoding="utf-8")) if DATA_PATH.exists() else {"items": []}
    if not isinstance(archive, dict):
        archive_path = HERE / ARCHIVE_PATH
        archive = json.loads(archive_path.read_text(encoding="utf-8")) if archive_path.exists() else {"items": []}
    log = reject_log if isinstance(reject_log, dict) else load_rejected_log()
    wanted = [t for t in (topics or ["sale"]) if t in SSOT_TOPIC_LABELS] or ["sale"]
    angle_keys = set(angle_keys or []) or None
    # 컨셉을 골라 만들면(--ssot-angles) 기대 물량도 그 컨셉만큼으로 조정한다(부분 팩도 검증 가능).
    volume_rule = {}
    for topic in wanted:
        picked_angles = [a for a in ssot_angles(topic) if not angle_keys or a["key"] in angle_keys]
        volume_rule[topic] = ({"reels": sum(1 for a in picked_angles if a["format"] == "reel"),
                               "cards": sum(1 for a in picked_angles if a["format"] == "card")}
                              if angle_keys else dict(SSOT_VOLUME[topic]))
    views = ssot_data_views(data, base) + ssot_archive_views(archive)
    pieces, blocked, topic_summary = [], [], {}
    piece_views = {}
    series_counters = {}
    for topic in wanted:
        picked = ssot_pick(topic, views, limit, log=log)
        topic_summary[topic] = {"ids": [v["id"] for v in picked], "count": len(picked),
                                "label": SSOT_TOPIC_LABELS[topic]}
        if not picked:
            blocked.append({"topic": topic, "angle": "", "reason": "SSOT 소재 없음(기각 로그 제외 포함)"})
            continue
        for angle in ssot_angles(topic):
            if angle_keys and angle["key"] not in angle_keys:
                continue
            concept_obj = {"id": "", "topic": topic, "angle": angle["key"]}
            concept_hits = [h for h in rejection_hits(concept_obj, log, scope="pack")
                            if h["kind"] == "concept"]
            if concept_hits:
                blocked.append({"topic": topic, "angle": angle["key"], "reason": "기각된 컨셉",
                                "detail": concept_hits[0]["reason"]})
                continue
            ordered = ssot_order(picked, angle.get("order"))
            # 시리즈 주제는 편 순서대로 ①·②·③ — 생성한 편만 연속 번호를 받는다.
            if topic in SERIES_TOPICS:
                series_counters[topic] = series_counters.get(topic, 0) + 1
            piece = ssot_piece(topic, angle, ordered, base,
                               series_no=series_counters.get(topic, 0))
            hits = rejection_hits(piece, log, scope="pack")
            if hits:
                blocked.append({"topic": topic, "angle": angle["key"], "piece": piece["id"],
                                "reason": "기각 로그와 겹침",
                                "detail": ", ".join(h["value"] for h in hits)})
                if topic in SERIES_TOPICS:
                    series_counters[topic] -= 1   # 기각된 편은 번호를 쓰지 않는다
                continue
            piece_views[piece["id"]] = ordered
            pieces.append(piece)
    # 시리즈 총편수·다음 편 예고·팔로우 유도를 붙이고, 예고가 들어간 캡션을 다시 만든다.
    apply_series(pieces)
    for piece in pieces:
        piece["caption"] = piece_caption(piece, piece_views.get(piece["id"]) or [])
    reel_templates = assign_reel_templates(pieces)
    counts = {}
    for piece in pieces:
        row = counts.setdefault(piece["topic"], {"reels": 0, "cards": 0})
        row["reels" if piece["format"] == "reel" else "cards"] += 1
    slot_counts = {slot: 0 for slot in GROWTH_SLOT_ORDER}
    scores = []
    for piece in pieces:
        if piece.get("recommended_slot") in slot_counts:
            slot_counts[piece["recommended_slot"]] += 1
        if isinstance(piece.get("growth_score"), int):
            scores.append(piece["growth_score"])
    return {
        "version": SSOT_PACK_VERSION,
        "date": base.isoformat(),
        "generated_at": now().strftime("%Y-%m-%d %H:%M:%S"),
        "handle": INSTAGRAM_HANDLE, "hub": HUB_BASE,
        "goal": SSOT_GOAL,
        "volume_rule": volume_rule,
        "min_cards_rule": SSOT_MIN_CARDS,
        "series_rule": SERIES_RULE,
        "series_topics": list(SERIES_TOPICS),
        "editorial_rule": EDITORIAL_RULE,
        "editorial_spec": dict(EDITORIAL_SCENE_SPEC),
        "editorial_art_dir": EDITORIAL_ART_DIR,
        "promo_caption_sections": list(PROMO_CAPTION_SECTIONS),
        "site_intro_line": SITE_INTRO_LINE,
        "promo_disclosure": COUPANG_DISCLOSURE,
        "creative_rule": CREATIVE_RULE,
        "creative_formats": [dict(row) for row in CREATIVE_REMIX_FORMATS],
        "share_save_formats": [dict(row) for row in SHARE_SAVE_FORMATS],
        "reel_template_rule": SSOT_REEL_TEMPLATE_RULE,
        "reel_template_spec": SSOT_REEL_TEMPLATE_SPEC,
        "reel_templates": reel_templates,
        "sorting_rule": "viral_score_desc",
        "ssot": {"data": "data.json", "archive": ARCHIVE_PATH,
                 "data_items": len(data.get("items") or []),
                 "archive_items": len(archive.get("items") or []),
                 "checked_at": base.isoformat()},
        "reject_log": {"path": str(reject_log_path().relative_to(HERE)) if reject_log_path().is_relative_to(HERE)
                       else str(reject_log_path()),
                       "entries": len(log.get("entries") or []),
                       "avoid_patterns": rejected_avoid_patterns(log),
                       "excluded_ids": sorted(rejected_ids(log))},
        "topics": topic_summary,
        "counts": counts,
        "growth": {"slots": GROWTH_SLOTS, "slot_counts": slot_counts,
                   "average_score": round(sum(scores) / len(scores), 1) if scores else 0,
                   "rule": GROWTH_RULE},
        "pieces": pieces,
        "blocked": blocked,
    }


def _ssot_source_blob(data=None, archive=None) -> str:
    """SSOT 원본 문자열 전체(사실 추적 검사용)."""
    return " ".join(_collect_strings(data or {}) + _collect_strings(archive or {})).lower()


def ssot_pack_problems(pack, data=None, archive=None, log=None) -> list:
    """다각도 팩 검증 — 물량·중복·저장 CTA·카드 6장·티저 금지·사실 추적·기각 패턴

    + 2차 창작 화보 표지·홍보 캡션·고반응 재기획(2026-12-13 영구 규칙).
    """
    problems = []
    pack = pack or {}
    pieces = [p for p in (pack.get("pieces") or []) if isinstance(p, dict)]
    if not pieces:
        return ["편이 없습니다(SSOT 소재·기각 로그 확인)"]
    counts = {}
    for piece in pieces:
        row = counts.setdefault(piece.get("topic") or "", {"reels": 0, "cards": 0})
        row["reels" if piece.get("format") == "reel" else "cards"] += 1
    for topic, want in (pack.get("volume_rule") or SSOT_VOLUME).items():
        if topic not in (pack.get("topics") or {}):
            continue
        got = counts.get(topic, {"reels": 0, "cards": 0})
        if got["reels"] < want["reels"] or got["cards"] < want["cards"]:
            problems.append("%s: 릴스 %d편(기대 %d) · 카드 %d편(기대 %d)" % (
                topic, got["reels"], want["reels"], got["cards"], want["cards"]))
    for key in ("id", "title", "dm_keyword"):
        seen = {}
        for piece in pieces:
            value = str(piece.get(key) or "").strip()
            if not value:
                problems.append("%s 없음: %s" % (key, piece.get("id") or "?"))
                continue
            if value in seen:
                problems.append("중복 %s '%s' — %s · %s" % (key, value, seen[value], piece.get("id")))
            seen[value] = piece.get("id")
    hooks = {}
    for piece in pieces:
        hook = piece.get("reel_hook") if piece.get("format") == "reel" else piece.get("cover_title")
        hook = str(hook or "").strip()
        previous = hooks.get(hook)
        if hook and previous:
            problems.append("중복 훅 '%s' — %s · %s" % (hook.replace("\n", " "), previous, piece.get("id")))
        hooks[hook] = piece.get("id")
    blob_all = _ssot_source_blob(data, archive) if (data is not None or archive is not None) else ""
    seen_marks = {}
    for piece in pieces:
        label = piece.get("id") or "?"
        caption = piece.get("caption") or ""
        gate = caption_gate(caption)
        if not gate["ok"]:
            problems.append("%s 캡션 게이트 실패: %s" % (label, "; ".join(gate["problems"])))
        # 개발·내부 용어 금지 — 슬라이드·제목·부제·예고·meta 문구(캡션은 위 게이트가 본다)
        problems += reader_dev_problems({key: value for key, value in piece.items() if key != "caption"},
                                        label)
        wanted_first = caption_search_line(piece)
        if wanted_first and gate["first_line"] != wanted_first:
            problems.append("%s 첫 줄이 권장 검색어와 다름: '%s' ≠ '%s'" % (
                label, gate["first_line"], wanted_first))
        # --- 시리즈 번호 · 다음 편 예고 · 저장/팔로우 유도 · 공유/저장 포맷 (2026-12-13 영구 규칙)
        mark = str(piece.get("series_mark") or "").strip()
        if (piece.get("topic") or "") in SERIES_TOPICS:
            if not mark:
                problems.append("%s 시리즈 번호 없음(주제 %s)" % (label, piece.get("topic")))
            elif mark not in gate["first_line"]:
                problems.append("%s 캡션 첫 줄에 시리즈 번호(%s)가 없음" % (label, mark))
            seen_no = seen_marks.get((piece.get("topic") or "", mark))
            if seen_no:
                problems.append("중복 시리즈 번호 %s — %s · %s" % (mark, seen_no, label))
            seen_marks[(piece.get("topic") or "", mark)] = label
        elif mark:
            problems.append("%s 밈·화제 편에 시리즈 번호(%s)가 붙었습니다" % (label, mark))
        preview = str(piece.get("next_preview") or "").strip()
        if preview:
            if preview not in caption:
                problems.append("%s 캡션에 다음 편 예고가 없음: %s" % (label, preview))
            if str(piece.get("next_id") or "") == label:
                problems.append("%s 다음 편이 자기 자신을 가리킴" % label)
        share = piece.get("share_save") or {}
        if not share.get("key"):
            problems.append("%s 공유·저장 포맷 없음(친구·연인 선물 리스트·D-day 알람 저장 등)" % label)
        elif share.get("line") and share["line"] not in caption:
            problems.append("%s 캡션에 공유·저장 포맷 문구가 없음: %s" % (label, share.get("key")))
        follow = str(piece.get("follow_cta") or "").strip()
        if not follow:
            problems.append("%s 저장·팔로우 유도 문구 없음" % label)
        elif preview and follow not in caption:
            problems.append("%s 캡션에 팔로우 유도 문구가 없음" % label)
        if not piece.get("purpose") or not piece.get("save_reason"):
            problems.append("%s 저장 목적/이유 누락" % label)
        slot = piece.get("recommended_slot")
        score = piece.get("growth_score")
        reason = str(piece.get("growth_reason") or "").strip()
        if slot not in GROWTH_SLOTS:
            problems.append("%s recommended_slot 없음/잘못됨(%r)" % (label, slot))
        if not isinstance(score, int) or isinstance(score, bool) or not (0 <= score <= 100):
            problems.append("%s growth_score 가 0~100 정수가 아님(%r)" % (label, score))
        elif not any(ch.isdigit() for ch in reason):
            problems.append("%s growth_reason 에 데이터 근거(숫자·날짜)가 없음" % label)
        if len(reason) < 10 or "추정" in reason or "랜덤" in reason:
            problems.append("%s growth_reason 이 1줄 팩트 근거가 아님: %r" % (label, reason))
        if is_roundup(piece):
            # 10장 총정리 편 — 장 구성·12블록 캡션·고정 댓글 규칙으로 따로 검증한다.
            problems.extend(roundup_problems(piece, data))
        elif piece.get("format") == "card":
            slides = piece.get("slides") or []
            if len(slides) < SSOT_MIN_CARDS:
                problems.append("%s 카드 %d장(최소 %d장)" % (label, len(slides), SSOT_MIN_CARDS))
            if slides and (slides[0].get("layout") != "bundle" or slides[-1].get("layout") != "closing"):
                problems.append("%s 카드 첫 장/마지막 장이 표지·랩업이 아님" % label)
        else:
            if piece.get("reel_template") not in SSOT_REEL_TEMPLATES:
                problems.append("%s 릴스 연출 템플릿 없음/잘못됨(%r)" % (label, piece.get("reel_template")))
        for term in TEASER_FUNNEL_TERMS:
            if term in caption or term in str(piece.get("subtitle") or ""):
                problems.append("%s 티저 퍼널 표현 '%s' — 본편에 실전 정보를 담아야 함" % (label, term))
        # 2차 창작 화보 표지 · todaykitty.kr 홍보 캡션 (2026-12-13 영구 규칙)
        cover = piece.get("editorial_cover") or {}
        if cover:
            lines = cover.get("lines")
            if not isinstance(lines, list) or not (1 <= len(lines) <= 2):
                problems.append("%s 화보 표지 줄이 2줄 구성을 벗어남" % label)
            if cover.get("credit") != EDITORIAL_CREDIT:
                problems.append("%s 화보 표지 하단 표기가 '%s' 가 아님" % (label, EDITORIAL_CREDIT))
            if str(cover.get("accent") or "").upper() != EDITORIAL_ACCENT:
                problems.append("%s 화보 표지 포인트 색이 %s 가 아님" % (label, EDITORIAL_ACCENT))
            if not (0 < int(cover.get("max_w") or 0) <= EDITORIAL_MAX_W):
                problems.append("%s 화보 표지 텍스트 최대 폭이 안전 여백(%d)을 넘음" %
                                (label, EDITORIAL_MAX_W))
            if int(cover.get("scrim_top") or 0) != EDITORIAL_SCRIM_TOP:
                problems.append("%s 화보 표지 스크림 시작선이 y=%d 가 아님" % (label, EDITORIAL_SCRIM_TOP))
            if cover.get("art_status") == "needs_edit" and not cover.get("edit_prompt"):
                problems.append("%s 화보 표지 재연출(images --edit) 프롬프트 없음" % label)
            if cover.get("art_status") not in ("ready", "needs_edit"):
                problems.append("%s 화보 표지 아트 상태 이상(%r)" % (label, cover.get("art_status")))
            if piece.get("cover_style") == "editorial" and not cover.get("image"):
                problems.append("%s 표지 스타일 editorial 인데 아트 이미지 없음" % label)
        if piece.get("caption_mode") not in ("ssot", "promo", "roundup"):
            problems.append("%s 캡션 모드 이상(%r)" % (label, piece.get("caption_mode")))
        if piece.get("caption_mode") == "promo":
            if SITE_INTRO_LINE not in caption:
                problems.append("%s 홍보 캡션에 사이트 소개 고정 문구 없음" % label)
            if COUPANG_DISCLOSURE not in caption:
                problems.append("%s 홍보 캡션에 쿠폰파트너스 대가성 고지 없음" % label)
        ssot = piece.get("ssot") or {}
        if not (ssot.get("data") or ssot.get("archive")):
            problems.append("%s SSOT 참조 없음" % label)
        if not piece.get("sources"):
            problems.append("%s 출처 링크 없음" % label)
        if blob_all:
            for product in piece.get("items") or []:
                for field in ("name", "price", "store"):
                    value = str(product.get(field) or "").strip()
                    if value and value.lower() not in blob_all:
                        problems.append("%s 사실 추적 실패(%s): %s" % (label, field, value))
        hits = rejection_hits(piece, log or load_rejected_log(), scope="pack")
        for hit in hits:
            problems.append("%s 기각 로그와 겹침(%s): %s" % (label, hit["kind"], hit["value"]))
    tpl_by_topic = {}
    for piece in pieces:
        if piece.get("format") == "reel" and piece.get("reel_template"):
            tpl_by_topic.setdefault(piece.get("topic") or "", []).append(piece["reel_template"])
    for topic, names in tpl_by_topic.items():
        dups = sorted({n for n in names if names.count(n) > 1})
        if dups:
            problems.append("%s 릴스 연출 템플릿 중복: %s" % (topic, ", ".join(dups)))
    problems.extend(creative_problems(pieces))
    return problems


def ssot_pack_markdown(pack) -> str:
    """발행 대기실·검수용 마크다운 — 편별 컨셉·저장 이유·카드/릴스·캡션 첫 줄."""
    lines = ["# %s 오늘의키티 SSOT 다각도 팩" % (pack.get("date") or ""), "",
             "- 목표: %s" % (pack.get("goal") or SSOT_GOAL), "",
             "- SSOT: `%s`(%s건) · `%s`(%s건) · 확인 %s" % (
                 (pack.get("ssot") or {}).get("data"), (pack.get("ssot") or {}).get("data_items"),
                 (pack.get("ssot") or {}).get("archive"), (pack.get("ssot") or {}).get("archive_items"),
                 (pack.get("ssot") or {}).get("checked_at")),
             "- 기각 로그: %s건 · 제외 패턴 %s" % (
                 (pack.get("reject_log") or {}).get("entries"),
                 ", ".join((pack.get("reject_log") or {}).get("avoid_patterns") or []) or "없음"),
             "- 최소 카드: %s장 · 정렬: %s" % (pack.get("min_cards_rule"), pack.get("sorting_rule")),
             "- 릴스 연출: %s" % (pack.get("reel_template_rule") or SSOT_REEL_TEMPLATE_RULE),
             "- 카드뉴스는 SSOT 실물 사진·팩트 중심의 정갈한 저장용, 릴스는 3가지 연출 + AI 재창조 클립으로 훅을 만든다", ""]
    for topic, info in (pack.get("topics") or {}).items():
        lines.append("## %s" % (info.get("label") or SSOT_TOPIC_LABELS.get(topic, topic)))
        lines.append("")
        lines.append("- 소재 %d건: %s" % (info.get("count") or 0, ", ".join(info.get("ids") or []) or "없음"))
        rows = [p for p in pack.get("pieces") or [] if p.get("topic") == topic]
        if not rows:
            lines.append("- 생성된 편 없음")
        for piece in rows:
            lines.append("")
            lines.append("### [%s] %s · %s" % (
                "릴스" if piece.get("format") == "reel" else "카드뉴스",
                piece.get("title"), piece.get("angle_label")))
            lines.append("- id: `%s` · 키워드 `[%s]`" % (piece.get("id"), piece.get("dm_keyword")))
            if piece.get("series_mark"):
                lines.append("- 시리즈: %s (%s/%s)" % (
                    piece.get("series_mark"), piece.get("series_no"), piece.get("series_total")))
            if piece.get("next_preview"):
                lines.append("- 다음 편 예고: %s" % piece["next_preview"])
            if (piece.get("share_save") or {}).get("key"):
                lines.append("- 공유·저장 포맷: %s — %s" % (
                    piece["share_save"].get("label"), piece["share_save"].get("line")))
            lines.append("- 팔로우 유도: %s" % (piece.get("follow_cta") or ""))
            lines.append("- 목적: %s" % piece.get("purpose"))
            lines.append("- 저장 이유: %s" % piece.get("save_reason"))
            lines.append("- 화제성: %s점 · %s" % (piece.get("viral_score"), piece.get("viral_reason")))
            lines.append("- 발행 슬롯: %s(%s) · 성장 점수 %s · %s" % (
                piece.get("recommended_slot"), GROWTH_SLOTS.get(piece.get("recommended_slot"), ""),
                piece.get("growth_score"), piece.get("growth_reason")))
            if piece.get("format") == "card":
                lines.append("- 카드 %d장" % len(piece.get("slides") or []))
            else:
                lines.append("- 릴스 %d컷 · 연출 %s · 훅 %s" % (
                    (piece.get("cuts") or 4) + 2,
                    (SSOT_REEL_TEMPLATE_SPEC.get(piece.get("reel_template")) or {}).get("label")
                    or piece.get("reel_template") or "auto",
                    (piece.get("reel_hook") or "").replace("\n", " ")))
            lines.append("- 캡션 첫 줄: %s" % (piece.get("caption") or "").splitlines()[0])
            lines.append("- 렌더: `python3 render_%s.py --item-json ssot-pack-%s.json --item-id %s`" % (
                "cards" if piece.get("format") == "card" else "reels", pack.get("date"), piece.get("id")))
        lines.append("")
    if pack.get("blocked"):
        lines.append("## 기각·제외된 방향")
        lines.append("")
        for row in pack["blocked"]:
            lines.append("- %s/%s — %s %s" % (row.get("topic"), row.get("angle") or "-",
                                              row.get("reason"), row.get("detail") or ""))
        lines.append("")
    return "\n".join(lines)


def cmd_creative_plan(args):
    """--creative-plan: 고반응 밈·트렌드·상품 → 우리 SSOT 상품 2차 창작 기획표.

    반응이 높은 순서(좋아요·댓글·리포스트 실측 → `archive.json` 원문 반응 → `data.json` 화제 표기)로
    시드(밈·상품)를 고르고, 그 포맷을 그대로 베끼지 않고 우리 상품 화보(editorial)로 재기획한
    표지 스펙·재연출 프롬프트·todaykitty.kr 홍보 캡션 초안을 만든다. 반응 수치는 원문에 있는 값만 쓴다.
    """
    data = json.loads(DATA_PATH.read_text(encoding="utf-8")) if DATA_PATH.exists() else {"items": []}
    archive_path = HERE / ARCHIVE_PATH
    archive = json.loads(archive_path.read_text(encoding="utf-8")) if archive_path.exists() else {"items": []}
    base = date.fromisoformat(args.date) if args.date else now().date()
    ig_posts, ig_note = [], "이번 회차 인스타 반응 수집 없음(--ig-ingest 전)"
    ig_path = HERE / "collected" / ("%s-%s" % (base.isoformat(), IG_COLLECTED_SUFFIX))
    if ig_path.exists():
        payload = json.loads(ig_path.read_text(encoding="utf-8"))
        ig_posts = payload.get("candidates") or []
        ig_note = "%s 후보 %d건" % (ig_path.name, len(ig_posts))
    limit = int(getattr(args, "creative_limit", 0) or 6)
    seeds = creative_seed_rank(ig_posts, archive, data, limit=limit)
    views = [v for v in ssot_data_views(data, base) if not v.get("ended")]
    plans = []
    used_ids = set()
    for seed in seeds:
        fmt = creative_format_for("%s %s" % (seed.get("title") or "", seed.get("evidence") or ""))
        if seed.get("category") == "meme" or any(word in str(seed.get("title") or "")
                                                  for word in ("밈", "짤", "프사", "첼린지")):
            # 밈 시드는 밈 포맷으로 재기획한다(다른 상품 화보 포맷으로 바꾸지 않는다).
            fmt = next((row for row in CREATIVE_REMIX_FORMATS if row["key"] == "meme_prompt_card"), fmt)
        best, best_score = None, -1
        for view in views:
            if not (view.get("title") or "").strip() or view.get("id") in used_ids:
                continue
            fit = editorial_fit(view, view)
            if not fit["ok"]:
                continue
            if (view.get("store") or "").strip() in GENERIC_STORE_NAMES:
                continue
            if (view.get("store") or "").strip().startswith(("X ", "@")):
                continue
            score = (len(set(fit["themes"]) & set(fmt["themes"])) * 10
                     + (5 if view.get("image") else 0)
                     + (5 if price_is_known(view.get("price")) else 0)
                     + ssot_signal_score(view))
            if score > best_score:
                best, best_score = view, score
        if best is None:
            continue
        used_ids.add(best["id"])
        product = ssot_product(best)
        stub = {"id": best["id"], "title": best.get("title") or "", "price": best.get("price") or "",
                "store": best.get("store") or "", "subtitle": best.get("subtitle") or "",
                "category": best.get("badge") or "신상", "date": base.isoformat(),
                "basis_date": "%d월 %d일" % (base.month, base.day),
                "date_label": best.get("date_label") or "", "badge": best.get("badge") or "",
                "items": [product], "season_themes": best.get("season_themes") or [],
                "curation_themes": best.get("curation_themes") or [], "tags": best.get("tags") or [],
                "dm_keyword": "키티", "search_intent": caption_search_intent(best),
                "search_line": caption_search_line(best), "caption_mode": "promo"}
        cover = editorial_cover_spec(stub, best)
        brief = creative_brief(stub, [best], seeds=[seed], fmt=fmt)
        caption = promo_caption(stub, [best])
        plans.append({"seed": seed, "format_key": fmt["key"], "format_label": fmt["label"],
                      "format_family": fmt["format_family"], "hook_family": fmt["hook_family"],
                      "product_id": best["id"], "product_title": best.get("title") or "",
                      "product_price": best.get("price") or "", "product_store": best.get("store") or "",
                      "product_image": best.get("image") or "",
                      "why_high_reaction": brief["why"], "our_twist": brief["our_twist"],
                      "not_copied": True, "editorial_cover": cover,
                      "edit_prompt": cover["edit_prompt"], "caption": caption,
                      "caption_gate_ok": caption_gate(caption)["ok"]})
    out_json = HERE / "daily" / ("%s-creative-plan.json" % base.isoformat())
    out_md = HERE / "daily" / ("%s-creative-plan.md" % base.isoformat())
    out_json.parent.mkdir(parents=True, exist_ok=True)
    payload = {"date": base.isoformat(), "generated_at": now().strftime("%Y-%m-%d %H:%M:%S"),
               "rule": CREATIVE_RULE, "instagram": ig_note, "accounts": len(IG_WATCH_ACCOUNTS),
               "formats": [dict(row) for row in CREATIVE_REMIX_FORMATS], "plans": plans}
    out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# %s 고반응 2차 창작 기획표" % base.isoformat(), "",
             "- 규칙: %s" % CREATIVE_RULE,
             "- 감시 계정: %d곳 · 인스타 반응: %s" % (len(IG_WATCH_ACCOUNTS), ig_note),
             "- 표지: %s" % EDITORIAL_RULE.split(":", 1)[-1].strip(),
             "- 캡션: todaykitty.kr 홍보 캡션 8단(%s)" % ", ".join(PROMO_CAPTION_SECTIONS), ""]
    if not plans:
        lines.append("- 반응이 확인된 시드가 없습니다 — `--ig-ingest` 로 인스타 반응을 넣거나 `archive.json` 원문 반응을 확인하세요.")
    for i, plan in enumerate(plans, 1):
        cover = plan["editorial_cover"]
        lines += ["## %d. %s → %s" % (i, plan["format_label"], plan["product_title"][:46]), "",
                  "- 시드: %s %s · %s" % (plan["seed"].get("kind"), plan["seed"].get("evidence") or "",
                                          plan["seed"].get("url") or ""),
                  "- 포맷: %s · 훅 계열 ‘%s’" % (plan["format_family"], plan["hook_family"]),
                  "- 우리 상품: `%s` %s %s" % (plan["product_id"], plan["product_price"] or "가격 미확인",
                                            plan["product_store"] or ""),
                  "- 그대로 베끼지 않음: %s" % ("예" if plan["not_copied"] else "아니오"),
                  "- 재기획: %s" % plan["our_twist"],
                  "- 표지 아트: %s%s" % (cover["art_status"],
                                         (" · `%s`" % cover["image"]) if cover.get("image") else ""),
                  "- 재연출 프롬프트: %s" % plan["edit_prompt"],
                  "- 캡션 첫 줄: %s" % plan["caption"].splitlines()[0],
                  "- 캡션 검수: %s" % ("통과" if plan["caption_gate_ok"] else "실패"), ""]
    out_md.write_text("\n".join(lines), encoding="utf-8")
    print("=" * 78)
    print("고반응 2차 창작 기획 · %s" % base.isoformat())
    print("-" * 78)
    print("감시 계정 %d곳 · 시드 %d건 · 재기획 %d건" % (len(IG_WATCH_ACCOUNTS), len(seeds), len(plans)))
    for plan in plans:
        print("  [%s] %s → %s (%s)" % (plan["format_key"], plan["seed"].get("evidence") or "SSOT",
                                         (plan["product_title"] or "")[:34], plan["product_id"]))
    print("-" * 78)
    print("저장: %s" % out_json)
    print("기획표: %s" % out_md)
    print("다음: images --edit 로 표지 아트 생성 → render_cards.py --cover-style editorial --cover-image <아트>")
    return 0


def cmd_ssot_pack(args):
    """--ssot-pack: data.json·archive.json SSOT 로 주제별 다각도 팩을 만들고 검증한다."""
    base = date.fromisoformat(args.date) if args.date else now().date()
    log = load_rejected_log(args.reject_path)
    print(reject_log_banner(log))
    if args.ssot_check:
        target = pathlib.Path(args.ssot_check)
        if not target.is_absolute() and not target.exists():
            target = HERE / args.ssot_check
        if not target.exists():
            print("[x] 팩 파일 없음: %s" % args.ssot_check)
            return 2
        pack = json.loads(target.read_text(encoding="utf-8"))
        data = json.loads(DATA_PATH.read_text(encoding="utf-8")) if DATA_PATH.exists() else {"items": []}
        archive_path = HERE / ARCHIVE_PATH
        archive = json.loads(archive_path.read_text(encoding="utf-8")) if archive_path.exists() else {"items": []}
        problems = ssot_pack_problems(pack, data, archive, log)
        print("팩 검증: %s · %d편" % (target.name, len(pack.get("pieces") or [])))
        for problem in problems:
            print("  [FAIL] %s" % problem)
        print("검증:", "통과" if not problems else "실패")
        return 0 if not problems else 1

    topics = [t.strip() for t in str(args.ssot_pack or "").split(",") if t.strip()]
    if not topics or topics == ["auto"] or topics == ["all"]:
        topics = list(SSOT_TOPIC_ORDER) if topics == ["all"] else ["sale"]
    unknown = [t for t in topics if t not in SSOT_TOPIC_LABELS]
    if unknown:
        print("[x] 모르는 주제: %s (가능: %s)" % (", ".join(unknown), ", ".join(SSOT_TOPIC_ORDER)))
        return 2
    angle_keys = [a.strip() for a in str(args.ssot_angles or "").split(",") if a.strip()]
    data = json.loads(DATA_PATH.read_text(encoding="utf-8")) if DATA_PATH.exists() else {"items": []}
    archive_path = HERE / ARCHIVE_PATH
    archive = json.loads(archive_path.read_text(encoding="utf-8")) if archive_path.exists() else {"items": []}
    pack = build_ssot_pack(topics, data, archive, base, limit=args.ssot_limit,
                           angle_keys=angle_keys, reject_log=log)
    problems = ssot_pack_problems(pack, data, archive, log)
    out = pathlib.Path(args.ssot_out) if args.ssot_out else HERE / ("ssot-pack-%s.json" % base.isoformat())
    out.parent.mkdir(parents=True, exist_ok=True)
    meta_path = out.parent / "meta.json"
    pack["pack_name"] = out.name
    pack["meta"] = {"path": "meta.json", "fields": ["recommended_slot", "growth_score", "growth_reason"],
                    "slots": GROWTH_SLOTS}
    out.write_text(json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8")
    (out.parent / "meta.json").write_text(
        json.dumps(ssot_meta_payload(pack), ensure_ascii=False, indent=2), encoding="utf-8")
    md_path = out.with_suffix(".md")
    md_path.write_text(ssot_pack_markdown(pack), encoding="utf-8")

    print("=" * 78)
    print("SSOT 다각도 팩 · %s · %s" % (base.isoformat(), ", ".join(SSOT_TOPIC_LABELS[t] for t in topics)))
    print("-" * 78)
    for topic in topics:
        info = (pack.get("topics") or {}).get(topic) or {}
        got = (pack.get("counts") or {}).get(topic) or {"reels": 0, "cards": 0}
        want = (pack.get("volume_rule") or {}).get(topic) or SSOT_VOLUME[topic]
        print("  %-14s 소재 %d건 · 릴스 %d/%d · 카드 %d/%d" % (
            SSOT_TOPIC_LABELS[topic], info.get("count") or 0,
            got["reels"], want["reels"], got["cards"], want["cards"]))
    for piece in pack.get("pieces") or []:
        print("  [%s] %-5s %-30s %s" % (
            piece["angle"], "릴스" if piece["format"] == "reel" else "카드",
            piece["title"], piece["caption"].splitlines()[0]))
        print("        → 슬롯 %s(%s) · 점수 %d · %s" % (
            piece["recommended_slot"], GROWTH_SLOTS.get(piece["recommended_slot"]),
            piece["growth_score"], piece["growth_reason"]))
        if piece.get("format") == "reel":
            print("        → 연출 %s(%s) · render_reels.py --template auto 가 이 값을 따른다" % (
                piece.get("reel_template"),
                (SSOT_REEL_TEMPLATE_SPEC.get(piece.get("reel_template")) or {}).get("label")))
    for row in pack.get("blocked") or []:
        print("  [제외] %s/%s — %s %s" % (row.get("topic"), row.get("angle") or "-",
                                        row.get("reason"), row.get("detail") or ""))
    print("-" * 78)
    for problem in problems:
        print("  [FAIL] %s" % problem)
    print("검증:", "통과" if not problems else "실패")
    print("저장: %s" % out)
    print("성장 스펙: %s (recommended_slot·growth_score·growth_reason)" % meta_path)
    print("검수표: %s" % md_path)
    print("다음: 발행 대기실 등록 → python3 render_cards.py --item-json %s --item-id <편 id>" % out.name)
    print("=" * 78)
    return 0 if not problems else 1


def cmd_caption_check(args):
    """캡션 검수 게이트를 실제 캡션 파일에 돌린다(첫 줄 검색어 · 저장 유도 · 종결어미 반복).

    텍스트 파일(caption.txt) 또는 팩 JSON(insta-pack: pieces/items 의 caption)을 받는다.
    팩 JSON 이면 편마다 **권장 첫 줄**도 같이 보여 준다.
    """
    target = pathlib.Path(args.caption_check)
    if not target.is_absolute() and not target.exists():
        target = HERE / args.caption_check
    if not target.exists():
        print("[x] 캡션 파일 없음: %s" % args.caption_check)
        return 2

    cases = []
    if target.suffix.lower() == ".json":
        data = json.loads(target.read_text(encoding="utf-8"))
        rows = data.get("pieces") or data.get("items") or ([data] if data.get("caption") else [])
        for row in rows:
            if not isinstance(row, dict):
                continue
            cases.append((str(row.get("id") or row.get("title") or "?"),
                          row.get("caption") or "", row))
    else:
        cases.append((target.name, target.read_text(encoding="utf-8"), None))

    fails = 0
    for label, text, row in cases:
        gate = caption_gate(text)
        problems = list(gate["problems"])
        if row is not None:
            # 팩 JSON 은 캡션 밖 문구(제목·부제·슬라이드·예고)도 같이 검사한다.
            problems += reader_dev_problems({key: value for key, value in row.items() if key != "caption"},
                                            "편 문구(%s)" % label)
        print("[%s] %s · 첫 줄: %s" % ("통과" if not problems else "실패", label,
                                     gate["first_line"][:44] or "-"))
        if problems:
            fails += 1
            for problem in problems:
                print("   - %s" % problem)
        if row is not None:
            suggested = caption_search_line(row)
            if suggested and suggested != gate["first_line"]:
                print("   권장 첫 줄: %s" % suggested)
    print("-" * 70)
    print("캡션 검수: %d건 중 %d건 통과 · %d건 실패" % (len(cases), len(cases) - fails, fails))
    print("규칙: 첫 줄=실제 검색어(해시태그 금지) · 저장 유도 1줄 필수 · 같은 종결어미 연속 금지")
    print("      · 개발·내부 용어(data.json·JSON·SSOT·스크립트·렌더·서버 등) 금지 — %s" % DEV_TERM_HINT)
    return 0 if fails == 0 else 1


def main():
    parser = argparse.ArgumentParser(description="헬로키티·산리오 신상 자동 수집 파이프라인")
    parser.add_argument("--apply", action="store_true", help="신규 항목을 data.json 에 병합하고 build.py·daily 초안까지 실행")
    parser.add_argument("--dry-run", action="store_true", help="수집만 수행(기본 동작과 동일). data.json 은 건드리지 않음")
    parser.add_argument("--daily", action="store_true", help="병합 없이 daily 초안만 생성")
    parser.add_argument("--date", help="기준일 YYYY-MM-DD (기본: 오늘)")
    parser.add_argument("--sources", help="쉼표 구분 소스 목록 "
                                          "(naver_news,google_news,x,naver_shopping,"
                                          "naver_shopping_store,google_news_store,naver_news_store,retail)")
    parser.add_argument("--limit", type=int, default=20, help="소스별 최대 수집 건수")
    parser.add_argument("--max-apply", type=int, default=8, help="--apply 시 최대 병합 건수")
    parser.add_argument("--domains", default="",
                        help="수집 영역 (쉼표 구분: sale,popup,fandom,global,bestseller / auto=GA4 비중 상위 / 기본: 전체)")
    parser.add_argument("--ga4-weights", metavar="FILE",
                        help="GA4 클릭·전환 비중 JSON 경로 (기본: ga4-weights.json / 없으면 기존 순서)")
    parser.add_argument("--weekly", action="store_true",
                        help="daily 초안에 주 1회 저장형 팩 섹션을 강제로 넣는다(기본: 토요일 자동)")
    parser.add_argument("--popup-scan", type=int, default=40,
                        help="팝플리 최신 팝업 상세 스캔 건수 (기본 40, 최대 120)")
    parser.add_argument("--no-retail", action="store_true", help="판매처 프로브 생략")
    parser.add_argument("--no-store-search", action="store_true",
                        help="판매처 보완 검색(naver_shopping_store·google_news_store·naver_news_store) 생략")
    parser.add_argument("--check-links", action="store_true", help="후보 링크 HTTP 상태 확인")
    parser.add_argument("--keep-duplicates", action="store_true", help="중복 제거 끄기(디버깅)")
    parser.add_argument("--timeout", type=float, default=15.0, help="HTTP 타임아웃(초)")
    parser.add_argument("--quiet", action="store_true", help="요약 출력 생략")
    parser.add_argument("--verify", action="store_true",
                        help="data.json 무결성·affiliate_links·인라인 폴백 일치 점검만 하고 끝냄")
    parser.add_argument("--sync-fallback", action="store_true",
                        help="data.json 을 index.html·card-generator.html 인라인 폴백에 재반영")
    parser.add_argument("--set-affiliate", nargs=3, metavar=("ITEM_ID", "CHANNEL", "URL"),
                        help="상품 하나에 제휴 직링크를 꽂는다 "
                             "(예: --set-affiliate seven-diary coupang https://link.coupang.com/a/XXXX)")
    parser.add_argument("--fill-images", action="store_true",
                        help="data.json 의 image 가 빈 항목을 네이버 썸네일·og:image 로 보완")
    parser.add_argument("--only", help="--fill-images 대상 id (쉼표 구분)")
    parser.add_argument("--hygiene", action="store_true",
                        help="기간 만료·가격 공백 위생 점검(보고서 생성)")
    parser.add_argument("--fix", action="store_true", help="--hygiene 결과 중 확인된 가격을 data.json 에 반영")
    parser.add_argument("--mark", action="store_true", help="--hygiene 결과 중 만료 항목에 expired 표시")
    parser.add_argument("--dm-sheet", action="store_true",
                        help="매니챗 키워드→직통 DM 매칭표(dm-keywords-<날짜>.json/md) 생성")
    parser.add_argument("--collab-plan", action="store_true",
                        help="팝업·콜라보 상품 세트 연결·특집 분할 점검표 생성")
    parser.add_argument("--curation-plan", action="store_true",
                        help="큐레이션 테마(사용 상황 묶음)·판매처 묶음 제목 경고·archive.json 누적 후보 점검표")
    parser.add_argument("--archive-plan", action="store_true",
                        help="archive.json 확정 스키마(12필드) 후보 JSON 생성 "
                             "(daily/YYYY-MM-DD-archive-candidates.json)")
    parser.add_argument("--archive-merge", action="store_true",
                        help="--archive-plan 후보 중 검증 통과분만 로컬 archive.json 에 append-only 병합"
                             "(같은 id 건너뜀 · 기존 항목 보존 · 백업 후 쓰기 · tools/build_archive.py 실행)")
    parser.add_argument("--from-collected", metavar="FILE",
                        help="--archive-plan 시 수집 큐(collected/YYYY-MM-DD.json)도 후보에 함께 넣는다")
    parser.add_argument("--ig-accounts", action="store_true",
                        help="인스타 핵심 계정 18곳 감시 명부(daily/YYYY-MM-DD-ig-accounts.md·json) 생성")
    parser.add_argument("--ig-plan", action="store_true",
                        help="인스타 18곳 회차 확인 절차·선별 기준·반영 경로(daily/YYYY-MM-DD-ig-plan.md) 생성")
    parser.add_argument("--ig-ingest", metavar="FILE",
                        help="브라우저로 확인한 인스타 게시물 JSON → collected/YYYY-MM-DD-ig.json "
                             "+ daily/YYYY-MM-DD-ig-archive-candidates.json (--apply 시 상품 data.json 병합)")
    parser.add_argument("--caption-check", metavar="FILE",
                        help="캡션 검수 게이트(첫 줄 검색어·저장 유도·종결어미 반복)를 "
                             "캡션 텍스트 파일이나 팩 JSON(insta-pack)에 돌린다")
    parser.add_argument("--creative-plan", action="store_true",
                        help="고반응 인스타·archive·data 소재 → 우리 상품 2차 창작 화보 기획표 생성 "
                             "(daily/YYYY-MM-DD-creative-plan.json·md)")
    parser.add_argument("--creative-limit", type=int, default=6,
                        help="--creative-plan 시드 수(기본 6)")
    parser.add_argument("--ssot-pack", nargs="?", const="auto", metavar="TOPIC",
                        help="data.json·archive.json SSOT 로 주제별 다각도 팩 생성 "
                             "(sale/popup/fandom/collab/meme/new/all · 기본 sale)")
    parser.add_argument("--ssot-angles", metavar="KEYS",
                        help="팩 생성 시 특정 컨셉만(쉼표 구분: visual,price,guide,pricetable,checklist)")
    parser.add_argument("--ssot-limit", type=int, default=SSOT_ITEMS_PER_TOPIC,
                        help="주제당 소재 수(기본 %d)" % SSOT_ITEMS_PER_TOPIC)
    parser.add_argument("--ssot-out", metavar="FILE", help="팩 JSON 출력 경로(기본 ssot-pack-<날짜>.json)")
    parser.add_argument("--ssot-check", metavar="FILE", help="만든 팩을 검증만 한다(물량·저장 CTA·6장·기각 패턴)")
    parser.add_argument("--reject-log", nargs="+", metavar="ID",
                        help="기각(드랍)한 콘텐츠 ID 를 rejected_log.json 에 누적 기록")
    parser.add_argument("--reject-reason", help="기각 사유(예: 가격 틀림, 실전 정보 부족)")
    parser.add_argument("--reject-pattern", help="피해야 할 패턴(쉼표 구분 키워드·톤)")
    parser.add_argument("--reject-kind", default="content", choices=list(REJECT_KINDS),
                        help="기각 종류: content(기본)/product/concept")
    parser.add_argument("--reject-topic", help="기각할 컨셉 주제(concept 일 때)")
    parser.add_argument("--reject-angle", help="기각할 컨셉 angle(concept 일 때)")
    parser.add_argument("--reject-code", default="", help="기각 사유 코드(%s)" % ", ".join(REJECT_REASON_CODES))
    parser.add_argument("--reject-date", help="기각 날짜 YYYY-MM-DD(기본 오늘)")
    parser.add_argument("--reject-source", default="cli", help="기록 출처(기본 cli · 발행 대기실은 waiting-room)")
    parser.add_argument("--reject-note", default="", help="기각 메모")
    parser.add_argument("--reject-list", action="store_true", help="기각 로그 조회")
    parser.add_argument("--reject-remove", nargs="+", metavar="ID", help="기각 로그에서 해제")
    parser.add_argument("--reject-path", metavar="FILE", help="기각 로그 경로(기본 rejected_log.json)")
    args = parser.parse_args()

    # 수집 없이 데이터만 다루는 경로 (제휴 직링크 운영용)
    if args.set_affiliate:
        return cmd_set_affiliate(*args.set_affiliate)
    if args.collab_plan:
        return cmd_collab_plan(args)
    if args.curation_plan:
        return cmd_curation_plan(args)
    if args.archive_plan or args.archive_merge:
        return cmd_archive_plan(args)
    if args.fill_images:
        return cmd_fill_images(args)
    if args.hygiene:
        return cmd_hygiene(args)
    if args.dm_sheet:
        return cmd_dm_sheet(args)
    if args.ig_accounts:
        return cmd_ig_accounts(args)
    if args.ig_plan:
        return cmd_ig_plan(args)
    if args.ig_ingest:
        return cmd_ig_ingest(args)
    if args.creative_plan:
        return cmd_creative_plan(args)
    if args.caption_check:
        return cmd_caption_check(args)
    if args.reject_list or args.reject_remove or args.reject_log:
        return cmd_reject_log(args)
    if args.ssot_pack or args.ssot_check:
        return cmd_ssot_pack(args)
    if args.sync_fallback:
        changed = sync_inline_fallback()
        print("인라인 폴백 갱신: %s" % (", ".join(changed) if changed else "변경 없음"))
        return 0
    if args.verify:
        return 0 if not verify_data() else 1

    try:
        return run(args)
    except KeyboardInterrupt:
        print("\n[!] 중단됨", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
