# Base R companion; independent cross-check of generated CSVs, not executed unless R available.
e <- read.csv("data/episodes.csv"); v <- read.csv("data/valid_surveys.csv"); c <- read.csv("data/complaints.csv")
stopifnot(nrow(e)==60000, length(unique(e$member_id))==20000, !anyDuplicated(v$episode_id))
cat("NPS",100*mean(v$nps_code),"
MSAT",100*mean(v$satisfied),"
MES",mean(v$mes),"
")
print(aggregate(friction~journey,e,mean)); print(aggregate(nps_code~month,v,mean))
cat("Mature repeat rate",mean(e$repeat_7d,na.rm=TRUE),"
")
