
from sklearn.feature_extraction.text import TfidfVectorizer
messages=[
      "Your bank account is blocked",
     "Share your OTP immediately",
     "Your appointment is confirmed"
]
# Create tf-idf vectorizer
vectorizer = TfidfVectorizer()

# Convert text into numerical features
tfidf_matrix = vectorizer.fit_transform(messages)

#display vocabulary
print("Vocabulary:")
print(vectorizer.get_feature_names_out())

# Display numerical representation
print("\nTF_IDF Matrix:")
print(tfidf_matrix.toarray())