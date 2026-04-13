import pandas as pd

df = pd.read_csv("data/bb_financials.csv")

df["net_income_growth"] = df["net_income"].pct_change()

print(df[["year", "net_income", "net_income_growth"]])

df[["year", "net_income", "net_income_growth"]].to_csv(
    "outputs/net_income_growth.csv",
    index=False
)

print("\nArquivo salvo em: outputs/net_income_growth.csv")