"""미국 달러, 유로, 일본 엔이 각각 몇 원인지 보여 주는 프로그램.

환율 데이터: Frankfurter (frankfurter.dev) - API 키가 필요 없는 무료 서비스
"""

import sys
from datetime import date
from functools import cache

import requests

# Frankfurter API 기본 주소
API = "https://api.frankfurter.dev"

# 가져올 통화 목록: (통화 코드, 한국어 이름, 기준 단위)
# 엔화는 우리나라에서 보통 100엔 기준으로 말하므로 단위를 100으로 둔다
CURRENCIES = [
    ("USD", "달러", 1),
    ("EUR", "유로", 1),
    ("JPY", "엔", 100),
]


@cache  # 한 번 가져온 환율은 다시 요청하지 않는다
def get_rate(code):
    """통화 1단위가 몇 원인지와 그 환율의 날짜를 가져온다."""
    # 예: https://api.frankfurter.dev/v2/rate/USD/KRW
    response = requests.get(f"{API}/v2/rate/{code}/KRW", timeout=10)
    # 요청이 실패했으면(예: 404, 500) 여기서 오류를 낸다
    response.raise_for_status()
    data = response.json()
    # data 예시: {"date": "2026-12-11", "base": "USD", "quote": "KRW", "rate": 1380.5}
    return data["rate"], data["date"]


def to_korean_date(text):
    """'2026-12-11' 같은 글자를 '2026년 12월 11일'로 바꾼다."""
    d = date.fromisoformat(text)
    return f"{d.year}년 {d.month}월 {d.day}일"


def get_rate_lines():
    """통화별 환율을 가져와서 출력할 줄 목록으로 만든다."""
    lines = []
    for code, name, unit in CURRENCIES:
        rate, rate_date = get_rate(code)
        # 기준 단위만큼 곱한다 (엔화는 1엔 환율 × 100)
        won = rate * unit
        # :,.2f → 천 단위 쉼표 + 소수점 둘째 자리까지
        # 예: "  1달러 (USD) =   1,322.37원  [2026년 12월 11일 기준]"
        label = f"{unit}{name} ({code})"
        lines.append(f"{label:>12} = {won:>9,.2f}원  [{to_korean_date(rate_date)} 기준]")
    lines.append("환율 출처: Frankfurter (frankfurter.dev)")
    return lines


def main():
    # 윈도우 터미널에서 한글이 깨지지 않도록 출력 인코딩을 UTF-8로 맞춘다
    sys.stdout.reconfigure(encoding="utf-8")

    # 환율을 모두 가져온 뒤에 출력한다
    lines = get_rate_lines()

    print("오늘의 원화 환율")
    print("-" * 40)
    print("\n".join(lines[:-1]))
    print("-" * 40)
    print(lines[-1])


if __name__ == "__main__":
    main()
