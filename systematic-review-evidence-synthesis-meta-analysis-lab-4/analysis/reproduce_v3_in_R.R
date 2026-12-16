# Independent future R implementation; NOT executed in the build environment.
# Run from lab root, after installing metafor.
library(metafor)
w <- read.csv("data/public_writing_to_learn.csv")
fit <- rma(yi=yi, vi=vi, data=w, method="REML", test="adhoc")
print(fit)
stopifnot(abs(as.numeric(coef(fit)) - .2219286217) < 1e-5)
stopifnot(abs(fit$tau2 - .0499386743) < 1e-5)
eg <- lm(I(yi/sqrt(vi)) ~ I(1/sqrt(vi)), data=w)
print(summary(eg))
stopifnot(abs(coef(eg)[1] - 1.3096222503) < 1e-5)
grid <- expand.grid(k=c(0,5,10,20,30,40,60,80,100),hyp=c(0,-.1,-.2))
for (i in seq_len(nrow(grid))) {
 k <- grid$k[i]; h <- grid$hyp[i]
 f <- rma(yi=c(w$yi,rep(h,k)),vi=c(w$vi,rep(median(w$vi),k)),method="REML",test="adhoc")
 print(c(k=k,h=h,mean=coef(f),lo=f$ci.lb,hi=f$ci.ub))
}
