"""
RECORD CHECK  -  my version
===========================

Name  : naserallah terkawi
Lane  :  AI / Cyber / IT      (delete two)
Date  : 4/10

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

import pandas as pd

import matplotlib.pyplot as plt

# ==================================================================== LOAD
df = pd.read_csv("servers.csv")


# ================================================================= PROCESS
df["percent"] = (df["used_gb"] / df["total_gb"]) * 100

df["status"] = df["percent"].apply(
    lambda p: "OVER LIMIT" if p >= 100 else ("WARNING" if p >= 90 else "OK")
)


# ================================================================== OUTPUT
print(df)

print("\nRows that are not OK:")
print(df[df["status"] != "OK"])

print("\nCount per status:")
print(df.groupby("status")["hostname"].count())

df.to_csv("servers_report.csv", index=False)

df["status"].value_counts().plot(kind="bar")

plt.title("Servers per Status")
plt.xlabel("Status")
plt.ylabel("Count")
plt.xticks(rotation=0)
plt.savefig("servers_status.png")
plt.show()