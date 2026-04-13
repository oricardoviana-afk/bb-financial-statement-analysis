from pathlib import Path
import pandas as pd

reports_path = Path("data/reports")

print("Arquivos encontrados:\n")
for file in reports_path.iterdir():
    print(file.name)

print("\n" + "=" * 60)

excel_files = list(reports_path.glob("*.xlsx")) + list(reports_path.glob("*.xls"))

if not excel_files:
    print("Nenhum arquivo Excel encontrado em data/reports")
else:
    for file in excel_files:
        print(f"\nArquivo: {file.name}")
        try:
            xls = pd.ExcelFile(file)
            print("Abas encontradas:")
            for sheet in xls.sheet_names:
                print(f" - {sheet}")
        except Exception as e:
            print(f"Erro ao abrir {file.name}: {e}")