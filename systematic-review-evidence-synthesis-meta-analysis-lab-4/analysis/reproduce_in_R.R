# R reproduction companion. Requires R + metafor; written but not executed in build environment.
# From repository root: Rscript analysis/reproduce_in_R.R
suppressPackageStartupMessages(library(metafor))
dir.create("outputs/R",recursive=TRUE,showWarnings=FALSE)
d <- read.csv("data/public_school_calendar.csv")
stopifnot(nrow(d)==56,length(unique(d$district))==11,!anyDuplicated(d$study),all(d$vi>0))
fe <- rma.uni(yi,vi,data=d,method="FE")
re <- rma.uni(yi,vi,data=d,method="REML")
ml <- rma.mv(yi,vi,random=~1|district/study,data=d,method="REML")
year <- rma.mv(yi,vi,mods=~I((year-mean(year))/10),random=~1|district/study,data=d,method="REML")
stopifnot(abs(coef(re)[1]-.128)<.001,abs(coef(ml)[1]-.185)<.001,
          abs(ml$sigma2[1]-.065)<.001,abs(ml$sigma2[2]-.033)<.001)
row <- function(fit,name) data.frame(model=name,estimate=as.numeric(coef(fit)[1]),se=fit$se[1],lo=fit$ci.lb[1],hi=fit$ci.ub[1])
tab <- rbind(row(fe,"Fixed"), row(re,"Two-level REML"),row(ml,"Nested REML"))
write.csv(tab,"outputs/R/public_models.csv",row.names=FALSE)
r <- coef(ml)[1]; s <- ml$se[1]; df <- length(unique(d$district))-1
cat("District-level t sensitivity (NOT CR2):",r+c(-1,1)*qt(.975,df)*s,"\n")
cat("Approximate normal plug-in prediction interval for a new school in a new district:",
    r+c(-1,1)*qnorm(.975)*sqrt(sum(ml$sigma2)+s^2),"\n")
cat("Nested year slope per decade:",coef(year)[2],"SE",year$se[2],"\n")
loo <- do.call(rbind,lapply(sort(unique(d$district)),function(k){
  fit <- rma.mv(yi,vi,random=~1|district/study,data=d[d$district!=k,],method="REML")
  cbind(excluded_district=k,row(fit,"Nested leave-one-out"))
}))
write.csv(loo,"outputs/R/public_loo.csv",row.names=FALSE)
pdf("outputs/R/public_forest.pdf",width=8,height=12)
forest(ml,slab=paste(d$district,d$school,sep="/"),xlab="Standardized mean difference")
dev.off()
# Optional small-sample cluster robust inference. Requires clubSandwich; not part of validated results.
if (requireNamespace("clubSandwich",quietly=TRUE)) {
  print(clubSandwich::coef_test(ml,vcov="CR2",cluster=d$district))
}
# Simulated tutoring workflow (not real research).
e<-read.csv("data/mock_extraction.csv")
z<-subset(e,extraction_status=="Complete")
df<-z$n_t+z$n_c-2
sp<-sqrt(((z$n_t-1)*z$sd_t^2+(z$n_c-1)*z$sd_c^2)/df)
J<-1-3/(4*df-1)
z$yi<-J*(z$mean_t-z$mean_c)/sp
z$vi<-J^2*(1/z$n_t+1/z$n_c)+z$yi^2/(2*df)
stopifnot(nrow(z)==32,all(z$vi>0))
sets<-list("All complete"=z,"Randomized only"=subset(z,design=="Randomized"),"Lower concern only"=subset(z,quality_flag=="Lower concern"))
st<-do.call(rbind,lapply(names(sets),function(nm)row(rma.uni(yi,vi,data=sets[[nm]],method="REML"),nm)))
write.csv(st,"outputs/R/mock_models.csv",row.names=FALSE)
capture.output(sessionInfo(),file="outputs/R/session_info.txt")
print(tab);print(st)
