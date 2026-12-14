import pandas as pd;
df=pd.read_csv("dataset/large_dataset/train.csv")
# select input and target
X=df["text"]
y=df["label"]

print("Input shape:", X.shape)
print("Target shape:", y.shape)

print("\nSample input:")
print(X.head())

print("\nSample target:")
print(y.head())