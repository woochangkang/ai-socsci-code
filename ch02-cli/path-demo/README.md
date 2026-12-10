# 2.1.2 상대 경로 실측

2026-11-07 macOS bash에서 실행. 자료는 ../../ch01-git/practice_survey.csv의 사본(합성 자료).
01: 프로젝트 루트에서 `head -n 3 data-raw/practice_survey.csv`
02: R/에서 같은 명령(실패)
03: R/에서 `head -n 3 ../data-raw/practice_survey.csv`(성공)

출력 파일은 stdout과 stderr를 그대로 보존. 데이터 자체는 수정하지 않았다.
