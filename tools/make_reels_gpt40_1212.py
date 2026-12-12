#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/12 밈 편(pack-1212-gpt-40years-kitty)의 9:16 릴스(1080x1920, 12.8초) 생성기.

카드뉴스와 같은 밀크 화이트/핑크 톤을 세로 화면용으로 다시 그린 프레임 5장을 만들고
크로스페이드로 이어 12.8초 MP4 한 편으로 묶는다. 컷 길이는 12/12 확정값
(3.2초 간격 · 0.8초 페이드 → 한 장면 2.4초)을 그대로 쓴다.

실행
    python3 tools/make_reels_gpt40_1212.py
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_reels_1212 as mr  # noqa: E402
import render_cards as rc  # noqa: E402

PID = "pack-1212-gpt-40years-kitty"


def frames():
    return [
        mr.frame_cover("나이만 먹고\n취향은 그대로", "GPT가 그려준 내 40년 뒤 모습 · 키티 편",
                       "assets/items/prom-pudding-gpt40-walk.jpg", "밈·화제",
                       "인스타그램 @prom.pudding", fit="contain",
                       note="오늘의키티 · todaykitty.kr"),
        mr.frame_cover("겨울 스타벅스에\n줄 선 할미", "겨울 한정 컵, 산타 텀블러, 키티 키링",
                       "assets/items/prom-pudding-gpt40-starbucks.jpg", "밈·화제",
                       "사진 한 장이면 나오는 40년 뒤", fit="contain",
                       note="출처 · @prom.pudding"),
        mr.frame_cover("결국 미주 30년\n못 턴 할미", "테슬라·엔비디아·팔란티어 빨간 숫자",
                       "assets/items/prom-pudding-gpt40-stock.jpg", "밈·화제",
                       "아직 손해 안 봤다, 뺄 때까지만 모른다", fit="contain",
                       note="출처 · @prom.pudding"),
        mr.frame_memes("그림 속 그 컵,\n실물로 있다",
                       ["assets/items/sb-reusable-cup-1st-2nd-asiae.jpg",
                        "assets/items/sb-dante-tumbler.jpg"],
                       ["겨울 한정 리유저블 컵, 그린·핑크", "산타 마을 그린 스테인리스 텀블러",
                        "가방에 다는 키티 키링까지"],
                       "사진은 산리오 공식 굿즈 실물"),
        mr.frame_cta("40년 뒤에도 키티는 못 참지", "팔로우 + 댓글",
                     photos=["assets/items/cshop-tumbler-steel-350-kitty.jpg",
                             "assets/items/cshop-mug-ceramic-kitty.jpg"]),
    ]


def main() -> int:
    big, small, poster = mr.build(PID, frames())
    print(PID, big.stat().st_size, small.stat().st_size, poster.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
