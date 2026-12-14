# 아침 알리미 (alert)

서울 날씨, 원화 환율, 다음 공휴일, 알림을 터미널 한 화면에 보여 주는 파이썬 프로그램입니다. 공개 REST API를 호출해서 결과를 출력합니다.

## 주요 기능

`main.py`를 실행하면 다음 네 구역이 차례로 출력됩니다.

| 구역 | 내용 |
|---|---|
| 날씨 | 서울의 현재 날씨 설명, 기온, 체감 온도, 습도 |
| 환율 | 1달러, 1유로, 100엔의 원화 환율과 기준일 |
| 다음 공휴일 | 가장 가까운 한국 공휴일과 남은 날짜 (올해 남은 공휴일이 없으면 내년에서 찾음) |
| 알림 | 환전 알림(달러 환율이 기준 이하), 우산 알림(비 또는 눈) |

한 구역에서 정보를 가져오지 못해도 나머지 구역은 계속 출력됩니다.

## 준비물

- [uv](https://docs.astral.sh/uv/)
- Python 3.13 (없으면 uv가 내려받습니다)
- [OpenWeather API 키](https://home.openweathermap.org/api_keys) (날씨와 우산 알림에 필요)

환율과 공휴일은 API 키 없이 동작합니다.

## 설치와 설정

1. 이 저장소를 내려받고 폴더로 이동합니다.
2. 필요한 패키지를 설치합니다.

   ```bash
   uv sync
   ```

3. `.env.example` 파일을 복사해서 이름을 `.env`로 바꾸고 값을 채웁니다.

   | 이름 | 설명 |
   |---|---|
   | `OPENWEATHER_API_KEY` | OpenWeather에서 발급받은 API 키 |
   | `TARGET_USD_RATE` | 환전 알림 기준 환율(원). 비워 두면 1350원 |

`.env`에는 비밀값이 들어가므로 git에 올리지 마세요. 이 저장소의 `.gitignore`에 이미 제외돼 있습니다. 새로 발급한 OpenWeather 키는 활성화까지 시간이 걸릴 수 있습니다.

## 실행

```bash
uv run main.py
```

구역별 스크립트를 따로 실행할 수도 있습니다.

| 명령어 | 하는 일 |
|---|---|
| `uv run weather.py` | 서울의 현재 날씨 출력 |
| `uv run exchange.py` | 달러, 유로, 엔 환율 출력 |
| `uv run holidays.py` | 2026년 한국 공휴일 목록 출력 (서버의 JSON 원문도 함께 출력) |

## 학습용 예제

아침 알리미와는 별개인, HTTP의 동작을 살펴보는 예제입니다.

| 명령어 | 하는 일 |
|---|---|
| `uv run mini_webserver.py` | `http://127.0.0.1:8000`에서 인사말을 돌려주는 작은 웹서버 (종료: Ctrl+C) |
| `uv run mini_webclient.py` | 소켓으로 `cafe.naver.com`에 GET 요청을 보내고 응답 원문을 출력 |

## 사용한 API

| API | 용도 |
|---|---|
| [OpenWeather](https://openweathermap.org/) | 현재 날씨 |
| [Frankfurter](https://frankfurter.dev/) | 환율 |
| [Nager.Date](https://date.nager.at/) | 공휴일 |
