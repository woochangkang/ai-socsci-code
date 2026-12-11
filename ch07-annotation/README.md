# ch07 — annotation 연습

책 7장의 **문법**(코드북·골든셋·κ·혼동행렬)을 소표본으로 연습한다.

## 중요
- `sample/bills_sample.csv`는 합성·예시 라벨이다.
- 본문 7.7의 실측 수치를 이 파일로 "재현"했다고 쓰지 말 것.
- 실제 의안 전수·RA 골든셋은 공개 repo에 포함하지 않았다.

## 실행

R과 `readr`, `dplyr`가 필요하다. κ도 계산하려면 `irr`를 설치한다. 설치 명령은 루트의 `SETUP.md`에 있다. 아래는 저장소 루트에서 시작한다.
```bash
cd ch07-annotation
Rscript scripts/agreement_demo.R
cd ..
# figures (optional; needs book figures pipeline inputs — script may be illustrative)
# Rscript make_figures.R
```

정확도 0.750, 혼동표 합계 20·대각선 합계 15를 확인한다. `irr`가 있으면 비가중 Cohen의 κ 0.620도 출력한다. 없으면 안내와 함께 정확도·혼동표만 나오므로 κ 계산 완료로 기록하지 않는다. 결과는 터미널에만 출력된다. 패키지 오류는 설치 후 같은 명령을 다시 실행한다.

예상 시간: 90분(코드북 작성 포함 시 반나절). 실제 API 수집·인간 코딩·모델 비교·봉인 평가에는 별도 자료·계정·구현이 필요하다.
