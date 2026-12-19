
import pandas as pd
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB

print("Machine Learning Model Training Started!")

# Load training and testing datasets
train_df = pd.read_csv("outputs/train_messages.csv")
test_df = pd.read_csv("outputs/test_messages.csv")

print("Training and Testing Data Loaded!")

# Separate input and output
X_train_text = train_df["body_text"].fillna("").astype(str)
X_test_text = test_df["body_text"].fillna("").astype(str)

y_train = train_df["label"]
y_test = test_df["label"]

# Convert text into TF-IDF features
# Fit only on training data to prevent data leakage
tfidf = TfidfVectorizer(
    max_features=5000,
    stop_words="english",
    ngram_range=(1, 2)
)

X_train = tfidf.fit_transform(X_train_text)
X_test = tfidf.transform(X_test_text)

print("\nTF-IDF Feature Extraction Completed!")
print("Training Features:", X_train.shape)
print("Testing Features:", X_test.shape)

# Model 1: Logistic Regression
logistic_model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

logistic_model.fit(X_train, y_train)

print("\nLogistic Regression Training Completed!")

# Model 2: Multinomial Naive Bayes
nb_model = MultinomialNB()

nb_model.fit(X_train, y_train)

print("Naive Bayes Training Completed!")

# Create models folder
os.makedirs("models", exist_ok=True)

# Save trained models
joblib.dump(
    logistic_model,
    "models/logistic_regression.pkl"
)

joblib.dump(
    nb_model,
    "models/naive_bayes.pkl"
)

joblib.dump(
    tfidf,
    "models/tfidf_vectorizer.pkl"
)

print("\nModels Saved Successfully!")

print("1. Logistic Regression")
print("2. Multinomial Naive Bayes")
print("3. TF-IDF Vectorizer")

print("\nModel Training Completed Successfully!")
