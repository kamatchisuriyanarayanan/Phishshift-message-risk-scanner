
import pandas as pd
import joblib
import os

print("Robustness Testing Started!")

# Load testing dataset
df = pd.read_csv("outputs/test_messages.csv")

# Load trained model and vectorizer
model = joblib.load("models/logistic_regression.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")

# Create message variations
def create_variations(message):

    message = str(message)

    return {
        "Original": message,
        "Uppercase": message.upper(),
        "Lowercase": message.lower(),
        "Extra Spaces": "  ".join(message.split()),
        "Punctuation": message + " !!!"
    }


# Prediction function
def get_prediction(message):

    features = tfidf.transform([message])

    prediction = model.predict(features)[0]

    probabilities = model.predict_proba(features)[0]

    phishing_index = list(model.classes_).index("Phishing")

    phishing_probability = probabilities[phishing_index]

    return prediction, phishing_probability


results = []

# Test messages
for index, row in df.iterrows():

    original_message = str(row["body_text"])

    variations = create_variations(original_message)

    original_prediction, original_probability = get_prediction(
        original_message
    )

    for variation_name, variation_text in variations.items():

        prediction, probability = get_prediction(
            variation_text
        )

        probability_change = abs(
            original_probability - probability
        )

        results.append({
            "message_id": row["message_id"],
            "campaign_group": row["campaign_group"],
            "variation": variation_name,
            "prediction": prediction,
            "phishing_probability": round(probability, 4),
            "probability_change": round(probability_change, 4)
        })


# Convert results into DataFrame
results_df = pd.DataFrame(results)

# Calculate robustness statistics
average_drift = results_df[
    results_df["variation"] != "Original"
]["probability_change"].mean()

prediction_changes = results_df.groupby(
    "message_id"
).apply(
    lambda group: (
        group["prediction"] !=
        group.loc[
            group["variation"] == "Original",
            "prediction"
        ].iloc[0]
    ).sum()
).sum()

print("\nRobustness Testing Results")
print("--------------------------")

print("Total Test Messages:", len(df))
print("Total Variations Tested:", len(results_df))

print(
    "Average Probability Drift:",
    round(average_drift * 100, 2),
    "%"
)

print(
    "Prediction Changes Across Variations:",
    prediction_changes
)

# Save results
os.makedirs("outputs", exist_ok=True)

results_df.to_csv(
    "outputs/robustness_results.csv",
    index=False
)

print("\nRobustness Testing Completed Successfully!")
print("Results Saved: outputs/robustness_results.csv")
