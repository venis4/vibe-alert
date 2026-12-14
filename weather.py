"""서울의 현재 날씨(날씨 설명, 기온, 체감 온도, 습도)를 보여 주는 프로그램.

날씨 데이터: OpenWeather Current Weather API
API 키는 .env 파일의 OPENWEATHER_API_KEY에서 읽어 온다.
"""

import os
import sys
from functools import cache

import requests
from dotenv import load_dotenv

# 현재 날씨 API 주소
URL = "https://api.openweathermap.org/data/2.5/weather"

# 서울 시청 부근의 위도·경도
# (문서에 따르면 도시 이름으로 찾는 기능은 더 이상 관리되지 않아서 좌표를 쓴다)
SEOUL_LAT = 37.5665
SEOUL_LON = 126.9780


class WeatherError(Exception):
    """화면에 그대로 보여 줘도 되는 안내 문구를 담은 오류 (API 키가 들어 있지 않음)."""


@cache  # 한 번 가져온 날씨는 다시 요청하지 않는다
def get_weather():
    """서울의 현재 날씨를 (설명, 기온, 체감 온도, 습도)로 가져온다. 실패하면 WeatherError."""
    # .env 파일의 내용을 환경 변수로 불러온다
    load_dotenv()
    # 키를 꺼낸다. 없으면 빈 글자("")가 된다
    api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()

    # 키가 비어 있으면 안내 문구를 보여 준다
    if not api_key:
        raise WeatherError(
            "OpenWeather API 키가 없습니다.\n"
            "1. https://home.openweathermap.org/api_keys 에서 키를 복사하세요.\n"
            "2. 이 폴더의 .env 파일을 열고 아래처럼 = 뒤에 붙여 넣으세요.\n"
            "   OPENWEATHER_API_KEY=복사한키\n"
            "3. 파일을 저장하고 다시 실행하세요."
        )

    # 요청에 붙일 값들
    params = {
        "lat": SEOUL_LAT,
        "lon": SEOUL_LON,
        "appid": api_key,  # API 키
        "units": "metric",  # 섭씨 온도로 받기
        "lang": "kr",  # 날씨 설명을 한국어로 받기 (한국어 코드는 kr)
    }
    # requests의 오류 메시지에는 키가 들어간 주소가 찍히므로
    # 원래 오류는 감추고(from None) 안내 문구만 전달한다
    try:
        response = requests.get(URL, params=params, timeout=10)
    except requests.RequestException:
        raise WeatherError(
            "날씨 서버에 연결하지 못했습니다. 인터넷 연결을 확인하세요."
        ) from None

    # 401: 키가 틀렸거나 아직 활성화되지 않은 경우
    if response.status_code == 401:
        raise WeatherError(
            "API 키가 올바르지 않거나 아직 활성화되지 않았습니다.\n"
            "새로 만든 키는 활성화까지 몇십 분~몇 시간 걸릴 수 있습니다. 잠시 후 다시 해 보세요."
        )
    # 그 밖의 오류. raise_for_status() 대신 상태 코드만 직접 보여 준다
    if response.status_code != 200:
        raise WeatherError(f"날씨를 가져오지 못했습니다. (오류 코드: {response.status_code})")

    try:
        data = response.json()
        description = data["weather"][0]["description"]  # 날씨 설명 (예: 맑음)
        temp = data["main"]["temp"]  # 기온 (섭씨)
        feels_like = data["main"]["feels_like"]  # 체감 온도 (섭씨)
        humidity = data["main"]["humidity"]  # 습도 (%)
    except (ValueError, KeyError, IndexError, TypeError):
        raise WeatherError("날씨 서버의 응답을 해석하지 못했습니다.") from None

    return description, temp, feels_like, humidity


def get_weather_lines():
    """서울의 현재 날씨를 가져와서 출력할 줄 목록으로 만든다. 실패하면 WeatherError."""
    description, temp, feels_like, humidity = get_weather()
    try:
        return [
            f"날씨      : {description}",
            f"기온      : {temp:.1f}°C",
            f"체감 온도 : {feels_like:.1f}°C",
            f"습도      : {humidity}%",
        ]
    except (ValueError, TypeError):
        # 기온이 숫자가 아닌 경우
        raise WeatherError("날씨 서버의 응답을 해석하지 못했습니다.") from None


def main():
    # 윈도우 터미널에서 한글이 깨지지 않도록 출력 인코딩을 UTF-8로 맞춘다
    sys.stdout.reconfigure(encoding="utf-8")

    try:
        lines = get_weather_lines()
    except WeatherError as error:
        print(error)
        return

    print("서울의 현재 날씨")
    print("-" * 25)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
