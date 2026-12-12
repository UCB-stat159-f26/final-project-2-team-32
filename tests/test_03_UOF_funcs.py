import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from scripts.UOF_funcs import (
    age_binning,
    plot_force_levels,
    summarize_force_levels
)

# Test that ages are assigned to the correct age groups
def test_age_binning():
    df = pd.DataFrame({
        'Age': [15, 18, 25, 35, 45, 55, 65]
    })
    result = age_binning(df, 'Age')
    expected = [
        'Under 18', '18-24', '25-34', '35-44',
        '45-54', '55-64', '65+'
    ]
    assert result['Age Group'].tolist() == expected
# Test that the plotting function produces the correct counts
def test_plot_force_levels():
    df = pd.DataFrame({
        'Race': ['A', 'A', 'A', 'B'],
        'Use of Force Level': [
            'Level 1', 'Level 1', 'Level 2', 'Level 1'
        ]
    })
    fig, ax = plot_force_levels(df, 'Race')
    assert ax.containers[0][0].get_height() == 2
    assert ax.containers[1][0].get_height() == 1
    plt.close(fig)
# Test that normalized bars sum to 100 percent
def test_normalized_force_levels():
    df = pd.DataFrame({
        'Race': ['A', 'A', 'A', 'B'],
        'Use of Force Level': [
            'Level 1', 'Level 1', 'Level 2', 'Level 1'
        ]
    })
    fig, ax = plot_force_levels(df, 'Race', normalize=True)

    heights = [
        container[0].get_height()
        for container in ax.containers
    ]
    assert np.isclose(sum(heights), 100)
    plt.close(fig)
# Test summary table calculations
def test_summarize_force_levels():
    df = pd.DataFrame({
        'Race': ['A', 'A', 'A', 'A', 'B'],
        'Use of Force Level': [
            'Level 1', 'Level 1', 'Level 1',
            'Level 2', 'Level 2'
        ]
    })
    result = summarize_force_levels(df, 'Race')
    assert result.loc['A', 'Total Records'] == 4
    assert result.loc['A', 'Level 1 (%)'] == 75
    assert result.loc['A', 'Level 2 (%)'] == 25
    assert result.loc['B', 'Level 2 (%)'] == 100