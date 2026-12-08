import pandas as pd
import numpy as np

INPUT_FILE = "data/upi_operations.csv"
OUTPUT_FILE = "data/prediction_results.csv"

df = pd.read_csv(INPUT_FILE)

# Operational signals used for risk analysis
signals = {
    "status_check_requests": 1.0,
    "api_latency_ms": 1.2,
    "http_503_rate": 1.5,
    "technical_failure_rate": 1.5,
    "pending_transaction_rate": 1.3,
    "network_latency_ms": 1.0,
    "server_cpu_percent": 0.8
}

# Learn normal operating thresholds from non-incident records
normal = df[df["incident"] == 0]

thresholds = {
    col: normal[col].quantile(0.95)
    for col in signals
}

# Calculate operational risk for every record
risk_scores = []
risk_reasons = []

for _, row in df.iterrows():
    score = 0
    reasons = []

    for col, weight in signals.items():
        value = row[col]
        limit = thresholds[col]

        if value > limit:
            excess = (value - limit) / max(abs(limit), 0.01)
            contribution = min(excess * 30, 100) * weight
            score += contribution
            reasons.append(col)

    score = min(round(score * 10 / sum(signals.values()), 2), 100)

    if score >= 60:
        level = "HIGH"
    elif score >= 25:
        level = "MEDIUM"
    else:
        level = "LOW"

    risk_scores.append(score)
    risk_reasons.append(", ".join(reasons) if reasons else "No abnormal signals")

df["risk_score"] = risk_scores
df["risk_level"] = [
    "HIGH" if x >= 60 else "MEDIUM" if x >= 25 else "LOW"
    for x in risk_scores
]
df["risk_reasons"] = risk_reasons

# Save results
df.to_csv(OUTPUT_FILE, index=False)

print("\n======================================")
print(" BANKPULSE AI - PREDICTIVE RISK ENGINE")
print("======================================")

print("\nRisk distribution:")
print(df["risk_level"].value_counts())

print("\nLatest operational risk:")
print(df[[
    "timestamp",
    "risk_score",
    "risk_level",
    "risk_reasons"
]].tail(10).to_string(index=False))

print("\nPrediction report saved to:", OUTPUT_FILE)
print("\nPREDICTIVE RISK ANALYSIS COMPLETED")