import pandas as pd

df = pd.read_csv("data/bb_financials.csv")

df["loan_growth"] = df["loan_portfolio"].pct_change()

print(df[["year", "loan_portfolio", "loan_growth"]])

df[["year", "loan_portfolio", "loan_growth"]].to_csv(
    "outputs/loan_growth.csv",
    index=False
)

print("\nArquivo salvo em: outputs/loan_growth.csv")