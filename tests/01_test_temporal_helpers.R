library(data.table)
library(lubridate)
source("../scripts/01_temporal_helpers.R")

assert_true <- function(cond, msg) {
  if (!isTRUE(cond)) stop("FAILED: ", msg, call. = FALSE)
}

# 1. Test UTC -> America/Los_Angeles conversion (PDT vs PST)
dt_test <- data.table(
  ts = c("2024-07-01 07:00:00", "2024-12-01 08:00:00")
)
add_pt_datetime(dt_test, col_name = "ts", out_col = "pt")
assert_true("pt" %in% names(dt_test), "pt column should be created")
assert_true(tz(dt_test$pt) == "America/Los_Angeles", "timezone should be America/Los_Angeles")
assert_true(hour(dt_test$pt[1]) == 0L, "07:00 UTC in July should be 00:00 PDT")
assert_true(hour(dt_test$pt[2]) == 0L, "08:00 UTC in December should be 00:00 PST")

# 2. Test hour, wday, and day_type derivation
add_time_features(dt_test, pt_col = "pt")
assert_true(all(c("hour", "wday", "day_type") %in% names(dt_test)), "time feature columns missing")
assert_true(dt_test$wday[1] == "Mon", "2024-07-01 00:00 PT should be Mon")
assert_true(dt_test$day_type[1] == "Weekday", "Monday should be Weekday")

dt_wknd <- data.table(pt = as.POSIXct(c("2024-07-06 14:00:00", "2024-07-07 15:00:00"), tz = "America/Los_Angeles"))
add_time_features(dt_wknd, pt_col = "pt")
assert_true(all(dt_wknd$day_type == "Weekend"), "Saturday and Sunday should both be Weekend")
assert_true(identical(dt_wknd$hour, c(14L, 15L)), "hour should match 14 and 15")

# 3. Test summarize_counts_by and NA filtering
dt_counts <- data.table(
  hour = c(9L, 9L, 17L, NA_integer_),
  wday = factor(c("Mon", "Mon", "Tue", "Tue"), levels = c("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")),
  dataset = "test"
)
sum_hr <- summarize_counts_by(dt_counts, "hour", "Sample")
assert_true(nrow(sum_hr) == 2L, "NA hour row should be excluded")
assert_true(sum_hr[hour == 9L, count] == 2L, "hour 9 count should be 2")
assert_true(all(sum_hr$dataset == "Sample"), "dataset label should be Sample")

# 4. Test build_24x7_grid
grid_24x7 <- build_24x7_grid(dt_counts, "Sample24x7")
assert_true(nrow(grid_24x7) == 2L, "only non-NA (wday, hour) pairs should appear")
assert_true(all(c("wday", "hour", "count", "dataset") %in% names(grid_24x7)), "24x7 grid columns missing")

cat("All temporal helper tests passed!\n")
