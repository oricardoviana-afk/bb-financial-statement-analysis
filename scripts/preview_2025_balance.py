import pandas as pd

assets_2025 = pd.read_excel(
    "data/reports/4Q25 - Historical Data.xlsx",
    sheet_name="Balance Sheet - Assets",
    header=None
)

liab_2025 = pd.read_excel(
    "data/reports/4Q25 - Historical Data.xlsx",
    sheet_name="Balance Sheet - Liabilities",
    header=None
)

print("=== ASSETS ===")
print(assets_2025.head(15).to_string(index=False))

print("\n=== LIABILITIES ===")
print(liab_2025.head(15).to_string(index=False))