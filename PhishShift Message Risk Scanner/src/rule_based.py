
import re

print("Rule-Based Phishing Detection Started!")

# Suspicious words and phrases
suspicious_keywords = [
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

# Detect suspicious URL patterns
url_pattern = r"https?://|www\.|bit\.ly|tinyurl"

def detect_phishing(message):

    message = str(message).lower()

    risk_score = 0
    detected_cues = []

    # Check suspicious keywords
    for keyword in suspicious_keywords:

        if keyword in message:
            risk_score += 1
            detected_cues.append(
                "Suspicious phrase: " + keyword
            )

    # Check URL patterns
    if re.search(url_pattern, message):
        risk_score += 2
        detected_cues.append(
            "Contains a URL pattern"
        )

    # Classification
    if risk_score >= 2:
        prediction = "Phishing"

    else:
        prediction = "Legitimate"

    return prediction, risk_score, detected_cues


# Test messages
test_messages = [
    "Urgent action required! Verify your account immediately.",
    "Your monthly salary statement is available.",
    "Click here to claim your reward.",
    "Please update your password through the official portal."
]

print("\nRule-Based Detection Results")
print("--------------------------------")

for message in test_messages:

    prediction, score, cues = detect_phishing(message)

    print("\nMessage:", message)
    print("Prediction:", prediction)
    print("Risk Score:", score)
    print("Detected Cues:", cues)

print("\nRule-Based Detection Completed Successfully!")
