import pandas as pd

df = pd.read_csv("data/bb_financials.csv")

numeric_cols = ["net_income", "loan_portfolio", "service_fee_income", "total_assets", "total_liabilities"]

horizontal_df = df.copy()

for col in numeric_cols:
    horizontal_df[f"{col}_growth"] = horizontal_df[col].pct_change()

print(horizontal_df)

horizontal_df.to_csv("outputs/horizontal_analysis.csv", index=False)

print("\nArquivo salvo em: outputs/horizontal_analysis.csv")