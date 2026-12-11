# David

from datetime import timedelta

import pandas as pd
import pytest

from scripts.convert_time import utc_to_local


def test_standard_time_is_utc_minus_8():
    result = utc_to_local(pd.Series(["2021/01/01 08:03:50+00"]))
    assert result[0] == pd.Timestamp("2021-01-01 00:03:50", tz="America/Los_Angeles")
    assert result[0].utcoffset() == timedelta(hours=-8)


def test_early_utc_morning_moves_to_previous_local_day():
    result = utc_to_local(pd.Series(["2026/01/01 05:00:00+00"]))
    assert result[0].date() == pd.Timestamp("2025-12-31").date()
    assert result[0].hour == 21


def test_other_time_zone():
    result = utc_to_local(pd.Series(["2026/01/15 12:00:00+00"]), timezone="America/New_York")
    assert result[0] == pd.Timestamp("2026-01-15 07:00:00", tz="America/New_York")


def test_missing_values_and_index_are_kept():
    timestamps = pd.Series(["2026/01/15 12:00:00+00", None], index=[10, 20])
    result = utc_to_local(timestamps)
    assert list(result.index) == [10, 20]
    assert pd.isna(result[20])


def test_wrong_format_raises():
    with pytest.raises(ValueError):
        utc_to_local(pd.Series(["2026-01-15T12:00:00Z"]))
