import pandas as pd

files_and_sheets = {
    "2023": ("data/reports/4Q23 - Historical Data.xlsx", "Statement Income"),
    "2024": ("data/reports/4Q24 - Historical Data.xlsx", "Statement Income"),
    "2025": ("data/reports/4Q25 - Historical Data.xlsx", "Income Statement "),
}

keywords = ["net income", "profit", "profit for the period", "net profit"]

for year, (file_path, sheet_name) in files_and_sheets.items():
    print("\n" + "=" * 80)
    print(f"YEAR: {year}")
    print(f"FILE: {file_path}")
    print(f"SHEET: {sheet_name}")
    print("=" * 80)

    df = pd.read_excel(file_path, sheet_name=sheet_name, header=None)

    for i in range(len(df)):
        row_label = str(df.iloc[i, 0]).strip().lower()
        if any(k in row_label for k in keywords):
            print(f"\nRow {i}:")
            print(df.iloc[i].to_string())