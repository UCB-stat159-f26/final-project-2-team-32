"""Functions for converting timestamps between time zones."""

import pandas as pd


def utc_to_local(timestamps, timezone="America/Los_Angeles", fmt="%Y/%m/%d %H:%M:%S+00"):
    """Convert UTC timestamp strings to local time.

    Parameters
    ----------
    timestamps : pandas.Series of str
        Timestamps in UTC, such as "2026/09/24 20:45:49+00". Missing values are allowed.
    timezone : str, default "America/Los_Angeles"
        IANA time zone name to convert to. The default is Berkeley local time.
    fmt : str, default "%Y/%m/%d %H:%M:%S+00"
        strftime format of the timestamp strings.

    Returns
    -------
    pandas.Series of datetime64[ns, timezone]
        Time zone aware datetimes in `timezone`, with the same index as `timestamps`.
        Missing values become NaT. Daylight saving time is handled automatically.

    Raises
    ------
    ValueError
        If a timestamp does not match `fmt`.
    """
    return pd.to_datetime(timestamps, format=fmt, utc=True).dt.tz_convert(timezone)
