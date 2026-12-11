# ch04 — writer-critic 루프

Python 3.10+로 실행한다. 기본은 API 없는 모의 모드이며 고정 반론을 출력한다. 모의 개정은 원문 문장을 수정하지 않고 수용된 반론만 메모로 붙인다. 실제 개선 성능의 증거가 아니다.

## 게이트와 두 라운드

저장소 루트에서 새 사본을 만들고 그 사본을 Git 저장소로 초기화한다. 기존 같은 이름의 폴더가 있다면 새 이름을 두 경로에 함께 적용한다. Git 사용자 정보 오류는 제1권의 이름·전자우편 설정을 마친 뒤 해결한다.

```bash
cp -R ch04-writer-critic ../writer-critic-practice
cd ../writer-critic-practice
git init
git add README.md sample prompts scripts
git commit -m "Start writer-critic practice"
```

기본 초안은 `sample/intro_v0.md`다. 자기 초안으로 바꾸려면 이 사본의 파일을 편집한다. 아래는 같은 사본 폴더에서 이어서 실행한다.

```bash
python3 scripts/run_loop.py --round 1 --output-dir output
# output/round1_gate.md의 모든 반론 끝에 [수용] 또는 [기각: 사유] 하나를 적는다.
python3 scripts/run_loop.py --round 1 --output-dir output \
  --gate-file output/round1_gate.md
# 수용 항목이 있어 개정본이 생긴 경우만 다음 라운드로 간다.
python3 scripts/run_loop.py --round 2 \
  --draft output/round1_revision.md --output-dir output
# round2_gate.md를 편집한다.
python3 scripts/run_loop.py --round 2 \
  --draft output/round1_revision.md --output-dir output \
  --gate-file output/round2_gate.md
git add output
git commit -m "Record writer-critic decisions"
cd ../ai-socsci-code
```

게이트 없이는 개정하지 않는다. 전부 기각하면 개정본 없이 종료하고 판정을 decisions 파일에 남긴다. 누락·중복·상충 표시, 반론 변경, 없는 파일은 오류다. 적용 시에는 보존된 반론을 사용한다. 스크립트가 커밋하지는 않으며 개정본 재사용·덮어쓰기를 막으므로 재실험은 새 `--output-dir`에서 한다. 이 예제는 최대 2라운드를 허용한다.

## 선택: 실제 API

`anthropic` SDK를 설치하고 ANTHROPIC_API_KEY를 환경에 설정한다. 키는 파일·원고·로그에 기록하지 않는다. 계정에서 사용 가능한 모델 ID를 `--model` 또는 `ANTHROPIC_MODEL`로 지정하고 각 명령에 `--live`를 붙인다. SDK의 Messages API를 사용한다. 공식 API 문서는 2026-12-11 확인했으나 유료 실호출과 SDK 버전별 호환성은 이번 개정에서 미검증이다: https://platform.claude.com/docs/en/api/messages

실제 응답도 항목마다 한 줄이어야 한다. 형식이 어긋나면 게이트가 실패하며 자동 수용하지 않는다. 원문, 프롬프트, 모델 ID, 실행 날짜와 비용을 별도 기록한다.

## 회귀검사

```bash
python3 scripts/test_run_loop.py
```

게이트 없음·전부 기각·혼합·불완전/상충 표시·반론 변경·덮어쓰기·2라운드 입력 보존을 검사한다.
