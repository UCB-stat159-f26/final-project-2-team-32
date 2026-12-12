PYTHON ?= python
RSCRIPT ?= Rscript
NB = $(PYTHON) -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600

.PHONY: env all test data 03-uof-plots

# Create or update the shared Python and R environment.
env:
	@if conda env list | awk '{print $$1}' | grep -qx stat159-team32; then \
		conda env update -n stat159-team32 -f environment.yml; \
	else conda env create -f environment.yml; fi
	conda run -n stat159-team32 Rscript -e 'IRkernel::installspec(user = FALSE, sys_prefix = TRUE)'

# Run from the repository root, inside the activated environment.
all: test
	$(NB) --ExecutePreprocessor.kernel_name=ir notebooks/01_michelle_data_preparation.ipynb
	$(NB) --ExecutePreprocessor.kernel_name=ir notebooks/01_michelle_analysis.ipynb
	$(NB) --ExecutePreprocessor.kernel_name=python3 notebooks/02_david_analysis.ipynb
	$(MAKE) 03-uof-plots
	$(NB) --ExecutePreprocessor.kernel_name=python3 notebooks/04_neha_analysis.ipynb notebooks/02_david_report.ipynb notebooks/04_neha_report.ipynb main.ipynb about.ipynb

test:
	$(PYTHON) -m pytest tests -q
	$(RSCRIPT) scripts/01_run_tests.R

# Rebuild the use-of-force data and figures.
03-uof-plots:
	mkdir -p data/processed
	$(PYTHON) scripts/03-UOF_processing.py
	$(NB) --ExecutePreprocessor.kernel_name=python3 scripts/03_camila_analysis.ipynb
