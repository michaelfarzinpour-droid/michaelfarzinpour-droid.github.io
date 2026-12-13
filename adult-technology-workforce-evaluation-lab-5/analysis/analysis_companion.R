# Optional local reproduction; R not executed in creation environment.
# Run from project root with Rscript analysis/analysis_companion.R.
l <- read.csv('data/learners.csv'); f <- read.csv('data/followups.csv'); s <- read.csv('data/sites.csv')
stopifnot(nrow(l)==12000, nrow(f)==36000, !anyDuplicated(l$learner_id), !anyDuplicated(f[c('learner_id','followup_month')]))
print(aggregate(cbind(completed,credential_earned) ~ coaching_offer, l, mean))
print(aggregate(responded ~ followup_month, f, mean)); print(aggregate(employed ~ followup_month, f, mean, na.rm=TRUE))
x <- merge(l,subset(f,followup_month==12),by='learner_id'); cc <- subset(x,responded==1)
print(lm(completed ~ coaching_offer, data=l)); print(lm(employed ~ coaching_offer + baseline_barrier + prior_tech_experience + factor(modality) + factor(track) + factor(cohort_month),data=cc))
# Optional cluster-robust covariance: install.packages(c('sandwich','lmtest'))
if(requireNamespace('sandwich',quietly=TRUE)&&requireNamespace('lmtest',quietly=TRUE)) { m <- lm(completed~coaching_offer,data=l); print(lmtest::coeftest(m,vcov.=sandwich::vcovCL(m,cluster=l$site_id))) }
