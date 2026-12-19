
import pandas as pd
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer

print("Feature Extraction Started!")

# Load duplicate audit dataset
df = pd.read_csv("outputs/duplicate_audit.csv")

# Select message text
messages = df["body_text"].fillna("").astype(str)

# Initialize TF-IDF Vectorizer
tfidf = TfidfVectorizer(
    max_features=5000,
    stop_words="english",
    ngram_range=(1, 2)
)

# Convert text into numerical features
X = tfidf.fit_transform(messages)

print("\nTF-IDF Feature Extraction Completed!")

print("Total Messages:", X.shape[0])
print("Total Features:", X.shape[1])

# Create output folder
os.makedirs("outputs", exist_ok=True)
os.makedirs("models", exist_ok=True)

# Save TF-IDF feature matrix
joblib.dump(X, "outputs/tfidf_features.pkl")

# Save vectorizer
joblib.dump(tfidf, "models/tfidf_vectorizer.pkl")

print("\nTF-IDF Features Saved Successfully!")
print("Feature Matrix: outputs/tfidf_features.pkl")
print("Vectorizer: models/tfidf_vectorizer.pkl")
