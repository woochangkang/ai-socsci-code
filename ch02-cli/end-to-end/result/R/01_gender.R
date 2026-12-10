# 성별 무가중 빈도표: data-raw/practice_survey.csv -> output/gender_counts.csv
# 원자료는 읽기만 한다. R 기본 함수만 사용한다.

survey <- read.csv("data-raw/practice_survey.csv",
                   fileEncoding = "UTF-8", stringsAsFactors = FALSE)

allowed <- c("남성", "여성")
gender <- survey$gender

# 검사 1: 결측(NA 또는 빈 문자열)이 없어야 한다.
n_missing <- sum(is.na(gender) | trimws(gender) == "")
if (n_missing > 0) {
  stop(sprintf("gender 결측 %d건: 중단", n_missing))
}

# 검사 2: 허용값(남성, 여성) 이외의 값이 없어야 한다.
bad <- setdiff(unique(gender), allowed)
if (length(bad) > 0) {
  stop(sprintf("gender 허용값 외 값: %s", paste(bad, collapse = ", ")))
}

counts <- table(factor(gender, levels = allowed))
result <- data.frame(gender = names(counts), n = as.integer(counts))

# 검사 3: 빈도 합계가 자료 행 수와 같아야 한다.
if (sum(result$n) != nrow(survey)) {
  stop(sprintf("빈도 합계 %d != 행 수 %d", sum(result$n), nrow(survey)))
}

write.csv(result, "output/gender_counts.csv",
          row.names = FALSE, fileEncoding = "UTF-8")

print(result)
cat(sprintf("행 수 %d, 빈도 합계 %d, 결측 %d건, 허용값 외 값 없음\n",
            nrow(survey), sum(result$n), n_missing))
