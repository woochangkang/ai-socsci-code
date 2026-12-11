# ch03 — desc-table 스킬 튜토리얼

책 3.3의 기술통계 스킬이다. Rscript와 Git, 편집기가 필요하다. 계산에는 R 기본 패키지만 쓰며 AI 계정이 필요 없다. 스킬 자동 호출 시험에는 Claude Code와 계정이 필요하다.

## 준비와 실행

실습 저장소 루트에서 아래 명령을 실행한다. 기존 폴더를 덮지 않도록 새 이름을 쓴다.

```bash
mkdir -p ../skill-practice/data-raw ../skill-practice/.claude/skills/desc-table/scripts
cp ch01-git/practice_survey.csv ../skill-practice/data-raw/
cp ch03-desc-table/SKILL.md ../skill-practice/.claude/skills/desc-table/
cp ch03-desc-table/scripts/describe.R ../skill-practice/.claude/skills/desc-table/scripts/
cd ../skill-practice
Rscript .claude/skills/desc-table/scripts/describe.R data-raw/practice_survey.csv
```

성공하면 id·age·trust의 n은 각각 300, 평균은 150.50·49.79·3.21이며 gender를 제외했다고 출력한다. 표 행 비교 방법과 보존된 결과는 `runs/README.md`를 따른다. `starter/`의 CSV는 ch01-git의 원자료와 동일하며 SHA256SUMS로 확인한다. 이 자료는 합성 자료이고 원자료를 수정하지 않는다.

프로젝트 루트에서 Claude Code를 열어 `/desc-table` 직접 호출과 자연어 요청을 따로 시험한다. 설치 버전과 요청·응답·도구 호출 기록을 남긴다. 2026-12-11 공식 문서 확인: https://code.claude.com/docs/en/skills (최소 지원 버전 미명시).

`optional-survey-eda/`는 박스 3-2 고정 계산 부품이다. 절차서 전문은 포함하지 않는다. `../ch03-examples/vibe-coded/`는 읽고 비교하는 대조군이다. 원고 3.3.2와 3.5.4의 응답 전문·권한 처리 로그는 이번 개정에서 찾지 못했으며, 파일 재실행 검증과 응답 자기보고를 구별한다.
