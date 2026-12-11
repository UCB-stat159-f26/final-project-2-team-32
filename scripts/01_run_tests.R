old_wd <- getwd()
setwd("tests")
on.exit(setwd(old_wd), add = TRUE)
source("test_temporal_helpers.R")
