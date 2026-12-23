
import pandas as pd
from data_profiler import profile_dataset

file_path = "data/raw/online_retail_II.xlsx"

sheets = pd.read_excel(file_path, sheet_name=None)

for sheet_name, df in sheets.items():

    print("\n==========", sheet_name, "==========")

    result = profile_dataset(df)

    for key, value in result.items():
        print(f"{key}: {value}")
