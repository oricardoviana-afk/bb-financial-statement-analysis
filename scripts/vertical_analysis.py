import pandas as pd

df = pd.read_csv("data/bb_financials.csv")

vertical_df = df.copy()

vertical_df["net_income_as_pct_assets"] = vertical_df["net_income"] / vertical_df["total_assets"]
vertical_df["loan_portfolio_as_pct_assets"] = vertical_df["loan_portfolio"] / vertical_df["total_assets"]
vertical_df["service_fee_as_pct_assets"] = vertical_df["service_fee_income"] / vertical_df["total_assets"]
vertical_df["liabilities_as_pct_assets"] = vertical_df["total_liabilities"] / vertical_df["total_assets"]

print(vertical_df)

vertical_df.to_csv("outputs/vertical_analysis.csv", index=False)

print("\nArquivo salvo em: outputs/vertical_analysis.csv")