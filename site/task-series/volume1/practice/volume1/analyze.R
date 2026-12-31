# 선택 경로: base R만 사용한다. volume1 폴더에서 Rscript analyze.R
d <- read.csv('data/voter2026.csv', fileEncoding='UTF-8')
stopifnot(nrow(d)==500, length(unique(d$id))==500)
stopifnot(all(d$q1 %in% c(-9,1:5)))
for (g in c('전체','남성','여성')) {
  x <- if (g=='전체') d$q1 else d$q1[d$gender==g]
  v <- x[x != -9]
  cat(g, 'total=',length(x), 'missing=',sum(x==-9), 'valid=',length(v),
      'sum=',sum(v), 'mean=',sprintf('%.3f',mean(v)), '\n')
}
