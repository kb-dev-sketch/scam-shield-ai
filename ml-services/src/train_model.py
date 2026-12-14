import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
# Load datasets
train_df = pd.read_csv("dataset/large_dataset/train.csv")
val_df = pd.read_csv("dataset/large_dataset/validation.csv")
test_df = pd.read_csv("dataset/large_dataset/test.csv")

# Separate input and target
X_train = train_df["text"]
y_train = train_df["label"]

X_val = val_df["text"]
y_val = val_df["label"]

X_test = test_df["text"]
y_test = test_df["label"]

# Initialize TF-IDF
vectorizer = TfidfVectorizer(max_features=10000)

# Fit only on training data
X_train_tfidf = vectorizer.fit_transform(X_train)

# Transform validation and test data
X_val_tfidf = vectorizer.transform(X_val)
X_test_tfidf = vectorizer.transform(X_test)

print("Train shape:", X_train_tfidf.shape)
print("Validation shape:", X_val_tfidf.shape)
print("Test shape:", X_test_tfidf.shape)
print("Vocabulary size:", len(vectorizer.vocabulary_))
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

# Create model
model = LogisticRegression(
    max_iter=1000,
      class_weight={
        "scam": 1.5,
        "safe": 1.0,
        "spam": 1.0
    }
)
# Train model
model.fit(X_train_tfidf, y_train)

# Validation predictions
y_val_pred = model.predict(X_val_tfidf)

# Evaluate
print("\nValidation Accuracy:")
print(accuracy_score(y_val, y_val_pred))

print("\nClassification Report:")
print(classification_report(y_val, y_val_pred))
# Find missed scam messages
missed_scams = val_df[
    (y_val == "scam") &
    (y_val_pred == "safe")
]

print("\nMissed Scam Messages:")
print(missed_scams[["text", "label", "family", "channel"]].head(10))
print("\nMissed Scam Analysis:")

print(
    missed_scams["family"]
    .value_counts()
    .head(15)
)

print("\nMissed Scam by Channel:")

print(
    missed_scams["channel"]
    .value_counts()
)
# Confusion Matrix
cm = confusion_matrix(
    y_val,
    y_val_pred,
    labels=["scam", "safe", "spam"]
)

print("\nConfusion Matrix:")
print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["scam", "safe", "spam"]
)

disp.plot(cmap="Blues")
plt.show()

