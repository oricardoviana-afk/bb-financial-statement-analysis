import pandas as pd

# ========= 2023 =========
income_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Statement Income", header=None)
loan_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Loan Portfolio", header=None)
fee_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Fee Income", header=None)
assets_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Assets - Accounting", header=None)
liab_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Liability - Accounting", header=None)

# ========= 2024 =========
income_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Statement Income", header=None)
loan_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Loan Portfolio", header=None)
fee_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Fee Income", header=None)
assets_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Assets - Accounting", header=None)
liab_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Liability - Accounting", header=None)

# ========= 2025 =========
income_2025 = pd.read_excel("data/reports/4Q25 - Historical Data.xlsx", sheet_name="Income Statement ", header=None)
loan_2025 = pd.read_excel("data/reports/4Q25 - Historical Data.xlsx", sheet_name="Loan Portfolio", header=None)
fee_2025 = pd.read_excel("data/reports/4Q25 - Historical Data.xlsx", sheet_name="Fee Income", header=None)

data = [
    {
        "year": 2023,
        "net_income": income_2023.iloc[33, 40],
        "loan_portfolio": loan_2023.iloc[6, 40],
        "service_fee_income": fee_2023.iloc[5, 72],
        "total_assets": assets_2023.iloc[5, 40],
        "total_liabilities": liab_2023.iloc[5, 40],
    },
    {
        "year": 2024,
        "net_income": income_2024.iloc[33, 44],
        "loan_portfolio": loan_2024.iloc[6, 44],
        "service_fee_income": fee_2024.iloc[6, 76],
        "total_assets": assets_2024.iloc[5, 44],
        "total_liabilities": liab_2024.iloc[5, 44],
    },
{
    "year": 2025,
    "net_income": income_2025.iloc[39, 4],
    "loan_portfolio": loan_2025.iloc[5, 36],
    "service_fee_income": fee_2025.iloc[5, 48],
    "total_assets": 2451620707697.6084,
    "total_liabilities": 2433868148833.08,
},
]

df = pd.DataFrame(data)

print(df)

df.to_csv("data/bb_financials.csv", index=False)
print("\nArquivo salvo em: data/bb_financials.csv")