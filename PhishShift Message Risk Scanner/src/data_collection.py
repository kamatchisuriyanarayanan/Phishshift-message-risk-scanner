
import pandas as pd
import random
import os
from datetime import date, timedelta

random.seed(42)

os.makedirs("dataset", exist_ok=True)

phishing_messages = [
    "Your account requires verification. Review the security notice using the provided link.",
    "An unusual sign-in attempt was detected. Confirm your account activity.",
    "Your payment could not be processed. Review the transaction details.",
    "A document is waiting for your approval. Review the shared file.",
    "Your mailbox storage is almost full. Review your storage settings.",
    "Your employee benefits information needs confirmation. Review the notice.",
    "A security alert requires your attention. Check your account activity.",
    "Your subscription payment is pending. Review your billing information.",
    "A payroll update is available. Confirm the requested information.",
    "Your delivery details need verification. Review the shipment notice."
]

legitimate_messages = [
    "Your password was successfully changed. Contact support if you did not make this change.",
    "Your monthly bank statement is now available in your official banking application.",
    "The payroll department has published this month's salary statement.",
    "Your meeting is scheduled for tomorrow at 10 AM.",
    "Your library membership renewal is due next week.",
    "Your course registration has been completed successfully.",
    "Your electricity bill is ready for payment through the official portal.",
    "Your appointment confirmation is available in the booking application.",
    "Your leave request has been received by the HR department.",
    "Your package has been dispatched. Track it through the official application."
]

phishing_variations = [
    " Please review this notice as soon as possible.",
    " Kindly check the details for further information.",
    " This notification requires your attention.",
    " Please review the information provided.",
    " Take a moment to check your account status."
]

legitimate_variations = [
    " Thank you for using our service.",
    " For assistance, contact the official support team.",
    " No further action is required at this time.",
    " Please refer to the official application for details.",
    " This is an automated informational notification."
]

records = []
message_number = 1
start_date = date(2026, 1, 1)

# Generate 200 phishing messages
for i in range(200):
    base = random.choice(phishing_messages)
    variation = random.choice(phishing_variations)

    body = base + variation

    records.append({
        "message_id": f"MSG{message_number:04d}",
        "channel": random.choice(["Email", "SMS"]),
        "subject_or_title": random.choice([
            "Security Notification",
            "Account Alert",
            "Payment Notice",
            "Action Required"
        ]),
        "body_text": body,
        "sanitized_url_features": random.choice([
            "defanged_link_present",
            "shortened_link_indicator",
            "no_link"
        ]),
        "sender_domain_type": random.choice([
            "unknown",
            "lookalike",
            "unverified"
        ]),
        "label": "Phishing",
        "campaign_group": f"PHISH_CAMPAIGN_{i // 20 + 1}",
        "collected_date": str(start_date + timedelta(days=i))
    })

    message_number += 1

# Generate 200 legitimate messages
for i in range(200):
    base = random.choice(legitimate_messages)
    variation = random.choice(legitimate_variations)

    body = base + variation

    records.append({
        "message_id": f"MSG{message_number:04d}",
        "channel": random.choice(["Email", "SMS"]),
        "subject_or_title": random.choice([
            "Account Information",
            "Service Update",
            "Payment Confirmation",
            "General Notification"
        ]),
        "body_text": body,
        "sanitized_url_features": "no_link",
        "sender_domain_type": "verified",
        "label": "Legitimate",
        "campaign_group": f"LEGIT_CAMPAIGN_{i // 20 + 1}",
        "collected_date": str(start_date + timedelta(days=i))
    })

    message_number += 1

# Shuffle records
random.shuffle(records)

df = pd.DataFrame(records)

# Save dataset
output_path = "dataset/messages.csv"
df.to_csv(output_path, index=False)

# Save provenance information
provenance = pd.DataFrame([{
    "dataset_source": "Locally generated synthetic messages",
    "generation_method": "Python templates with controlled wording variations",
    "total_records": len(df),
    "phishing_records": (df["label"] == "Phishing").sum(),
    "legitimate_records": (df["label"] == "Legitimate").sum(),
    "created_date": str(date.today()),
    "safety_note": "No real credentials, personal data or active URLs included"
}])

provenance.to_csv("dataset/data_provenance.csv", index=False)

print("Dataset Created Successfully!")
print("\nTotal Messages:", len(df))
print("\nLabel Distribution:")
print(df["label"].value_counts())

print("\nUnique Message Texts:", df["body_text"].nunique())
print("\nCampaign Groups:", df["campaign_group"].nunique())

print("\nDataset Saved:", output_path)
print("Provenance Saved: dataset/data_provenance.csv")
