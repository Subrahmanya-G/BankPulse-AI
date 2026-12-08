import pandas as pd
from pathlib import Path
from datetime import datetime

DATA_PATH = Path("data/anomaly_results.csv")
REPORT_PATH = Path("data/incident_response_report.csv")
AUDIT_PATH = Path("data/remediation_audit.csv")
VERIFY_PATH = Path("data/verification_report.csv")

SIGNALS = {
    "status_check_requests": "Repeated UPI status-check requests",
    "api_latency_ms": "High API response latency",
    "http_503_rate": "HTTP 503 server errors",
    "technical_failure_rate": "High technical failure rate",
    "pending_transaction_rate": "Increasing pending transactions",
    "network_latency_ms": "Network latency",
    "server_cpu_percent": "High server CPU utilization"
}

IMPROVEMENT = {
    "status_check_requests": 0.25,
    "api_latency_ms": 0.30,
    "http_503_rate": 0.30,
    "technical_failure_rate": 0.25,
    "pending_transaction_rate": 0.20,
    "network_latency_ms": 0.15,
    "server_cpu_percent": 0.15
}


def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError("Run anomaly_engine.py first.")

    df = pd.read_csv(DATA_PATH)

    required = list(SIGNALS.keys()) + ["ai_anomaly"]
    missing = [col for col in required if col not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    return df


def investigate(df):
    normal = df[df["ai_anomaly"] == 0]
    anomalous = df[df["ai_anomaly"] == 1]

    if normal.empty or anomalous.empty:
        raise ValueError("Normal and anomalous records are required.")

    baseline = normal[list(SIGNALS)].median()
    current = anomalous[list(SIGNALS)].median()

    results = []

    for signal, description in SIGNALS.items():
        base = float(baseline[signal])
        observed = float(current[signal])

        deviation = (
            ((observed - base) / base) * 100 if base > 0 else 0
        )

        results.append({
            "signal": signal,
            "description": description,
            "baseline": round(base, 2),
            "observed": round(observed, 2),
            "deviation_percent": round(deviation, 2)
        })

    report = pd.DataFrame(results)

    return report.sort_values(
        "deviation_percent", ascending=False
    ).reset_index(drop=True), normal, anomalous


def recommend_action(report):
    values = report.set_index("signal")["deviation_percent"]
    actions = []

    recommendations = {
        "status_check_requests": (
            "Review repeated status-check API traffic and apply "
            "approved rate controls and exponential backoff."
        ),
        "api_latency_ms": (
            "Inspect API gateway response time, service queues "
            "and downstream dependencies."
        ),
        "http_503_rate": (
            "Inspect server availability, service health and "
            "HTTP 503 error logs."
        ),
        "network_latency_ms": (
            "Check network paths, connectivity and upstream "
            "network performance."
        ),
        "server_cpu_percent": (
            "Inspect CPU utilisation and workload distribution."
        ),
        "technical_failure_rate": (
            "Review technical failure response codes and "
            "transaction-processing service health."
        ),
        "pending_transaction_rate": (
            "Monitor pending transaction states and verify "
            "transaction outcomes before any retry."
        )
    }

    for signal, action in recommendations.items():
        if values.get(signal, 0) > 30:
            actions.append({
                "signal": signal,
                "action": action
            })

    if not actions:
        actions.append({
            "signal": "general_monitoring",
            "action": "Continue monitoring and investigate logs."
        })

    return actions


def execute_simulated_remediation(report, actions):
    """Demonstration only. Does not modify bank infrastructure."""

    results = []

    for _, row in report.iterrows():
        signal = row["signal"]
        before = float(row["observed"])
        factor = IMPROVEMENT[signal]
        after = before * (1 - factor)

        results.append({
            "signal": signal,
            "before": round(before, 2),
            "simulated_after": round(after, 2),
            "assumed_improvement_percent": round(factor * 100, 2)
        })

    return pd.DataFrame(results)


def verify_remediation(result):
    """Compare simulated readings with pre-remediation readings."""

    verification = []

    for _, row in result.iterrows():
        before = float(row["before"])
        after = float(row["simulated_after"])

        improvement = (
            ((before - after) / before) * 100 if before > 0 else 0
        )

        if improvement >= 5:
            status = "IMPROVED"
        elif improvement > 0:
            status = "SLIGHT IMPROVEMENT"
        elif improvement == 0:
            status = "UNCHANGED"
        else:
            status = "WORSENED"

        verification.append({
            "signal": row["signal"],
            "before": before,
            "after": after,
            "verified_improvement_percent": round(improvement, 2),
            "verification_status": status,
            "verification_type": "SIMULATED"
        })

    return pd.DataFrame(verification)


def main():
    print("\n" + "=" * 58)
    print("       BANKPULSE AI - INCIDENT RESPONSE CENTRE")
    print("=" * 58)

    df = load_data()
    report, normal, anomalous = investigate(df)

    print("\n1. INCIDENT SUMMARY")
    print("-" * 58)
    print("Total records:", len(df))
    print("Normal records:", len(normal))
    print("AI anomalies:", len(anomalous))
    print("Data: SIMULATED")

    top = report.iloc[0]["deviation_percent"]

    severity = (
        "CRITICAL" if top >= 200 else
        "HIGH" if top >= 100 else
        "MODERATE"
    )

    print("Incident severity:", severity)

    print("\n2. CONTRIBUTING SIGNALS")
    print("-" * 58)
    print(report.to_string(index=False))

    actions = recommend_action(report)

    print("\n3. AI-ASSISTED RECOMMENDATIONS")
    print("-" * 58)

    for number, item in enumerate(actions, 1):
        print(f"{number}. {item['action']}")

    print("\n4. OPERATOR APPROVAL")
    print("-" * 58)

    operator = input("Enter operator name: ").strip()

    if not operator:
        operator = "Demo Operator"

    approval = input(
        "Approve SIMULATED remediation? Type YES: "
    ).strip().upper()

    timestamp = datetime.now().isoformat(timespec="seconds")

    if approval != "YES":
        audit = pd.DataFrame([{
            "timestamp": timestamp,
            "operator": operator,
            "decision": "REJECTED",
            "execution_status": "NOT EXECUTED",
            "action_count": len(actions)
        }])

        audit.to_csv(AUDIT_PATH, index=False)

        print("\nRemediation rejected. No simulated action executed.")
        return

    print("\n5. CAPABILITY 6 - EXECUTE FIXES")
    print("-" * 58)

    result = execute_simulated_remediation(report, actions)

    result.to_csv(REPORT_PATH, index=False)

    audit = pd.DataFrame([{
        "timestamp": timestamp,
        "operator": operator,
        "decision": "APPROVED",
        "execution_status": "SIMULATED EXECUTION COMPLETED",
        "action_count": len(actions)
    }])

    audit.to_csv(AUDIT_PATH, index=False)

    print("Operator approval: APPROVED")
    print("Execution status: SIMULATED SUCCESS")
    print("Actions recorded:", len(actions))
    print("\n", result.to_string(index=False))

    print("\n6. CAPABILITY 7 - VERIFY IMPROVEMENT")
    print("-" * 58)

    verification = verify_remediation(result)
    verification.to_csv(VERIFY_PATH, index=False)

    print(verification.to_string(index=False))

    improved = (
        verification["verification_status"] == "IMPROVED"
    ).sum()

    print("\nVerification summary")
    print("Signals investigated:", len(verification))
    print("Signals improved:", improved)
    print("Verification type: SIMULATED")

    print("\n7. GENERATED REPORTS")
    print("-" * 58)
    print("Remediation report:", REPORT_PATH)
    print("Operator audit:", AUDIT_PATH)
    print("Verification report:", VERIFY_PATH)

    print("\nNo live bank, NPCI or UPI system was modified.")

    print("\n" + "=" * 58)
    print("       BANKPULSE AI - WORKFLOW COMPLETED")
    print("=" * 58)


if __name__ == "__main__":
    main()