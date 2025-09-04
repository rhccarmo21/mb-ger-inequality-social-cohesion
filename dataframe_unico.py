import pandas as pd
import os
from functools import reduce

# Diretórios
clean_dir = "/home/abv/pro/dspo/desigualdade_coesao_alemanha/data/clean"
final_dir = "/home/abv/pro/dspo/desigualdade_coesao_alemanha/data/final"
os.makedirs(final_dir, exist_ok=True)

# Lista de CSVs limpos
csv_files = [f for f in os.listdir(clean_dir) if f.endswith(".csv")]

# Função para ler e preparar cada CSV
def prepare_csv(file_path):
    df = pd.read_csv(file_path)
    indicator_name = os.path.basename(file_path).replace(".csv", "")
    # Mantém apenas Country Name, Country Code e anos
    cols = ["Country Name", "Country Code"] + [str(y) for y in range(1990, 2018)]
    df = df.loc[:, df.columns.intersection(cols)]
    # Renomeia colunas de anos adicionando sufixo do indicador
    df_renamed = df.rename(columns={str(y): f"{indicator_name}_{y}" for y in range(1990, 2018)})
    return df_renamed

# Lista de DataFrames preparados
dfs = [prepare_csv(os.path.join(clean_dir, f)) for f in csv_files]

# Função para unir DataFrames progressivamente pelo Country Code
def merge_dfs(dfs):
    from functools import reduce
    merged_df = reduce(lambda left, right: pd.merge(left, right, on=["Country Name", "Country Code"], how="outer"), dfs)
    return merged_df

# Unir todos os CSVs em um único DataFrame
final_df = merge_dfs(dfs)

# Salvar resultado
final_csv_path = os.path.join(final_dir, "alemanha_multi_indicadores_1990_2017.csv")
final_df.to_csv(final_csv_path, index=False)
print(f"✅ Todos os indicadores unidos e salvos em: {final_csv_path}")
