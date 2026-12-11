"""Test examples that check the four helper functions."""
import pytest
import pandas as pd

from scripts.neha_functions import clean_calls, select_areas, summarize_areas, call_mix


@pytest.fixture
def data():
    return pd.DataFrame({
        'incident': list('abcdef'),
        'zip': ['94704'] * 4 + ['94703'] * 2,
        'city': ['BERKELEY'] * 6,
        'call_type': ['A', 'A', 'B', 'B', 'A', 'B'],
        'priority': ['Level 1', 'Level 2', 'Level 0', 'Unknown', 'Level 1', 'Level 4'],
    })

def test_cleaning():
    raw = pd.DataFrame({
        'Incident Number': ['a', 'a', 'b', 'c', 'd'],
        'CreateDatetime': [
            '2025-01-01T08:00:00Z', '2025-01-01T08:00:00Z',
            '2025-01-01T07:00:00Z', '2026-01-01T07:00:00Z', 'bad',
        ],
        'City': ['BERKELEY'] * 5,
        'ZIP Code': [' 94704 '] * 5,
        'Call Type': ['A'] * 5,
        'Priority': ['Level 1'] * 5,
        'Source': ['911 Call'] * 5,
    })
    result = clean_calls(raw)
    # b is in 2024 locally; c is still in 2025. Drop a (duplicate).
    assert result['incident'].tolist() == ['a', 'c']
    assert result['zip'].tolist() == ['94704', '94704']
    raw.loc[1, 'Priority'] = 'Level 2'
    with pytest.raises(ValueError):
        clean_calls(raw)

def test_area_selection(data):
    assert len(select_areas(data, min_calls=3)) == 4
    data.loc[0, 'city'] = 'OTHER'
    data.loc[1, 'zip'] = pd.NA
    assert select_areas(data, min_calls=3).empty

def test_priority_percentage(data):
    result = summarize_areas(data)
    assert result.loc['94704', 'level1_pct'] == 25
    assert result['calls'].sum() == 6

    data['priority'] = 'Level 0'
    result = summarize_areas(data)
    assert result['level1_pct'].eq(0).all()

def test_call_mix(data):
    result = call_mix(data, top_n=1)
    assert result.loc['94704', 'A'] == 50
    assert result.loc['94704', 'Other'] == 50
    assert result.sum(axis=1).eq(100).all()

