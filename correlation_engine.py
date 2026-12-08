
import pandas as pd
import networkx as nx

DATA_PATH = "data/anomaly_results.csv"

SIGNALS = {
    "status_check_requests": "Excessive status-check API traffic",
    "api_latency_ms": "High API response latency",
    "http_503_rate": "HTTP 503 server errors",
    "technical_failure_rate": "High technical failure rate",
    "pending_transaction_rate": "Increase in pending transactions",
    "network_latency_ms": "Network latency",
    "server_cpu_percent": "High server CPU utilization"
}

DEPENDENCIES = [
    ("status_check_requests", "api_latency_ms"),
    ("api_latency_ms", "http_503_rate"),
    ("http_503_rate", "technical_failure_rate"),
    ("technical_failure_rate", "pending_transaction_rate"),
    ("network_latency_ms", "api_latency_ms"),
    ("server_cpu_percent", "api_latency_ms")
]

def investigate():
    df = pd.read_csv(DATA_PATH)

    normal = df[df["incident"] == 0]
    detected = df[df["ai_anomaly"] == 1]

    if detected.empty:
        print("No anomalies available for investigation.")
        return

    baseline = normal[SIGNALS.keys()].median()
    current = detected[SIGNALS.keys()].median()

    graph = nx.DiGraph()
    graph.add_edges_from(DEPENDENCIES)

    results = []

    for column, description in SIGNALS.items():
        base = baseline[column]
        observed = current[column]

        if base <= 0:
            deviation = 0
        else:
            deviation = ((observed - base) / base) * 100

        results.append({
            "signal": column,
            "description": description,
            "baseline": round(base, 2),
            "observed": round(observed, 2),
            "deviation_percent": round(deviation, 2)
        })

    report = pd.DataFrame(results)
    report = report.sort_values(
        "deviation_percent", ascending=False
    )

    print("\nBANKPULSE AI - FAILURE CORRELATION ENGINE")
    print("----------------------------------------")
    print("Anomalous records investigated:", len(detected))

    print("\nSignal deviation from normal baseline:")
    print(report.to_string(index=False))

    print("\nUPI SYSTEM DEPENDENCY PATHS:")
    for source, target in graph.edges():
        print(f"{source} -> {target}")

    report.to_csv("data/root_cause_report.csv", index=False)

    print("\nRoot cause report saved to data/root_cause_report.csv")
    print("Note: Rankings indicate contributing signals, not proven causation.")

if __name__ == "__main__":
    investigate()