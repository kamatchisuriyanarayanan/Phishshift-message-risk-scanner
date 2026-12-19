
import pandas as pd
import joblib
import os

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from rule_based import detect_phishing

print("Model Evaluation Started!")

# Load testing dataset
test_df = pd.read_csv("outputs/test_messages.csv")

X_test_text = test_df["body_text"].fillna("").astype(str)
y_test = test_df["label"].astype(str)

# Load trained models and vectorizer
logistic_model = joblib.load(
    "models/logistic_regression.pkl"
)

nb_model = joblib.load(
    "models/naive_bayes.pkl"
)

tfidf = joblib.load(
    "models/tfidf_vectorizer.pkl"
)

# Transform test messages
X_test = tfidf.transform(X_test_text)

# Generate predictions
logistic_predictions = logistic_model.predict(X_test)
nb_predictions = nb_model.predict(X_test)

# Rule-Based predictions
rule_predictions = [
    detect_phishing(message)[0]
    for message in X_test_text
]

# Evaluation function
def evaluate_model(name, actual, predicted):

    accuracy = accuracy_score(actual, predicted)

    precision = precision_score(
        actual,
        predicted,
        pos_label="Phishing",
        zero_division=0
    )

    recall = recall_score(
        actual,
        predicted,
        pos_label="Phishing",
        zero_division=0
    )

    f1 = f1_score(
        actual,
        predicted,
        pos_label="Phishing",
        zero_division=0
    )

    cm = confusion_matrix(
        actual,
        predicted,
        labels=["Legitimate", "Phishing"]
    )

    tn, fp, fn, tp = cm.ravel()

    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0

    print("\n", name)
    print("--------------------------")
    print("Accuracy:", round(accuracy * 100, 2), "%")
    print("Precision:", round(precision * 100, 2), "%")
    print("Recall:", round(recall * 100, 2), "%")
    print("F1 Score:", round(f1 * 100, 2), "%")
    print("False Positive Rate:", round(fpr * 100, 2), "%")

    print("\nConfusion Matrix:")
    print(cm)

    print("\nClassification Report:")
    print(classification_report(
        actual,
        predicted,
        zero_division=0
    ))

    return {
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1_Score": f1,
        "False_Positive_Rate": fpr
    }


# Evaluate all three methods
results = []

results.append(
    evaluate_model(
        "Rule-Based",
        y_test,
        rule_predictions
    )
)

results.append(
    evaluate_model(
        "Logistic Regression",
        y_test,
        logistic_predictions
    )
)

results.append(
    evaluate_model(
        "Multinomial Naive Bayes",
        y_test,
        nb_predictions
    )
)

# Save comparison results
results_df = pd.DataFrame(results)

os.makedirs("outputs", exist_ok=True)

results_df.to_csv(
    "outputs/model_comparison.csv",
    index=False
)

print("\nModel Comparison")
print(results_df.to_string(index=False))

print("\nModel Evaluation Completed Successfully!")
print("Results Saved: outputs/model_comparison.csv")
