# Optional R cross-check; NOT executed in the authoring environment.
# Run from repository root: Rscript analysis/replicate.R
# Requires sandwich and lmtest. Python run.py is the executed reference.
library(sandwich); library(lmtest)
cluster_fit <- function(formula, d, group) {
  m <- lm(formula, data=d)
  v <- vcovCL(m, cluster=d[[group]], type='HC1', cadjust=TRUE)
  print(coeftest(m, vcov.=v, df=length(unique(d[[group]]))-1))
}
a <- read.csv('data/synthetic_cohorts.csv')
cluster_fit(enrolled ~ exposure + factor(district) + factor(cohort) + low_income + gpa, a, 'district')
a$time <- a$cohort-2020; a$after_time <- pmax(a$time,0); a$difftrend <- a$treated*a$time; a$diffslope <- a$treated*a$after_time
cluster_fit(enrolled ~ factor(district)+time+post+after_time+difftrend+exposure+diffslope,a,'district')
r <- read.csv('data/synthetic_rd.csv'); r <- subset(r,abs(running)<=10)
cluster_fit(enrolled ~ eligible*running+low_income,r,'school')
z <- read.csv('data/synthetic_rct.csv')
cluster_fit(enrolled ~ offer+factor(school)+low_income+gpa,z,'school')
