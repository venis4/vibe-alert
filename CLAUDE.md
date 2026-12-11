# CLAUDE.md

이 파일은 Claude Code(claude.ai/code)가 이 저장소에서 작업할 때 참고하는 안내 문서입니다.

## 프로젝트 상태

`uv init --no-package`로 막 만든 uv 프로젝트이며, 설치 가능한 패키지가 아닙니다. 코드는 `main.py` 스텁뿐이고, 테스트·린터·포매터는 아직 설정되지 않았습니다.

## 환경

- Python 3.13 (`.python-version`에 고정), 가상환경은 `.venv`.
- uv로 관리: 의존성은 `pip install`이 아니라 `uv add <패키지>`로 추가해서 `pyproject.toml`과 `uv.lock`이 함께 갱신되게 한다.
- 의존성: `requests`(HTTP), `python-dotenv`(`.env` 파일에서 설정·비밀값 로드. `.env`는 git에 올리지 않는다).

## 명령어

- 실행: `uv run main.py`
- lockfile 기준으로 환경 동기화: `uv sync`
