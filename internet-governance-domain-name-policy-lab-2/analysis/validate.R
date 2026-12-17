# Independent base-R replication; no packages or actual ICANN records.
# Run from repository root: Rscript analysis/validate.R
tasks <- read.csv("data/workstreams.csv", stringsAsFactors=FALSE)
comments <- read.csv("data/consultation.csv", stringsAsFactors=FALSE)
sources <- read.csv("data/sources.csv", stringsAsFactors=FALSE)
recs <- read.csv("data/recommendations.csv", stringsAsFactors=FALSE)
scenarios <- read.csv("data/scenarios.csv", stringsAsFactors=FALSE)
stopifnot(nrow(tasks)==240, nrow(comments)==600, nrow(sources)==36,
          nrow(recs)==16, nrow(scenarios)==27, !anyDuplicated(tasks$id),
          !anyDuplicated(comments$id), all(table(comments$group)==100),
          all(tasks$recommendation %in% recs$id))
calc_schedule <- function(capacity=1, forecast=FALSE) {
  starts <- setNames(rep(NA_integer_, nrow(tasks)), tasks$id)
  ends <- starts
  for (i in seq_len(nrow(tasks))) {
    deps <- if (nzchar(tasks$depends_on[i])) strsplit(tasks$depends_on[i], ";", fixed=TRUE)[[1]] else character()
    stopifnot(all(deps %in% tasks$id), all(!is.na(ends[deps])))
    starts[i] <- if(length(deps)) max(ends[deps])+1 else 1
    ends[i] <- starts[i] + max(1, ceiling(tasks$duration[i]/capacity)) +
      (if(forecast) tasks$local_delay[i] else 0) - 1
  }
  list(start=starts, end=ends)
}
base <- calc_schedule()
forecast <- calc_schedule(forecast=TRUE)
stopifnot(all(base$start==tasks$start_week),all(base$end==tasks$end_week),
          all(forecast$start==tasks$forecast_start),all(forecast$end==tasks$forecast_week))
latest <- setNames(rep(NA_real_,nrow(tasks)), tasks$id)
for(i in rev(seq_len(nrow(tasks)))) {
  successor <- which(vapply(strsplit(tasks$depends_on,";",fixed=TRUE), function(x) tasks$id[i] %in% x, logical(1)))
  latest[i] <- if(length(successor)) min(latest[successor]-tasks$duration[successor]) else max(base$end)
}
stopifnot(all(latest-base$end==tasks$slack))
tab <- table(comments$theme,comments$coder_b)
observed <- sum(diag(tab))/sum(tab)
expected <- sum(rowSums(tab)*colSums(tab))/sum(tab)^2
kappa <- (observed-expected)/(1-expected)
cost <- sum(tasks$planned_cost)
for(i in seq_len(nrow(scenarios))) {
  f <- calc_schedule(scenarios$capacity[i],TRUE)
  stopifnot(max(f$end)==scenarios$finish_week[i],
            round(cost*(1+scenarios$contingency[i]/100)*(1+scenarios$rate_uplift[i]/100))==scenarios$budget_usd[i])
}
summary <- data.frame(metric=c("complete","late","baseline_finish","forecast_finish","critical_count","planned_cost","spent","active_high_risk","coding_agreement","cohen_kappa"),
value=c(sum(tasks$status=="Complete"),sum(tasks$forecast_week>tasks$end_week),max(base$end),max(forecast$end),sum(tasks$slack==0),cost,sum(tasks$spent_to_date),sum(tasks$probability*tasks$impact>=15 & tasks$status!="Complete"),observed,kappa))
print(summary); print(tab)
write.csv(summary, "data/r_replication_summary.csv", row.names=FALSE)
cat("PASS: DAG, critical slack, scenario budget and coding checks\n")
