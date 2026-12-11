# 회차 비교 파일 (3.3.1의 5단계)

같은 요청을 에이전트에 세 번 넣어 표가 같은지 확인한 기록이다. 각 회차의 응답에서
**표 행만** 뽑아 저장했다 — 서술 문장은 회차마다 다르고, 대조 대상은 표이기 때문이다.

## 계정 없이 저장된 결과 비교

저장소 루트에서 다음을 실행한다. 새 모델 호출은 하지 않는다.

```bash
cd ch03-desc-table/runs
diff run1.txt run2.txt
md5 run1.txt run2.txt
```

`diff`의 출력이 없고 두 값이 `b96ab80f76f763e98cdf5074622a5c04`이면 저장된 표 비교에 성공했다. `md5`는 macOS 명령이다. Linux에서는 `md5sum run1.txt run2.txt`로 같은 값을 비교할 수 있지만 Linux 실행은 이번 검증 범위가 아니다.

## 선택: 새 모델 응답의 표 추출

다음 명령은 Claude Code 로그인과 사용 비용 확인이 필요한 별도 경로다. 설치된 프로젝트 스킬과 입력 CSV가 있는 **skill-practice 루트**에서 실행한다. 위 runs 폴더에서 실행하지 않는다. 추출 방법의 예는 다음과 같다.

```bash
claude -p "data-raw에 설문 자료 들어왔는데 변수별로 정리 좀 해줘" | grep -E "^\| " > run1.txt
```

`grep`이 `| `로 시작하는 줄만 남기므로 구분선(`|---|---|`)과 "제외한 열" 안내는
빠진다. 그래서 이 파일들의 체크섬은 `describe.R`의 **원출력** 체크섬과 다르다.
같은 추출을 원출력에 적용하면 일치한다. 다음은 다시 **ch03-desc-table/runs** 폴더에서 실행하는 macOS 명령이다.

```bash
Rscript ../scripts/describe.R ../../ch01-git/practice_survey.csv | grep -E "^\| " | md5
# b96ab80f76f763e98cdf5074622a5c04  ← run1.txt · run2.txt 와 같은 값
```

본문 3.3.1의 5단계에 실린 md5가 이 값이다.
