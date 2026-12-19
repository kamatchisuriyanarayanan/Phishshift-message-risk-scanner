
import joblib
import re

print("Risk Explanation System Started!")

# Load trained model and TF-IDF vectorizer
model = joblib.load("models/logistic_regression.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")

# Risk-related phrases
risk_keywords = [
    "verify your account",
    "urgent action",
    "click here",
    "account suspended",
    "claim your reward",
    "update your password",
    "limited time",
    "immediately",
    "confirm your details",
    "unusual activity"
]

url_pattern = r"https?://\S+|www\.\S+|bit\.ly|tinyurl"


def explain_risk(message):

    message = str(message)

    # Convert message into TF-IDF features
    message_features = tfidf.transform([message])

    # Get phishing probability
    probabilities = model.predict_proba(message_features)[0]

    phishing_index = list(model.classes_).index("Phishing")

    phishing_probability = probabilities[phishing_index]

    confidence = phishing_probability * 100

    # Detect risk cues
    detected_cues = []

    lower_message = message.lower()

    for keyword in risk_keywords:
        if keyword in lower_message:
            detected_cues.append(
                "Suspicious phrase: " + keyword
            )

    if re.search(url_pattern, lower_message):
        detected_cues.append("Contains a URL pattern")

    # Classification with abstain option
    if phishing_probability >= 0.60:

        result = "Phishing"
        explanation = "The model detected a high phishing probability."

    elif phishing_probability <= 0.40:

        result = "Legitimate"
        explanation = "The model detected a low phishing probability."

    else:

        result = "Abstain - Unable to Decide"
        explanation = "The model confidence is uncertain. Manual review is recommended."

    # Display results
    print("\nMessage Risk Analysis")
    print("--------------------------")

    print("Message:", message)
    print("Prediction:", result)
    print("Phishing Probability:", round(confidence, 2), "%")
    print("Explanation:", explanation)

    if detected_cues:
        print("Detected Risk Cues:")
        for cue in detected_cues:
            print("-", cue)
    else:
        print("Detected Risk Cues: No predefined cues found.")

    print("\nSafety Notice:")
    print("This classification is decision support, not a guarantee of safety.")
    print("Do not click suspicious links or share personal credentials.")

    return result


# Test messages
test_messages = [
    "Urgent action required! Verify your account immediately.",
    "Your monthly salary statement is available.",
    "Please review the payroll update in the official employee portal."
]

for message in test_messages:
    explain_risk(message)

print("\nRisk Explanation Completed Successfully!")
