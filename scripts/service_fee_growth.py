import pandas as pd

df = pd.read_csv("data/bb_financials.csv")

df["service_fee_growth"] = df["service_fee_income"].pct_change()

print(df[["year", "service_fee_income", "service_fee_growth"]])

df[["year", "service_fee_income", "service_fee_growth"]].to_csv(
    "outputs/service_fee_growth.csv",
    index=False
)

print("\nArquivo salvo em: outputs/service_fee_growth.csv")