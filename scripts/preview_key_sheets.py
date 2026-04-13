from pathlib import Path
import pandas as pd

files = {
    "2023": "data/reports/4Q23 - Historical Data.xlsx",
    "2024": "data/reports/4Q24 - Historical Data.xlsx",
    "2025": "data/reports/4Q25 - Historical Data.xlsx",
}

sheets_by_year = {
    "2023": ["Statement Income", "Loan Portfolio", "Fee Income", "Assets - Accounting", "Liability - Accounting"],
    "2024": ["Statement Income", "Loan Portfolio", "Fee Income", "Assets - Accounting", "Liability - Accounting"],
    "2025": ["Income Statement ", "Loan Portfolio", "Fee Income", "Balance Sheet - Assets", "Balance Sheet - Liabilities"],
}

for year, file_path in files.items():
    print("\n" + "=" * 80)
    print(f"YEAR: {year}")
    print(f"FILE: {file_path}")
    print("=" * 80)

    for sheet in sheets_by_year[year]:
        print(f"\n--- SHEET: {sheet} ---")
        try:
            df = pd.read_excel(file_path, sheet_name=sheet, header=None)
            print(df.head(15).to_string(index=False))
        except Exception as e:
            print(f"Erro ao abrir a aba {sheet}: {e}")