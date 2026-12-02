# Independent synthetic simulation; R base functions only.
# Run from research directory after extracting all CSV assets.
s <- read.csv("survey.csv"); s <- s[tolower(s$valid)=="true",]
set.seed(42)
z <- sample(seq_len(nrow(s)),floor(.75*nrow(s)))
train <- s[z,]; test <- s[-z,]
fit <- glm(intent ~ quality + speed + value, data=train, family=binomial())
print(summary(fit)); print(exp(coef(fit))); print(exp(confint.default(fit)))
p <- predict(fit,test,type="response"); print(mean(-test$intent*log(p)-(1-test$intent)*log(1-p)))
print(weighted.mean(s$intent,s$wt)); print(sum(s$wt)^2/sum(s$wt^2))
for (k in 2:5) { print(k); print(kmeans(scale(s[,c("quality","speed","value","spent")]),k,nstart=15)$tot.withinss) }
crm <- read.csv("crm.csv"); print(table(s$id %in% crm$id))
print(head(read.csv("price_grid.csv")))
# Independent cross-check, not identical random split or scaling to Python.
