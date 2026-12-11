"""Functions for cleaning calls and comparing ZIP codes."""
import pandas as pd


def clean_calls(raw, year=2025):
    """Clean the raw BPD DataFrame for a local calendar year.

    Return a DataFrame with incident, date, city, zip, call_type, priority,
    and source columns. Invalid dates and duplicates are excluded.
    """
    names = {
        'Incident Number': 'incident',
        'CreateDatetime': 'date',
        'City': 'city',
        'ZIP Code': 'zip',
        'Call Type': 'call_type',
        'Priority': 'priority',
        'Source': 'source',
    }
    data = raw[list(names)].rename(columns=names).copy()
    for column in data.columns:
        data[column] = data[column].astype('string').str.strip()
        data[column] = data[column].replace('', pd.NA)

    # Use Berkeley local time.
    data['date'] = pd.to_datetime(data['date'], utc=True, errors='coerce')
    data['date'] = data['date'].dt.tz_convert('America/Los_Angeles')
    data = data[data['date'].dt.year == year].copy()

    if data['incident'].isna().any():
        raise ValueError('Missing incident IDs in selected year.')
    data = data.drop_duplicates()
    if data['incident'].duplicated().any():
        raise ValueError('Conflicting records for the same incident ID.')

    valid_zip = data['zip'].str.fullmatch(r'\d{5}', na=False)
    data.loc[~valid_zip, 'zip'] = pd.NA
    for column in ['call_type', 'priority', 'source']:
        data[column] = data[column].fillna('Unknown')
    return data.reset_index(drop=True)


def select_areas(data, min_calls=500):
    """Return cleaned Berkeley rows for zip codes with at least min_calls calls.

    data is a cleaned DataFrame, and min_calls is an int.
    Return a DataFrame, excluding missing ZIP codes.
    """
    if min_calls < 1:
        raise ValueError('min_calls must be positive.')
    berkeley = data[(data['city'] == 'BERKELEY') & data['zip'].notna()]
    counts = berkeley['zip'].value_counts()
    included_zips = counts[counts >= min_calls].index
    return berkeley[berkeley['zip'].isin(included_zips)].copy()


def summarize_areas(data):
    """Return call counts and Level 1 percentages by ZIP.

    data is a cleaned DataFrame. 
    Returned DataFrame has calls, level1, and level1_pct columns. 
    Percentages include all calls in the denominator.
    """
    summary = data.groupby('zip').size().to_frame('calls')
    level1 = data[data['priority'] == 'Level 1']
    summary['level1'] = level1.groupby('zip').size()
    summary['level1'] = summary['level1'].fillna(0).astype(int)
    summary['level1_pct'] = 100 * summary['level1'] / summary['calls']
    return summary.sort_values('calls', ascending=False)


def call_mix(data, top_n=6):
    """Return call-type percentages by zip code.

    top_n sets how many common types to show. 
    Combine remaining types as Other.
    """
    counts = data.groupby('call_type').size().sort_index()
    counts = counts.sort_values(ascending=False, kind='stable')
    top_types = counts.head(top_n).index.tolist()

    data = data.copy()
    data['type_group'] = data['call_type']
    data.loc[~data['call_type'].isin(top_types), 'type_group'] = 'Other'
    percentages = pd.crosstab(data['zip'], data['type_group'], normalize='index') * 100
    return percentages.reindex(columns=top_types + ['Other'], fill_value=0)
