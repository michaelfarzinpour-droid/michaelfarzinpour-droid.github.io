# Optional base-R cross-check of point estimates. Not executed in creation environment.
a <- read.csv('data/v6_cohorts.csv'); m <- aggregate(enrolled~district+adoption+cohort,a,mean)
getmean <- function(g,y) mean(m$enrolled[m$adoption==g & m$cohort==y])
res <- do.call(rbind,lapply(c(2019,2021,2023),function(g) do.call(rbind,lapply(g:2025,function(y) data.frame(adoption=g,year=y,estimate=getmean(g,y)-getmean(g,g-1)-getmean(0,y)+getmean(0,g-1))))))
cat('Group-time ATT:',mean(res$estimate),'\n')
r <- read.csv('data/synthetic_rd.csv'); r <- subset(r,abs(running)<10); print(coef(lm(enrolled~eligible*running,r,weights=1-abs(r$running)/10))['eligible'])
i <- read.csv('data/v6_monthly_its.csv');print(coef(lm(gap~month+post+after,i))['post'])
c <- read.csv('data/v6_cluster_rct.csv');print(coef(lm(full_outcome~offer+low_income+gpa,c))['offer'])
# This checks point estimates only; no claim of independent covariance replication.
