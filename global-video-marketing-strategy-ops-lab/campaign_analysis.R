# Run in folder with campaign_records.csv. All campaign data synthetic.
d <- read.csv("campaign_records.csv")
stopifnot(nrow(d)==24000, length(unique(d$id))==24000,
          all(d$retained<=d$activated), all(d$creator_activated<=d$activated))
analyze <- function(x) {
  c <- subset(x, arm=="Control"); t <- subset(x, arm=="Treatment")
  p <- mean(c$activated); q <- mean(t$activated); delta <- q-p
  se <- sqrt(p*(1-p)/nrow(c)+q*(1-q)/nrow(t))
  lo <- delta-1.96*se; hi <- delta+1.96*se
  cpa <- sum(t$cost_usd)/sum(t$activated)
  complaint <- mean(t$complaint)-mean(c$complaint)
  data.frame(n_control=nrow(c), n_treatment=nrow(t), lift_pp=100*delta,
             lo_pp=100*lo, hi_pp=100*hi, relative_lift=delta/p,
             cpa=cpa, complaint_pp=100*complaint,
             scale_candidate=lo>0 & delta/p>=.05 & cpa<=18 & complaint<=.01)
}
print(analyze(d)); print(do.call(rbind,lapply(split(d,d$market),analyze)))
