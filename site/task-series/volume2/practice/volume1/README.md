# 제1권 실습 (2026-12-31 로컬 검토판)

이 폴더를 독립된 작업 위치에 복사하고 시작 사본을 하나 더 남긴다. 원자료는 기존 공개 실습 ch02-cli/voter2026.csv의 MIT 합성 자료를 그대로 복사했다. 생성 코드는 make_voter2026.py(난수 seed 2026, 500행)이며 data/codebook-original.md가 변수 사전이다. 이전 300행 practice_survey.csv와 다른 자료이므로 143/157을 기대값으로 쓰지 않는다.

1. templates의 세 md 파일을 이 폴더 최상위에 복사한다. plan.md의 규칙을 읽는다.
2. 이 폴더에서 python3 --version과 파일 존재를 확인한다. Windows의 Python 런처는 python3 대신 py -3를 사용한다. Python 설치가 필요하며 추가 패키지는 없다.
3. python3 analyze.py를 실행한다. q1=-9 제외, 무가중 계산이다.
4. python3 verify.py로 별도 반복문 계산과 대조한다. 책 4.3절의 바이트 비교 명령으로 시작 사본의 CSV와 현재 CSV가 같은지도 확인한다.
5. python3 analyze.py --include-missing으로 오류 표를 만든 뒤 python3 verify.py output/q1-wrong.csv가 실패하는지 본다. 이 실패는 예상된 검사 통과다.
6. python3 analyze.py --variable q2 및 python3 verify.py output/q2.csv로 전이 과제를 한다.
7. verification.md에 실행 기록, 첫 5행 수기 계산, 해석 검토를 적고 handoff.md를 작성한다. Git은 책 5장의 실습 전용 저장소에서만 수행한다.

R 선택 경로는 이 폴더에서 Rscript analyze.R이다. base R만 사용하며 두 언어를 모두 배울 필요는 없다. 출력 열의 q1 값이 같은지 대조한다.

q1 대조값은 전체의 경우 500행 중 결측 19행, 유효 481행, 합계 1458, 평균 3.031이다. 남성은 243행 중 결측 10행, 유효 233행, 합계 718, 평균 3.082다. 여성은 257행 중 결측 9행, 유효 248행, 합계 740, 평균 2.984다.
기본 실행은 AI 호출이 아니다. examples/audit-cases.md는 편집자가 만든 설계 연습이며 실제 응답이나 로그가 아니다.

Python이나 Git을 설치할 수 없으면 소표본 수기 감사와 전후 사본 비교를 하고 부분 완료로 표시한다. 실제 AI 경로는 기존 계정에서만 선택적으로 수행하며 도구 로그, 제공 파일, 날짜, 표시 모델을 기록한다. 이번 새 판에서는 새 유료 모델 호출이나 인증 복구를 하지 않았다.
