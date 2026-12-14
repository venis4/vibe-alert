# CLAUDE.md

이 파일은 Claude Code(claude.ai/code)가 이 저장소에서 작업할 때 참고하는 안내 문서입니다.

## 프로젝트 상태

`uv init --no-package`로 만든 uv 프로젝트이며, 설치 가능한 패키지가 아닙니다. 공개 REST API를 호출해 결과를 출력하는 독립 스크립트들로 이루어져 있습니다. 테스트·린터·포매터는 아직 설정되지 않았습니다.

## 스크립트

`holidays.py`·`exchange.py`·`weather.py`는 서로 의존하지 않고 따로 실행되며, `main.py`가 세 파일의 함수를 가져다 쓴다.

| 파일 | 하는 일 | API | 키 |
|---|---|---|---|
| `holidays.py` | 2026년 한국 공휴일 날짜·한국어 이름 출력 | Nager.Date `/api/v3/PublicHolidays/2026/KR` | 필요 없음 |
| `exchange.py` | USD·EUR·JPY(100엔 기준) 원화 환율과 기준일 출력 | Frankfurter `/v2/rate/{통화}/KRW` | 필요 없음 |
| `weather.py` | 서울 현재 날씨(설명·기온·체감 온도·습도) 출력 | OpenWeather `/data/2.5/weather` | `OPENWEATHER_API_KEY` |
| `main.py` | 아침 알리미: 날씨·환율·다음 공휴일(남은 날짜)·알림(환전, 우산)을 한 화면에 출력. 한 구역이 실패해도 나머지는 출력. 환전 기준은 `.env`의 `TARGET_USD_RATE`(없으면 1,350원) | 위 세 API | 위와 같음 |

API별 주의점:

- Frankfurter: v1은 폐기 예정이므로 v2를 쓴다. 출처 표기("Frankfurter (frankfurter.dev)")를 권장한다.
- OpenWeather: 도시 이름 검색은 지원이 중단되어 위도·경도(서울 37.5665, 126.9780)로 요청한다. 섭씨는 `units=metric`, 한국어는 `lang=kr`(`ko` 아님).
- OpenWeather 요청 URL에는 키가 들어가므로 `raise_for_status()`처럼 URL을 출력하는 오류 처리를 쓰지 않고 상태 코드만 보여 준다. 키가 없거나 401이면 한국어 안내 문구를 출력한다.

## 코드 관례

- 윈도우 터미널에서 한글이 깨지지 않도록 `main()` 시작에서 `sys.stdout.reconfigure(encoding="utf-8")`을 호출한다.
- HTTP 요청에는 `timeout=10`을 준다.

## 환경

- Python 3.13 (`.python-version`에 고정), 가상환경은 `.venv`.
- uv로 관리: 의존성은 `pip install`이 아니라 `uv add <패키지>`로 추가해서 `pyproject.toml`과 `uv.lock`이 함께 갱신되게 한다.
- 의존성: `requests`(HTTP), `python-dotenv`(`.env` 파일에서 설정·비밀값 로드).

## 비밀값

- API 키는 `.env`에 두고 `python-dotenv`로 읽는다. `.env`는 `.gitignore`에 들어 있어 git에 올라가지 않는다.
- 필요한 환경 변수는 `.env.example`에 값 없이 적어 둔다. 새 키가 필요해지면 `.env.example`도 함께 갱신한다.

## 명령어

- 실행: `uv run main.py`, `uv run holidays.py`, `uv run exchange.py`, `uv run weather.py`
- lockfile 기준으로 환경 동기화: `uv sync`

## Git

- 원격 저장소: `origin` → https://github.com/venis4/alert (비공개), 브랜치 `master`.
