
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("outputs/cleaned_messages.csv")

print("EDA Started Successfully!")

# 1. Dataset Overview
print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

# 2. Statistical Summary
print("\nDataset Description:")
print(df.describe(include="all"))

# 3. Label Distribution
print("\nMessage Label Distribution:")
print(df["label"].value_counts())

# 4. Channel Distribution
print("\nChannel Distribution:")
print(df["channel"].value_counts())

# 5. Campaign Distribution
print("\nCampaign Groups:")
print(df["campaign_group"].nunique())

# Create graph folder
os.makedirs("outputs/graphs", exist_ok=True)

# Graph 1: Label Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="label")
plt.title("Phishing vs Legitimate Messages")
plt.xlabel("Message Label")
plt.ylabel("Number of Messages")
plt.tight_layout()
plt.savefig("outputs/graphs/label_distribution.png")
plt.show()
plt.close()

# Graph 2: Channel Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="channel")
plt.title("Message Channel Distribution")
plt.xlabel("Channel")
plt.ylabel("Number of Messages")
plt.tight_layout()
plt.savefig("outputs/graphs/channel_distribution.png")
plt.show()
plt.close()

# Graph 3: Sender Domain Analysis
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="sender_domain_type", hue="label")
plt.title("Sender Domain Type Analysis")
plt.xlabel("Sender Domain Type")
plt.ylabel("Number of Messages")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("outputs/graphs/sender_domain_analysis.png")
plt.show()
plt.close()

print("\nEDA Completed Successfully!")
print("All Graphs Saved in outputs/graphs/")
