# Functions for converting timestamps between time zones
# David

import pandas as pd


def utc_to_local(timestamps, timezone="America/Los_Angeles", fmt="%Y/%m/%d %H:%M:%S+00"):
    """
    Convert UTC timestamp strings to local time.

    Parameters
    ----------
    timestamps : pandas.Series of str
        UTC timestamps, such as "2026/09/24 20:45:49+00".
    timezone : str
        Time zone to convert to. Defaults to Berkeley local time.
    fmt : str
        Format of the timestamp strings.

    Returns
    -------
    pandas.Series
        Datetimes in `timezone`.
    """
    return pd.to_datetime(timestamps, format=fmt, utc=True).dt.tz_convert(timezone)
