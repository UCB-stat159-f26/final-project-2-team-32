# STAT 159 Final Project — Team 32

We use Berkeley Police Department data to explore when calls and incidents occur, how call types vary, and how recorded police activity differs across demographic groups and ZIP codes.

[Main report](main.ipynb)

[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-2-team-32/main?urlpath=lab/tree/main.ipynb)

## Analyses

1. **Michelle:** [Data preparation](notebooks/01_michelle_data_preparation.ipynb) and [temporal patterns](notebooks/01_michelle_analysis.ipynb) in calls and cases.
2. **David:** [Call types by time of day, month, and academic period](notebooks/02_david_analysis.ipynb), with a [section report](notebooks/02_david_report.ipynb).
3. **Camila:** [Use-of-force levels by race, sex, and age](scripts/03_camila_analysis.ipynb).
4. **Neha:** [Call volume, priority, and call types by ZIP code](notebooks/04_neha_analysis.ipynb), with a [section report](notebooks/04_neha_report.ipynb).

[Contributions and reflections](about.ipynb) · [AI documentation](ai-documentation.txt)

## Setup and running

Install Conda and Make first. From the repository root, run:

```sh
make env
conda activate stat159-team32
make all
```

`make env` creates or updates the Python and R environment and registers the R notebook kernel. `make all` runs the tests and notebooks in order, updating notebook outputs, summary data, and saved figures. Internet access is required for live data downloads (Sections 1 and 2).

Other commands:

- `make test`: run the Python and R tests.
- `make 03-uof-plots`: rebuild the use-of-force data and figures.

## Files and data

- `notebooks/`: analysis notebooks and the section 2 and 4 reports.
- `scripts/`: helper functions, processing code, and Camila’s plotting notebook.
- `tests/`: Python and R tests.
- `data/`: saved calls, raw force and stops data, and processed summaries.
- `figures/`: saved figures for the reports.

Data comes from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/). Current analyses use Calls for Service, Crime/Cases, and Use of Force. 


## Binder and website

Click the Binder badge to open the project, then run `make all` in its terminal.

To preview the website locally, install [Quarto](https://quarto.org/docs/get-started/) and run `quarto preview`.

For publishing, select **GitHub Actions** under **Settings → Pages**. 
