# Future independent R/metafor verification; NOT executed in build environment.
# Run from lab root, after running build_v4.py and installing metafor.
library(metafor)
a <- read.csv("data/v4_adjusted_extraction.csv",stringsAsFactors=FALSE)
a <- subset(a, analysis_role=="Primary")
d <- a$nt+a$nc-2
J <- exp(lgamma(d/2)-.5*log(d/2)-lgamma((d-1)/2))
J[!grepl("^Adjusted d",a$effect_type)] <- 1
tt <- ifelse(grepl("^F",a$test_type),sqrt(a$test_value),ifelse(a$test_type=="t",a$test_value,abs(a$b/a$b_se)))
yi <- a$reported_effect*J
vi <- (yi/tt)^2
f <- rma(yi=yi,vi=vi,method="REML",test="adhoc")
print(f)
stopifnot(abs(as.numeric(coef(f))-.6849532262)<1e-5,abs(f$tau2-.0199000898)<1e-5)
for (j in seq_along(yi)) print(rma(yi=yi[-j],vi=vi[-j],method="REML",test="adhoc"))
for (mult in c(1.25,1.5,2)) print(rma(yi=yi,vi=vi*mult,method="REML",test="adhoc"))
