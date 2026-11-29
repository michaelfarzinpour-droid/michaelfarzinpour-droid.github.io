# Independent base-R logistic regression cross-check. Requires exported synthetic-audience.csv.
args <- commandArgs(trailingOnly=TRUE)
d <- read.csv(ifelse(length(args)>0,args[1],"synthetic-audience.csv"))
d$segment <- relevel(factor(d$segment),ref="Explorers")
d$channel <- relevel(factor(d$channel),ref="Organic")
d$hours10 <- d$hours/10
print(aggregate(cbind(active,renew)~segment,d,mean))
fit <- glm(renew~hours10+segment+channel, family=binomial(), data=d)
print(summary(fit))
print(exp(coef(fit)))
# glm converges independently; small differences from fixed-iteration browser model are possible.
