
import pandas as pd
import os

from sklearn.model_selection import GroupShuffleSplit

print("Campaign-Based Data Splitting Started!")

# Load duplicate audit dataset
df = pd.read_csv("outputs/duplicate_audit.csv")

print("Dataset Loaded Successfully!")
print("Total Messages:", len(df))

# Check required columns
required_columns = [
    "body_text",
    "label",
    "campaign_group",
    "duplicate_group"
]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

# Split messages by campaign group
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_index, test_index = next(
    splitter.split(
        df,
        groups=df["campaign_group"]
    )
)

train_df = df.iloc[train_index].copy()
test_df = df.iloc[test_index].copy()

# Check campaign separation
train_campaigns = set(train_df["campaign_group"])
test_campaigns = set(test_df["campaign_group"])

common_campaigns = train_campaigns.intersection(
    test_campaigns
)

# Check duplicate group leakage
train_duplicates = set(train_df["duplicate_group"])
test_duplicates = set(test_df["duplicate_group"])

common_duplicates = train_duplicates.intersection(
    test_duplicates
)

print("\nCampaign Split Results")
print("----------------------")
print("Training Messages:", len(train_df))
print("Testing Messages:", len(test_df))
print("Training Campaigns:", len(train_campaigns))
print("Testing Campaigns:", len(test_campaigns))

print("\nCommon Campaigns:", len(common_campaigns))
print("Common Duplicate Groups:", len(common_duplicates))

if common_campaigns:
    raise ValueError("Campaign Leakage Detected!")

if common_duplicates:
    raise ValueError(
        "Duplicate Group Leakage Detected! "
        "Review duplicate groups before training."
    )

# Save datasets
os.makedirs("outputs", exist_ok=True)

train_df.to_csv(
    "outputs/train_messages.csv",
    index=False
)

test_df.to_csv(
    "outputs/test_messages.csv",
    index=False
)

print("\nCampaign Separation Verified Successfully!")
print("Training Dataset: outputs/train_messages.csv")
print("Testing Dataset: outputs/test_messages.csv")
