
import pandas as pd
import os
import re

# Load raw dataset
df = pd.read_csv("dataset/messages.csv")

print("Data Cleaning Started!")

# 1. Check dataset shape
print("\nOriginal Dataset Shape:")
print(df.shape)

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Remove missing message text and labels
df = df.dropna(subset=["body_text", "label"])

# 4. Clean message text
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["body_text"] = df["body_text"].apply(clean_text)

# 5. Remove empty messages
df = df[df["body_text"] != ""]

# 6. Detect exact duplicate messages
duplicate_count = df.duplicated(
    subset=["body_text", "label"]
).sum()

print("\nExact Duplicate Messages Found:", duplicate_count)

df = df.drop_duplicates(
    subset=["body_text", "label"],
    keep="first"
)

# 7. Check class distribution
print("\nCleaned Label Distribution:")
print(df["label"].value_counts())

# 8. Check remaining unique messages
print("\nUnique Messages:", df["body_text"].nunique())

# 9. Save cleaned dataset
os.makedirs("outputs", exist_ok=True)

df.to_csv(
    "outputs/cleaned_messages.csv",
    index=False
)

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nCleaned Dataset Saved Successfully!")
