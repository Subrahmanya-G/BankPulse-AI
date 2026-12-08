
import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

ROWS = 2880
timestamps = pd.date_range(
    start="2026-12-01 00:00:00",
    periods=ROWS,
    freq="min"
)

df = pd.DataFrame({"timestamp": timestamps})

# Normal simulated UPI operations
df["status_check_requests"] = np.random.normal(120, 15, ROWS).clip(50).astype(int)
df["api_latency_ms"] = np.random.normal(180, 25, ROWS).clip(80)
df["http_503_rate"] = np.random.uniform(0, 1, ROWS)
df["technical_failure_rate"] = np.random.uniform(0.5, 2, ROWS)
df["pending_transaction_rate"] = np.random.uniform(1, 3, ROWS)
df["network_latency_ms"] = np.random.normal(45, 8, ROWS).clip(10)
df["server_cpu_percent"] = np.random.normal(45, 8, ROWS).clip(15, 85)

df["incident"] = 0

# Simulated UPI disruption window
start, end = 1200, 1320

df.loc[start:end, "status_check_requests"] *= 4
df.loc[start:end, "api_latency_ms"] *= 3
df.loc[start:end, "http_503_rate"] += 15
df.loc[start:end, "technical_failure_rate"] += 12
df.loc[start:end, "pending_transaction_rate"] += 10
df.loc[start:end, "network_latency_ms"] *= 2
df.loc[start:end, "server_cpu_percent"] += 35
df.loc[start:end, "incident"] = 1

# Keep values within realistic ranges
df["api_latency_ms"] = df["api_latency_ms"].clip(50, 3000).round(2)
df["http_503_rate"] = df["http_503_rate"].clip(0, 100).round(2)
df["technical_failure_rate"] = df["technical_failure_rate"].clip(0, 100).round(2)
df["pending_transaction_rate"] = df["pending_transaction_rate"].clip(0, 100).round(2)
df["network_latency_ms"] = df["network_latency_ms"].clip(5, 1000).round(2)
df["server_cpu_percent"] = df["server_cpu_percent"].clip(0, 100).round(2)

Path("data").mkdir(exist_ok=True)
df.to_csv("data/upi_operations.csv", index=False)

print("BANKPULSE AI - DATA GENERATION COMPLETE")
print("Total records:", len(df))
print("Simulated incident records:", int(df["incident"].sum()))
print("CSV saved to: data/upi_operations.csv")
