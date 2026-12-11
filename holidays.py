"""2026년 한국 공휴일을 받아 와서 날짜와 한국어 이름을 출력하는 프로그램."""

import sys

import requests

# 공휴일 정보를 주는 무료 API 주소 (API 키가 필요 없음)
URL = "https://date.nager.at/api/v3/PublicHolidays/2026/KR"


def main():
    # 윈도우 터미널에서 한글이 깨지지 않도록 출력 인코딩을 UTF-8로 맞춘다
    sys.stdout.reconfigure(encoding="utf-8")

    # API에 요청을 보낸다 (10초 안에 응답이 없으면 포기)
    response = requests.get(URL, timeout=10)
    # 요청이 실패했으면(예: 404, 500) 여기서 오류를 낸다
    response.raise_for_status()

    # 응답(JSON)을 파이썬 리스트로 바꾼다
    holidays = response.json()

    print(f"2026년 한국 공휴일 ({len(holidays)}개)")
    print("-" * 30)
    for holiday in holidays:
        # date: 날짜, localName: 한국어 이름
        print(f"{holiday['date']}  {holiday['localName']}")


if __name__ == "__main__":
    main()
