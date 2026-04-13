import pandas as pd

# =========================
# 2023
# =========================
loan_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Loan Portfolio", header=None)
fee_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Fee Income", header=None)
assets_2023 = pd.read_excel("data/reports/4Q23 - Historical Data.xlsx", sheet_name="Assets - Accounting", header=None)

# =========================
# 2024
# =========================
loan_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Loan Portfolio", header=None)
fee_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Fee Income", header=None)
assets_2024 = pd.read_excel("data/reports/4Q24 - Historical Data.xlsx", sheet_name="Assets - Accounting", header=None)

# =========================
# 2025
# =========================
loan_2025 = pd.read_excel("data/reports/4Q25 - Historical Data.xlsx", sheet_name="Loan Portfolio", header=None)
fee_2025 = pd.read_excel("data/reports/4Q25 - Historical Data.xlsx", sheet_name="Fee Income", header=None)

print("2023 Loan Portfolio Dec/23:", loan_2023.iloc[6, 40])
print("2024 Loan Portfolio Dec/24:", loan_2024.iloc[6, 44])
print("2025 Loan Portfolio Dec/25:", loan_2025.iloc[5, 36])

print("2023 Fee Income 4Q23:", fee_2023.iloc[5, 72])
print("2024 Fee Income 4Q24:", fee_2024.iloc[6, 76])
print("2025 Fee Income 4Q25:", fee_2025.iloc[5, 48])

print("2023 Total Assets Dec/23:", assets_2023.iloc[5, 40])
print("2024 Total Assets Dec/24:", assets_2024.iloc[5, 44])
