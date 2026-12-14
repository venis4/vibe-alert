"""날씨, 환율, 다음 공휴일, 알림을 한 화면에 보여 주는 아침 알리미."""

import os
import sys
from datetime import date

import requests
from dotenv import load_dotenv

from exchange import get_rate, get_rate_lines, to_korean_date
from holidays import find_next_holiday
from weather import WeatherError, get_weather, get_weather_lines

# .env에 TARGET_USD_RATE가 없을 때 쓰는 기준 환율 (원)
DEFAULT_TARGET_USD_RATE = 1350


def get_holiday_lines(today):
    """다음 공휴일과 남은 날짜를 출력할 줄 목록으로 만든다."""
    found = find_next_holiday(today)
    if found is None:
        return ["예정된 공휴일 정보가 없습니다."]

    holiday_date, name = found
    days_left = (holiday_date - today).days
    remaining = "오늘입니다!" if days_left == 0 else f"{days_left}일 남았습니다."
    return [f"{to_korean_date(holiday_date.isoformat())} {name}", remaining]


def get_rate_alert():
    """달러 환율이 기준 이하이면 안내 문구를, 아니면 None을 돌려준다."""
    load_dotenv()
    text = os.getenv("TARGET_USD_RATE", "").strip()
    try:
        # "1,350"처럼 쉼표를 넣어 적어도 읽을 수 있게 한다
        target = float(text.replace(",", "")) if text else DEFAULT_TARGET_USD_RATE
    except ValueError:
        return "TARGET_USD_RATE 값이 숫자가 아닙니다. .env 파일을 확인하세요."

    try:
        rate, _ = get_rate("USD")
        is_low = rate <= target
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return "환율을 확인하지 못해 환전 알림을 건너뜁니다."

    if not is_low:
        return None
    # 1350.0은 "1,350"으로, 1350.5는 "1,350.5"로 보여 준다
    shown = f"{target:,.2f}".rstrip("0").rstrip(".")
    return f"달러 환율이 {shown}원 이하입니다. 환전하기 좋은 때입니다!"


def get_umbrella_alert():
    """날씨 설명에 비나 눈이 있으면 안내 문구를, 아니면 None을 돌려준다."""
    try:
        description = get_weather()[0]
        is_wet = "비" in description or "눈" in description
    except (WeatherError, TypeError):
        return "날씨를 확인하지 못해 우산 알림을 건너뜁니다."

    return "우산을 챙기세요!" if is_wet else None


def get_alert_lines():
    """알림 문구를 모은다. 한쪽 확인에 실패해도 다른 쪽은 알려 준다."""
    alerts = [get_rate_alert(), get_umbrella_alert()]
    return [alert for alert in alerts if alert] or ["오늘은 알림이 없습니다."]


def show_section(title, get_lines):
    """구역 하나를 출력한다. 실패해도 안내만 하고 다음 구역으로 넘어간다."""
    print()
    print(f"[{title}]")
    try:
        lines = get_lines()
    except WeatherError as error:
        print(error)
    except (ValueError, KeyError, TypeError):
        # 응답이 JSON이 아니거나 예상한 항목이 없는 경우
        print("서버의 응답을 해석하지 못했습니다.")
    except requests.RequestException:
        print("정보를 가져오지 못했습니다. 인터넷 연결이나 서버 상태를 확인하세요.")
    else:
        print("\n".join(lines))


def main():
    # 윈도우 터미널에서 한글이 깨지지 않도록 출력 인코딩을 UTF-8로 맞춘다
    sys.stdout.reconfigure(encoding="utf-8")

    today = date.today()
    print(f"=== 아침 알리미 ({to_korean_date(today.isoformat())}) ===")

    show_section("날씨", get_weather_lines)
    show_section("환율", get_rate_lines)
    show_section("다음 공휴일", lambda: get_holiday_lines(today))
    show_section("알림", get_alert_lines)


if __name__ == "__main__":
    main()
