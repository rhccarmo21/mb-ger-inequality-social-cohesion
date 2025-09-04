import zipfile
import os
import shutil

# Diretórios
raw_dir = "/home/abv/pro/dspo/desigualdade_coesao_alemanha/data/raw"
processed_dir = "/home/abv/pro/dspo/desigualdade_coesao_alemanha/data/processed"

# Cria a pasta processed se não existir
os.makedirs(processed_dir, exist_ok=True)

# Lista todos os arquivos zip na pasta raw
zip_files = [f for f in os.listdir(raw_dir) if f.endswith(".zip")]

for zip_file in zip_files:
    zip_path = os.path.join(raw_dir, zip_file)
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        # Extrai todos os arquivos temporariamente
        zip_ref.extractall(processed_dir)

# Opcional: renomear arquivos CSV principais para algo mais limpo
for f in os.listdir(processed_dir):
    if f.endswith(".csv") and f.startswith("API_"):
        old_path = os.path.join(processed_dir, f)
        new_name = f.split("_DS2")[0] + ".csv"  # remove sufixo técnico
        new_path = os.path.join(processed_dir, new_name)
        shutil.move(old_path, new_path)

print(f"✅ Todos os arquivos descompactados e salvos em: {processed_dir}")
