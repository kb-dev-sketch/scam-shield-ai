import pandas as pd 
from sklearn.model_selection import train_test_split

df = pd.read_csv("dataset/scam_messages.csv")

X = df["message"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, 
    y, 
    test_size=0.2,
    random_state=42,
    stratify=y
)
print("Training messages:", len(X_train))
print("Testing messages:", len(X_test))

print("Training labels:")
print(y_train.value_counts())

print("Testing labels:")
print(y_test.value_counts())