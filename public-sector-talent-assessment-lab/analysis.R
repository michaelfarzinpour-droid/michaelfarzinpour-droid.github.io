# Independent base-R verification, run from the package directory.
d <- read.csv("candidates.csv")
items <- as.matrix(d[paste0("I", sprintf("%02d", 1:60))])
total <- rowSums(items)
stopifnot(nrow(d)==3000, all(total==d$score))
alpha <- ncol(items)/(ncol(items)-1)*(1-sum(apply(items,2,var))/var(total))
print(alpha); print(cor.test(total,d$criterion)); print(t.test(total~d$audit_group))
ang <- read.csv("angoff_round2.csv"); panel <- rowSums(ang[,-1])
cut <- round(mean(panel)); print(t.test(panel)); print(cut)
print(prop.table(table(d$audit_group,total>=cut),1)); print(fisher.test(table(d$audit_group,total>=cut)))
# Uniform and nonuniform DIF with rest-score proxy; Bonferroni on 120 tests.
out <- do.call(rbind,lapply(1:60,function(j){
 z <- as.numeric(scale(total-items[,j])); g <- as.integer(d$audit_group=="B"); y <- items[,j]
 u <- glm(y~z+g,family=binomial()); v <- glm(y~z*g,family=binomial())
 c(item=j,uniform=coef(summary(u))["g","Pr(>|z|)"],nonuniform=coef(summary(v))["z:g","Pr(>|z|)"])
}))
out[,2:3] <- pmin(1,120*out[,2:3]); print(out[out[,2]<.05|out[,3]<.05,])
