import pandas as pd
import os

# Diretórios
processed_dir = "/home/abv/pro/dspo/desigualdade_coesao_alemanha/data/processed"
clean_dir = "/home/abv/pro/dspo/desigualdade_coesao_alemanha/data/clean"
os.makedirs(clean_dir, exist_ok=True)

# Função para limpar cada CSV
def clean_csv(file_path, start_year=1990, end_year=2017):
    df = pd.read_csv(file_path, skiprows=4)  # Pular linhas de metadados do WDI
    # Seleciona apenas colunas relevantes: Country Name, Country Code e anos 1990-2017
    cols = ["Country Name", "Country Code"] + [str(y) for y in range(start_year, end_year + 1)]
    df_clean = df.loc[:, df.columns.intersection(cols)]
    # Salva arquivo limpo
    base_name = os.path.basename(file_path)
    clean_path = os.path.join(clean_dir, base_name)
    df_clean.to_csv(clean_path, index=False)
    print(f"✅ {base_name} limpo e salvo.")

# Limpa todos os CSVs principais (ignora arquivos Metadata)
for f in os.listdir(processed_dir):
    if f.endswith(".csv") and not f.startswith("Metadata"):
        file_path = os.path.join(processed_dir, f)
        clean_csv(file_path)

print("🎯 Todos os CSVs principais foram limpos e salvos em 'clean/'")
