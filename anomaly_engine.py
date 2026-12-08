
import pandas as pd
from sklearn.ensemble import IsolationForest

DATA_PATH = "data/upi_operations.csv"

def detect_anomalies():
    df = pd.read_csv(DATA_PATH)

    features = [
        "status_check_requests",
        "api_latency_ms",
        "http_503_rate",
        "technical_failure_rate",
        "pending_transaction_rate",
        "network_latency_ms",
        "server_cpu_percent"
    ]

    model = IsolationForest(
        n_estimators=150,
        contamination=0.05,
        random_state=42
    )

    df["anomaly_prediction"] = model.fit_predict(df[features])
    df["ai_anomaly"] = (df["anomaly_prediction"] == -1).astype(int)

    print("\nBANKPULSE AI - ANOMALY DETECTION")
    print("--------------------------------")
    print("Total records:", len(df))
    print("AI anomalies detected:", int(df["ai_anomaly"].sum()))
    print("Known simulated incident records:", int(df["incident"].sum()))

    detected = df[df["ai_anomaly"] == 1]

    print("\nSample detected anomalies:")
    print(detected[
        ["timestamp", "status_check_requests",
         "api_latency_ms", "technical_failure_rate"]
    ].head(10).to_string(index=False))

    df.to_csv("data/anomaly_results.csv", index=False)
    print("\nResults saved to data/anomaly_results.csv")

    return df

if __name__ == "__main__":
    detect_anomalies()