.PHONY: all clean 03-clean 03-uof-plots

all: data/processed/03-use_of_force.csv 03-uof-plots

clean: 03-clean

# 03-Only removing Camila's Generated Files
03-clean:
	rm -f data/processed/03-use_of_force.csv
	rm -f figures/03-UOF_*.png
	rm -f .build/03-UOF_plotting.ipynb

# 03-Processing Use of Force Data
data/processed/03-use_of_force.csv: scripts/UOF_funcs.py
	python scripts/03-UOF_processing.py

# 03-Plotting From Processed Data
03-uof-plots: data/processed/03-use_of_force.csv scripts/UOF_funcs.py scripts/03-UOF_plotting.ipynb
	jupyter nbconvert --to notebook --execute --output-dir=.build scripts/03-UOF_plotting.ipynb