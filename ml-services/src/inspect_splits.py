import pandas as pd

base_path = "dataset/large_dataset/"

for split in ["train", "validation", "test"]:
    df = pd.read_csv(base_path + split + ".csv")

    print(f"\n--- {split.upper()} ---")
    print("Shape:", df.shape)
    print("\nLabel distribution:")
    print(df["label"].value_counts())
    print("\nMissing values:")
    print(df.isnull().sum())