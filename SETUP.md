# 설치

## 공통
- Git
- 텍스트 편집기 또는 VS Code / Cursor
- (권장) Claude Code 또는 동등 CLI 에이전트

책의 각 명령 블록이 시작하는 폴더를 먼저 확인한다. `ai-socsci-code`는 clone한 저장소의 루트이며, `skill-practice`와 `writer-critic-practice`는 그 옆에 따로 만든 폴더다. 이미 같은 이름의 연습 폴더가 있으면 새 이름을 사용한다.

```bash
git --version
python3 --version
Rscript --version
```

`python3`는 **3.10 이상**이어야 한다. macOS 시스템의 3.9가 잡히면 [Python 공식 설치](https://www.python.org/downloads/) 후 새 터미널에서 다시 확인한다. R은 [CRAN 설치 안내](https://cran.r-project.org/)를 따른다. Git 이름·전자우편은 제1권의 준비 단계에서 설정한다. 버전 검사 실패를 스크립트 실패와 구별한다.

## R 경로 (ch01, ch03, ch05, ch07)
- R 4.x
- 패키지: tidyverse, readr, dplyr; (선택) irr

3장 기본 기술통계는 추가 R 패키지가 필요 없다. 5장 R 대안과 7장 모의실습에 필요한 패키지는 다음과 같이 설치한다. 터미널에서 실행하며 인터넷 연결이 필요하다. R이 개인 라이브러리 생성 여부를 물으면 생성하고 다시 실행한다.

```bash
Rscript -e 'install.packages(c("readr", "dplyr", "irr"), repos="https://cloud.r-project.org")'
```

`irr` 없이 7장이 정확도만 출력했다면 κ까지 확인한 것으로 기록하지 않는다. 패키지 설치 실패는 로그를 읽어 해결한 뒤 실습을 다시 실행한다. R 경로 대신 5장의 Python 모의실습을 선택하면 추가 패키지는 필요 없다.

## Python 경로 (ch04, ch05, ch06)
- Python 3.10+
- 선택: `pip install anthropic` (ch04 --live)

## API 비용
- 기본 실습은 모의 모드로 **무료**
- `--live` 및 본인 LLM 연동 시에만 과금 — 각 폴더 README 참고

6장 합성 초록 추출도 계정 없이 실행한다. Zotero 연결·NotebookLM 로그인/업로드·실제 LLM 호출은 별도 선택 실습이며, 공개 모의실습 성공으로 그 동작까지 검증됐다고 쓰지 않는다. `uv`를 쓰는 선택 경로는 [공식 설치 안내](https://docs.astral.sh/uv/getting-started/installation/)를 따르고 `uv --version`을 먼저 확인한다. Zotero MCP는 Python 3.11 이상을 요구한다. `uv tool` 설치 뒤 명령이 보이지 않으면 설치 메시지의 실행 파일 디렉터리를 PATH에 추가하고 새 터미널에서 확인한다.

## 복사와 결과 판정

웹의 코드 복사 버튼은 입력 명령·파일 내용을 복사한다. 출력 상자는 예상값과 비교하는 자료다. PDF의 긴 파일 내용에는 조판용 줄 접기 표시가 포함될 수 있으므로 파일 전문은 웹 또는 저장소 원본을 사용한다. 셸 명령 끝의 `\`는 다음 줄과 연결한다는 뜻이므로 함께 복사한다.

`diff`의 빈 출력은 같은 파일이라는 뜻이다. 반면 API 응답의 정상 코드나 프로그램 종료만으로 성공을 판정하지 않는다. 각 장의 행 수·값·파일 존재·게이트 기록을 함께 확인한다.

## OS
- 2026-12-11 독자 순서 검증: macOS 27.2.1, Python 3.11.15, R 4.5.1.
- Linux·Windows/WSL2는 이번 검증에서 실행하지 않았다. 셸·경로·체크섬 명령 차이를 확인해야 한다.
