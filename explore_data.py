
import pandas as pd
import os

folder_path = "."

files = [f for f in os.listdir(folder_path) if f.endswith(".csv")]

for file in files:
    print("\n" + "=" * 50)
    print("FILE:", file)
    print("=" * 50)

    data = pd.read_csv(os.path.join(folder_path, file))

    print("\nFirst 5 Rows:")
    print(data.head())

    print("\nDataset Shape:")
    print(data.shape)

    print("\nColumn Names:")
    print(data.columns.tolist())
