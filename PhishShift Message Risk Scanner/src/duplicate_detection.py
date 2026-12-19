
import pandas as pd
import re
import os

print("Near-Duplicate Detection Started!")

# Load cleaned dataset
df = pd.read_csv("outputs/cleaned_messages.csv")

print("Dataset Loaded Successfully!")
print("Total Messages:", len(df))


# Text Normalization
def normalize_text(text):
    text = str(text).lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " URL ", text)

    # Remove special characters
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


df["normalized_text"] = df["body_text"].apply(normalize_text)


# Identify Exact Duplicate Messages
df["duplicate_group"] = (
    df.groupby("normalized_text").ngroup()
)

# Calculate duplicate statistics
group_sizes = df["duplicate_group"].value_counts()

duplicate_groups = group_sizes[group_sizes > 1]

total_duplicates = int(
    group_sizes[group_sizes > 1].sum()
)

print("\nDuplicate Detection Results")
print("---------------------------")

print("Total Messages:", len(df))
print("Unique Message Groups:", len(group_sizes))
print("Duplicate Groups:", len(duplicate_groups))
print("Messages in Duplicate Groups:", total_duplicates)


# Save Duplicate Audit
os.makedirs("outputs", exist_ok=True)

df.to_csv(
    "outputs/duplicate_audit.csv",
    index=False
)


# Save Duplicate Group Summary
summary = (
    df.groupby("duplicate_group")
    .agg(
        message_count=("message_id", "count"),
        labels=("label", lambda x: ", ".join(sorted(set(x))))
    )
    .reset_index()
)

summary.to_csv(
    "outputs/duplicate_group_summary.csv",
    index=False
)

print("\nDuplicate Audit Saved Successfully!")
print("File 1: outputs/duplicate_audit.csv")
print("File 2: outputs/duplicate_group_summary.csv")

print("\nFR-01 Exact Duplicate Audit Completed!")
