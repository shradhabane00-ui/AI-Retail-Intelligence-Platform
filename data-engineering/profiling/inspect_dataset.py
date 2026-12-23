import pandas as pd

file_path = "data/raw/online_retail_II.xlsx"

sheets = pd.read_excel(file_path, sheet_name=None)

for sheet_name, df in sheets.items():
    print(f"Sheet Name: {sheet_name}")

    print("Negative Quantities:", (df['Quantity'] < 0).sum())
    print("Negative Prices:", (df['Price'] < 0).sum())
    print("Zero Quantities:", (df['Quantity'] == 0).sum())
    print("Zero Prices:", (df['Price'] == 0).sum())
    print("Earliest Invoice Date:", df['InvoiceDate'].min())
    print("Latest Invoice Date:", df['InvoiceDate'].max())

    print("\nTop 5 Countries:")
    print(df['Country'].value_counts().head(10))