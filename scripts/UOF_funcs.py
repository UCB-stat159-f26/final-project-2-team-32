import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

### Processing Function: ###

def age_binning(df, age):
	""" 
	Creates bins for age groups

	Parameters: 
	
	df: pandas.DataFrame that contains an age column.
	age: str, the name of the column containing age
	"""
	bins = [0, 18, 25, 35, 45, 55, 65, float('inf')]
	
	labels = ['Under 18', '18-24', '25-34', '35-44',
	          '45-54', '55-64', '65+']
	
	df['Age Group'] = pd.cut(
	    df[age],
	    bins=bins,
	    labels=labels,
	    right=False
	)
	return df


##############################################################################################
### Plotting Function: ###
def plot_force_levels(df, category, scale='linear', sort=True, rotation=30, save_path=None, normalize=False):
    """
    Plots the distribution of force levels by a specified demographic category (Race, Sex, Age).

    Parameters:

    df : pandas.DataFrame, specifically the use of force dataset.
    category : str value which specifies which column to group by.
    scale : str value which specifies the Y-axis scale as either 'linear' or 'log'.
    sort : bool specifies whether to sort categories by total count .
    rotation : int which specifies the rotation of x-axis labels.
    save_path : str or None for optional input of file path to save the plot.
	normalize : bool, whether to display percentages within each demographic group instead of absolute counts.

    Returns :

    fig, ax : matplotlib Figure and Axes
        Generated figure and axes.
    """
    # Group by category and force level
    counts = (
        df.groupby([category, 'Use of Force Level'], observed=True)
        .size()
        .unstack(fill_value=0)
    )
    # Option to sort groups by total count
    if sort:
        counts = counts.loc[
            counts.sum(axis=1).sort_values(ascending=False).index
        ]

    # Option to normalize bar heights
    if normalize:
        counts = counts.div(counts.sum(axis=1), axis=0) * 100
        # Creates grouped or stacked bar chart
    fig, ax = plt.subplots(figsize=(11, 6))
    counts.plot(kind='bar', ax=ax, width=0.95, stacked=normalize)
    # Label normalized bar segments with percentages
    if normalize:
        for container in ax.containers:
            labels = [
                f'{bar.get_height():.1f}%'
                if bar.get_height() >= 4 else ''
                for bar in container
            ]
            ax.bar_label(
                container,
                labels=labels,
                label_type='center',
                color='white',
                fontsize=10
            )
    # Titles and axis labels
    if normalize:
        ax.set_title(f'Proportional Distribution of Force Levels by {category}',
                     loc='left', fontsize=16, pad=12)
    else:
        ax.set_title(f'Level of Force by {category}',
                     loc='left', fontsize=16, pad=12)
    ax.set_xlabel(category, fontsize=12)
    # Label y-axis based on normalization
    if normalize:
        ax.set_ylabel('Percentage of Force Records (%)', fontsize=12)
        ax.set_ylim(0, 100)
    else:
        ax.set_ylabel('Number of Force Records', fontsize=12)
    # Creates logarithmic scale based on maximum count value if log is selected
    if scale == 'log' and not normalize:
        max_count = counts.max().max()
        upper_tick = int(np.ceil(max_count / 1000) * 1000)
        ticks = [1, 10, 100, 1000]
        if upper_tick > 1000:
            ticks.append(upper_tick)
        ax.set_yscale('log')
        ax.set_yticks(ticks)
        ax.set_yticklabels([f'{v:,}' for v in ticks])
        ax.set_ylim(0.7, upper_tick * 1.15)
        ax.set_ylabel('Number of Force Records (Log Scale)')
        ax.axhline(1000, color='red',
                   linestyle='--', linewidth=1.5)
    # Adjusts grid and formatting
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.set_axisbelow(True)
    ax.spines[['top', 'right']].set_visible(False)
    plt.xticks(rotation=rotation,
               ha='right' if rotation else 'center')
    # Legend
    ax.legend(
        title='Use of Force Level',
        bbox_to_anchor=(1.02, 1),
        loc='upper left',
        frameon=False
    )
    fig.tight_layout()
    # Saves figure if path is input
    if save_path is not None:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_path, dpi=300, bbox_inches='tight')

    return fig, ax

### Analysis Function: ###

def summarize_force_levels(df, category, sort=True):
    """
    Summarizes force level percentages and total record counts
    within each demographic group.

    Parameters:

    df : pandas.DataFrame, use of force dataset.
    category : str, column containing demographic groups.
    sort : bool, whether to sort groups by total record count.

    Returns:

    pandas.DataFrame containing total record counts and
    within-group force level percentages.
    """
    counts = df.groupby([category, 'Use of Force Level'], observed=True).size().unstack(fill_value=0)

    percentages = counts.div(counts.sum(axis=1), axis=0) * 100

    percentages['Total Records'] = counts.sum(axis=1)

    if sort:
        percentages = percentages.sort_values('Total Records', ascending=False)

    percentages.columns.name = None

    percentages = percentages.rename(columns={
        col: col.strip() + ' (%)'
        for col in counts.columns
    })

    total = percentages.pop('Total Records')
    percentages.insert(0, 'Total Records', total)

    return percentages.round(2)