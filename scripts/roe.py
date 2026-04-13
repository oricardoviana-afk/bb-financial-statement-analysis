import pandas as pd

df = pd.read_csv("data/bb_financials.csv")

df["equity"] = df["total_assets"] - df["total_liabilities"]
df["roe"] = df["net_income"] / df["equity"]

print(df[["year", "net_income", "equity", "roe"]])

df[["year", "net_income", "equity", "roe"]].to_csv(
    "outputs/roe.csv",
    index=False
)

print("\nArquivo salvo em: outputs/roe.csv")