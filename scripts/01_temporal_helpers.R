library(data.table)
library(lubridate)

#' Convert raw timestamp column to Pacific Time
#'
#' @param dt A data.table to modify.
#' @param col_name Character scalar naming the timestamp column.
#' @param out_col Character scalar naming the output POSIXct column in PT.
#' @param orders Character vector of lubridate parse orders.
#' @return Invisibly returns the modified data.table.
add_pt_datetime <- function(dt, col_name, out_col = "dt_pt",
                            orders = c("Ymd HMSz", "Ymd HMS", "Y/m/d H:M:S", "Y/m/d H:M")) {
  raw_vec <- dt[[col_name]]
  parsed_utc <- parse_date_time(raw_vec, orders = orders, tz = "UTC")
  dt[, (out_col) := with_tz(parsed_utc, tzone = "America/Los_Angeles")]
  invisible(dt)
}

#' Derive hour, abbreviated weekday, and weekday/weekend indicator from a PT datetime
#'
#' @param dt A data.table containing a POSIXct column in PT.
#' @param pt_col Character scalar naming the PT datetime column.
#' @return Invisibly returns the modified data.table with hour, wday, and day_type.
add_time_features <- function(dt, pt_col = "dt_pt") {
  dt_val <- dt[[pt_col]]
  dt[, `:=`(
    hour = hour(dt_val),
    wday = wday(dt_val, label = TRUE, abbr = TRUE, week_start = 1),
    day_type = ifelse(
      wday(dt_val, label = TRUE, abbr = TRUE, week_start = 1) %in% c("Sat", "Sun"),
      "Weekend",
      "Weekday"
    )
  )]
  invisible(dt)
}

#' Aggregate counts by specified grouping columns after filtering out NAs
#'
#' @param dt A data.table with derived time columns.
#' @param group_cols Character vector of column names to group by.
#' @param label Character scalar added as a `dataset` column.
#' @return A summary data.table with grouping columns, `count`, and `dataset`.
summarize_counts_by <- function(dt, group_cols, label) {
  keep <- dt[complete.cases(dt[, ..group_cols])]
  out <- keep[, .(count = .N), by = group_cols]
  out[, dataset := label]
  out[]
}

#' Build a 24x7 (day-of-week by hour) count table
#'
#' @param dt A data.table containing `wday` and `hour` columns.
#' @param label Character scalar added as a `dataset` column.
#' @return A data.table of `wday`, `hour`, `count`, and `dataset`.
build_24x7_grid <- function(dt, label) {
  summarize_counts_by(dt, c("wday", "hour"), label = label)
}
