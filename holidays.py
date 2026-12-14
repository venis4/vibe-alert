"""2026년 한국 공휴일을 받아 와서 날짜와 한국어 이름을 출력하는 프로그램."""

import sys
from datetime import date

import requests

# 공휴일 정보를 주는 무료 API 주소 (API 키가 필요 없음). {year} 자리에 연도가 들어간다
URL = "https://date.nager.at/api/v3/PublicHolidays/{year}/KR"


def request_holidays(year):
    """해당 연도의 공휴일을 요청하고 응답을 그대로 돌려준다."""
    # API에 요청을 보낸다 (10초 안에 응답이 없으면 포기)
    response = requests.get(URL.format(year=year), timeout=10)
    # 요청이 실패했으면(예: 404, 500) 여기서 오류를 낸다
    response.raise_for_status()
    return response


def find_next_holiday(today):
    """오늘을 포함해 가장 가까운 공휴일의 (날짜, 이름)을 찾는다. 없으면 None."""
    # 올해 남은 공휴일이 없으면(연말) 내년 목록에서 찾는다
    for year in (today.year, today.year + 1):
        holidays = request_holidays(year).json()
        upcoming = [h for h in holidays if date.fromisoformat(h["date"]) >= today]
        if upcoming:
            # "YYYY-MM-DD" 글자는 가장 작은 것이 가장 빠른 날짜다
            first = min(h["date"] for h in upcoming)
            # 같은 날에 공휴일이 겹칠 수 있으므로 이름을 모두 모은다
            names = [h["localName"] for h in upcoming if h["date"] == first]
            return date.fromisoformat(first), ", ".join(names)
    return None


def main():
    # 윈도우 터미널에서 한글이 깨지지 않도록 출력 인코딩을 UTF-8로 맞춘다
    sys.stdout.reconfigure(encoding="utf-8")

    response = request_holidays(2026)

    # 서버에서 응답한 json 문자열
    print(response.text)

    # 응답(JSON)을 파이썬 리스트로 바꾼다
    holidays = response.json()

    print(f"2026년 한국 공휴일 ({len(holidays)}개)")
    print("-" * 30)
    for holiday in holidays:
        # date: 날짜, localName: 한국어 이름
        print(f"{holiday['date']}  {holiday['localName']}")


if __name__ == "__main__":
    main()
