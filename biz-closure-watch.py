#!/usr/bin/env python3
"""거래처 폐업·휴업 변동 감시 — 거래처 사업자번호를 정기적으로 조회해 지난 실행 대비 상태가 바뀐 거래처만 알려 줍니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
