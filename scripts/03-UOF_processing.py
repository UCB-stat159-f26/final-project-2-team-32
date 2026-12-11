import pandas as pd
from UOF_funcs import age_binning 

# Loading Raw Data
uof = pd.read_csv('data/raw/use_of_force.csv')

# Binning by Age
uof = age_binning(uof, 'Subject Age')



# Save processed data
uof.to_csv('data/processed/03-use_of_force.csv', index=False)