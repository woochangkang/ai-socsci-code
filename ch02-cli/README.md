# ch02 — CLI / CLAUDE.md 자료

- `voter2026.csv`, `codebook.md`: 2.4.1 예시가 가리키는 실재 파일
- `CLAUDE.md.example`, `PROGRESS.md.example`: 템플릿. 2.4.1을 따라 쓰려면 프로젝트 루트의 `CLAUDE.md`로 복사하고, `codebook.md`는 `docs/codebook.md`, `voter2026.csv`는 `data-raw/voter2026.csv`에 둔다. 기존 파일이 있으면 새 연습 폴더를 사용한다.
- [`path-demo/`](path-demo/README.md): 2.1.2 상대 경로 연습의 실제 출력 기록.
- 2.1.2의 "실습 준비" 단락이 `end-to-end/starter/`를 홈 폴더의 `ch02-practice/`로 복사하는 명령을 안내한다. 2.2.2의 권한 따라 하기는 `voter2026.csv` 사본만 둔 별도 폴더 `ch02-permission-test/`에서 한다.
- [`end-to-end/`](end-to-end/README.md): 2.2.3의 실제 두 턴 사례. 1장의 합성 설문 자료로 계획 → R 코드 작성·실행 → 검증 → 인계 문서 작성까지 수행한 지시·응답과 산출물을 보존한다. AI 계정 없이 `python3 end-to-end/reproduce.py`로 저장된 결과를 재현할 수 있다.

2.4.1의 `voter2026.csv`는 자기 자료로 바꿔도 된다. 반면 `end-to-end/`의 합성 자료와 캡처는 2.2.3의 실측 수치에 연결되므로 교체하지 않는다. 새 AI 실행은 문장과 코드가 달라질 수 있다.

예상 시간: 템플릿 실습 45–60분. 실제 사례의 준비·검토 시간은 별도다.
