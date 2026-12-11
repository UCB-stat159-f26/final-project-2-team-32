"""Download BPD call data and save the 2025 data."""
from pathlib import Path
import pandas as pd
from scripts.neha_functions import clean_calls

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://www.arcgis.com/sharing/rest/content/items/272dfb0d5c5144679368fb2f97422a35/data'


def save_subset(raw):
    """Save cleaned 2025 calls from the raw DataFrame."""
    data = clean_calls(raw)
    folder = ROOT / 'data'
    folder.mkdir(exist_ok=True)
    output = folder / 'calls_2025.csv.gz'
    data.to_csv(output, index=False, compression='gzip')

    print(f'Saved {len(data):,} calls.')


if __name__ == '__main__':
    raw = pd.read_csv(URL, dtype='string')
    save_subset(raw)
