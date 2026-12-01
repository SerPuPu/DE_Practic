import pandas as pd

excel_path = r"Import.xlsx"
for sheet_name, df in pd.read_excel(excel_path, sheet_name=None).items():
    df.to_csv(f"csv/{sheet_name}.csv", index=False, encoding="utf-8-sig")