# Synthetic baseline demonstrations, no real person-level observations.
sample <- .25
target <- .45
unweighted <- 18*sample + 4*(1-sample)
weighted <- 18*target + 4*(1-target)
crude <- (.35*.65+.12*.35)-(.20*.25+.05*.75)
standardized <- (.35*.5+.12*.5)-(.20*.5+.05*.5)
control <- c(14,13,12)
treated <- c(18,17,13)
did <- diff(treated)[2]-diff(control)[2]
placebo <- diff(treated)[1]-diff(control)[1]
stopifnot(abs(standardized-.11)<1e-10, did == -3, placebo == 0)
print(c(unweighted=unweighted, weighted=weighted, crude_pp=100*crude, standardized_pp=100*standardized, did_pp=did))
