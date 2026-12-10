# PROGRESS

## 완료
- `R/01_gender.R` 작성: `data-raw/practice_survey.csv`의 gender 무가중 빈도표를 R 기본 함수로 집계
- `Rscript R/01_gender.R` 실행, `output/gender_counts.csv` 저장 (열 `gender,n`, 순서 남성·여성)
- 실행 결과: 남성 143, 여성 157, 합계 300

## 실행한 검증
- 코드 내 검사(실패 시 `stop()`으로 중단)
  - gender 결측(NA·빈 문자열): 0건
  - 남성·여성 이외의 값: 없음
  - 빈도 합계(300) = 자료 행 수(300)
- `git status --short`에서 `data-raw/` 변경 없음 확인 (새 항목은 `R/`, `output/`뿐)

## 다음 할 일
- 사람의 코드 검토: 아직 하지 않음
- git commit: 아직 하지 않음 (검토 후 사람이 진행)
