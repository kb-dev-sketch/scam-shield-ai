import pandas as pd

df = pd.read_csv("dataset/large_dataset/train.csv")

print("Dataset shape:", df.shape)

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

print("\nChannel distribution:")
print(df["channel"].value_counts())

print("\nOrigin distribution:")
print(df["origin"].value_counts())
print("\nLabel Distribution:")
print(df["label"].value_counts())
# Check duplicate messages
print("\nDuplicate messages:")
print(df["text"].duplicated().sum())

# Inspect rows where family is missing
print("\nMissing family examples:")
print(df[df["family"].isnull()].head(5))
print("\nFamily distribution:")
print(df["family"].value_counts(dropna=False))

print("\nUnique labels:")
print(df["label"].unique())