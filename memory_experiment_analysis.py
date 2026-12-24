"""
Biological Basis of Learning and Memory — analysis code
PSY102 Biological Processes | PSY103 Foundations of Psychology Lab

IMPORTANT:
- The included rows are synthetic demonstration data.
- Replace them only with consented, de-identified observations.
- This is an original classroom demonstration, not a standardized clinical test.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Replace this synthetic example with your approved, anonymised dataset.
data = [
    ("P01", 9, 7), ("P02", 8, 6), ("P03", 10, 8),
    ("P04", 7, 6), ("P05", 11, 9), ("P06", 8, 7),
    ("P07", 6, 5), ("P08", 9, 7), ("P09", 10, 8),
    ("P10", 7, 5)
]

df = pd.DataFrame(
    data,
    columns=["participant_code", "immediate_recall", "delayed_recall"]
)

# Scoring and descriptive retention ratio
df["retention_percent"] = np.where(
    df["immediate_recall"] > 0,
    100 * df["delayed_recall"] / df["immediate_recall"],
    np.nan
)
df["difference_immediate_minus_delayed"] = (
    df["immediate_recall"] - df["delayed_recall"]
)

print("\\nPARTICIPANT DATA")
print(df.to_string(index=False))

print("\\nDESCRIPTIVE SUMMARY")
summary = df[["immediate_recall", "delayed_recall"]].agg(
    ["count", "mean", "std", "min", "max"]
).T
print(summary.round(2))

print("\\nMEAN PAIRED DIFFERENCE:",
      round(df["difference_immediate_minus_delayed"].mean(), 2), "words")
print("MEAN DESCRIPTIVE RETENTION:",
      round(df["retention_percent"].mean(), 1), "%")

# Participant-level comparison chart
x = np.arange(len(df))
width = 0.38
plt.figure(figsize=(10, 5))
plt.bar(x - width/2, df["immediate_recall"], width, label="Immediate")
plt.bar(x + width/2, df["delayed_recall"], width, label="Delayed")
plt.xticks(x, df["participant_code"])
plt.ylabel("Correct words recalled (0–12)")
plt.xlabel("Participant code")
plt.title("Immediate and delayed verbal recall")
plt.ylim(0, 12)
plt.legend()
plt.tight_layout()
plt.savefig("participant_recall_comparison.png", dpi=200)
plt.show()

# Group mean chart
means = df[["immediate_recall", "delayed_recall"]].mean()
plt.figure(figsize=(6, 4))
plt.bar(means.index, means.values)
plt.ylabel("Mean correct words recalled")
plt.title("Group mean recall by condition")
plt.ylim(0, 12)
plt.tight_layout()
plt.savefig("group_mean_recall.png", dpi=200)
plt.show()

# Export the processed table for the lab dossier
df.to_csv("memory_experiment_scored_data.csv", index=False)
print("\\nSaved charts and memory_experiment_scored_data.csv")
