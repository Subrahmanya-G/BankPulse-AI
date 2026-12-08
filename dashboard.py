import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="BankPulse AI",
    page_icon="🏦",
    layout="wide"
)

DATA_FILE = Path("data/anomaly_results.csv")
REPORT_FILE = Path("data/root_cause_report.csv")

st.title("🏦 BankPulse AI")
st.subheader("UPI Failure Intelligence & Predictive Reliability Platform")

st.caption("B2B Banking Operations | Demonstration using simulated data")

st.info("SIMULATED DATA — Not connected to live bank or NPCI systems.")

if not DATA_FILE.exists():
    st.error("Anomaly data file not found: data/anomaly_results.csv")
    st.stop()

df = pd.read_csv(DATA_FILE)
df["timestamp"] = pd.to_datetime(df["timestamp"])

st.sidebar.title("BankPulse Navigation")
st.sidebar.write("UPI Operations Intelligence")
st.sidebar.success("Data source connected")

st.sidebar.markdown("---")
st.sidebar.caption("BankPulse AI | Prototype")

total = len(df)
anomalies = int((df["ai_anomaly"] == 1).sum())
normal = total - anomalies

failure_rate = (
    df["technical_failure_rate"].mean()
    if total else 0
)

avg_latency = (
    df["api_latency_ms"].mean()
    if total else 0
)

st.markdown("### UPI Operations Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Records", f"{total:,}")
c2.metric("AI Anomalies Detected", f"{anomalies:,}")
c3.metric("Normal Records", f"{normal:,}")
c4.metric("Average API Latency", f"{avg_latency:.2f} ms")

st.markdown("---")

st.markdown("### AI Failure Detection")

left, right = st.columns(2)

with left:
    st.markdown("**Normal vs Anomalous Records**")
    st.bar_chart(
        pd.DataFrame({
            "Records": [normal, anomalies]
        }, index=["Normal", "Anomalous"])
    )

with right:
    st.markdown("**UPI API Latency Trend**")
    st.line_chart(
        df.set_index("timestamp")[["api_latency_ms"]]
    )

st.markdown("---")

st.markdown("### UPI System Monitoring")

signals = [
    "status_check_requests",
    "api_latency_ms",
    "http_503_rate",
    "technical_failure_rate",
    "pending_transaction_rate",
    "network_latency_ms",
    "server_cpu_percent"
]

selected = st.selectbox(
    "Select operational signal",
    signals
)

st.line_chart(
    df.set_index("timestamp")[[selected]]
)

st.markdown("---")

st.markdown("### Failure Correlation & Root Cause Intelligence")

if REPORT_FILE.exists():
    report = pd.read_csv(REPORT_FILE)
    st.dataframe(report, use_container_width=True)

    st.caption(
        "Rankings show contributing signals, "
        "not proven causation."
    )
else:
    st.warning(
        "Root cause report is not available yet. "
        "Run the correlation engine first."
    )

st.markdown("---")

st.markdown("---")

st.markdown("### 🚨 AI Incident Response & Remediation")

INCIDENT_FILE = Path("data/incident_response_report.csv")

if INCIDENT_FILE.exists():

    incident = pd.read_csv(INCIDENT_FILE)

    st.success("Incident response workflow completed successfully.")

    st.markdown("#### Simulated Remediation Impact")

    st.caption(
        "Before-and-after values from the simulated "
        "operator-approved remediation workflow."
    )

    metric_cols = st.columns(3)

    metric_cols[0].metric(
        "Signals Investigated",
        len(incident)
    )

    metric_cols[1].metric(
        "Average Assumed Improvement",
        f"{incident['assumed_improvement_percent'].mean():.1f}%"
    )

    metric_cols[2].metric(
        "Signals Improved",
        int((incident["simulated_after"] < incident["before"]).sum())
    )

    st.markdown("#### Before vs Simulated After")

    comparison = incident.set_index("signal")[
        ["before", "simulated_after"]
    ]

    st.bar_chart(comparison)

    st.markdown("#### Remediation Details")

    st.dataframe(
        incident,
        use_container_width=True
    )

    st.download_button(
        "Download Incident Response Report",
        data=incident.to_csv(index=False),
        file_name="BankPulse_Incident_Response_Report.csv",
        mime="text/csv"
    )

else:
    st.warning(
        "No incident response report found. "
        "Run incident_response.py first."
    )

st.markdown("### Recent UPI Events")

st.dataframe(
    df.tail(15).sort_values(
        "timestamp",
        ascending=False
    ),
    use_container_width=True
)

st.caption(
    "BankPulse AI | Detect → Correlate → Diagnose → "
    "Predict → Remediate → Verify"
)


# INCIDENT RESPONSE CENTRE
st.markdown("---")
st.markdown("## Incident Response Centre")
st.caption("Operator-approved simulated remediation")

RESPONSE_FILE = Path("data/incident_response_report.csv")

if RESPONSE_FILE.exists():
    response = pd.read_csv(RESPONSE_FILE)

    st.success("Incident response workflow completed")

    st.markdown("### Remediation Impact")

    st.dataframe(response, use_container_width=True)

    if {"signal", "before", "simulated_after"}.issubset(response.columns):
        chart_data = response.set_index("signal")[
            ["before", "simulated_after"]
        ]
        st.bar_chart(chart_data)

    st.info(
        "The before-and-after values are simulated estimates, "
        "not measured improvements in a live banking environment."
    )
else:
    st.warning(
        "No incident response report found. "
        "Run incident_response.py first."
    )
st.markdown("---")
st.header("🔮 Predictive Risk Intelligence")

PREDICTION_FILE = Path("data/prediction_results.csv")

if PREDICTION_FILE.exists():
    pred = pd.read_csv(PREDICTION_FILE)

    pred["timestamp"] = pd.to_datetime(pred["timestamp"])
    high_risk = pred[pred["risk_level"] == "HIGH"]
    latest = pred.iloc[-1]

    c1, c2, c3 = st.columns(3)

    c1.metric("High-Risk Records", len(high_risk))
    c2.metric("Latest Risk Level", latest["risk_level"])
    c3.metric("Latest Risk Score", round(float(latest["risk_score"]), 2))

    st.subheader("Risk Score Trend")
    st.line_chart(pred.set_index("timestamp")["risk_score"])

    st.subheader("High-Risk Events")
    st.dataframe(high_risk.tail(15), use_container_width=True)

    st.caption(
        "Predictive analysis based on simulated operational data. "
        "Risk scores are prototype outputs, not live bank predictions."
    )
else:
    st.warning("Prediction report not found. Run prediction_engine.py first.")
# ==========================================================
# CAPABILITY 6 & 7 - OPERATOR APPROVAL AND VERIFICATION
# ==========================================================

st.markdown("---")
st.header("🛠️ Assisted Remediation & Execution Centre")

st.caption(
    "Operator-controlled simulated remediation. "
    "No live bank infrastructure is modified."
)

from incident_response import (
    load_data,
    investigate,
    recommend_action,
    execute_simulated_remediation,
    verify_remediation
)

AUDIT_FILE = Path("data/remediation_audit.csv")
VERIFY_FILE = Path("data/verification_report.csv")
INCIDENT_FILE = Path("data/incident_response_report.csv")

st.subheader("Capability 6: Execute Corrective Actions")

operator_name = st.text_input(
    "Bank Operator Name",
    placeholder="Enter operator name"
)

st.info(
    "Review the recommended corrective actions before approving "
    "the simulated remediation."
)

if st.button("Approve & Execute Simulated Remediation"):

    if not operator_name.strip():
        st.error("Please enter the bank operator name.")

    else:
        try:
            source_data = load_data()
            report, normal, anomalous = investigate(source_data)
            actions = recommend_action(report)

            st.session_state["bp_actions"] = actions

            result = execute_simulated_remediation(
                report,
                actions
            )

            verification = verify_remediation(result)

            timestamp = pd.Timestamp.now().isoformat(
                timespec="seconds"
            )

            audit = pd.DataFrame([{
                "timestamp": timestamp,
                "operator": operator_name.strip(),
                "decision": "APPROVED",
                "execution_status": "SIMULATED EXECUTION COMPLETED",
                "action_count": len(actions)
            }])

            result.to_csv(INCIDENT_FILE, index=False)
            audit.to_csv(AUDIT_FILE, index=False)
            verification.to_csv(VERIFY_FILE, index=False)

            st.session_state["bp_execution_done"] = True

            st.success(
                "Operator approval recorded. "
                "Simulated remediation completed successfully."
            )

        except Exception as error:
            st.error(f"Remediation error: {error}")


if st.session_state.get("bp_execution_done", False):

    st.markdown("### Execution Status")

    st.success("SIMULATED EXECUTION SUCCESSFUL")

    if AUDIT_FILE.exists():
        audit = pd.read_csv(AUDIT_FILE)
        st.dataframe(audit, use_container_width=True)


# ==========================================================
# CAPABILITY 7 - AUTOMATED VERIFICATION
# ==========================================================

st.markdown("---")
st.header("📊 Automated Remediation Verification")

st.caption(
    "Compare operational indicators before and after "
    "simulated remediation."
)

if VERIFY_FILE.exists():

    verification = pd.read_csv(VERIFY_FILE)

    total_signals = len(verification)

    improved = int(
        (verification["verification_status"] == "IMPROVED").sum()
    )

    unchanged = int(
        (verification["verification_status"] == "UNCHANGED").sum()
    )

    worsened = int(
        (verification["verification_status"] == "WORSENED").sum()
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Signals Verified", total_signals)
    c2.metric("Improved", improved)
    c3.metric("Unchanged", unchanged)
    c4.metric("Worsened", worsened)

    st.subheader("Before vs After Verification")

    comparison = verification.set_index("signal")[
        ["before", "after"]
    ]

    st.bar_chart(comparison)

    st.subheader("Verification Results")

    st.dataframe(
        verification,
        use_container_width=True
    )

    st.download_button(
        "Download Verification Report",
        data=verification.to_csv(index=False),
        file_name="BankPulse_Verification_Report.csv",
        mime="text/csv"
    )

    if improved == total_signals:
        st.success("All investigated signals improved in the simulation.")

    elif worsened > 0:
        st.warning("Some operational signals worsened.")

    else:
        st.info("Verification completed. Review individual signal results.")

    st.caption(
        "Verification uses simulated post-remediation values and "
        "predefined improvement assumptions, not live bank measurements."
    )

else:
    st.warning(
        "No verification report available yet. "
        "Enter an operator name and approve simulated remediation above."
    )

# ==========================================
# AI ACCOUNT TAKEOVER PREVENTION
# ==========================================

import pandas as pd
import streamlit as st

st.markdown("---")
st.header("AI Account Takeover Prevention Engine")

st.write(
    "Detect suspicious sequences of account-security events "
    "and support bank-side intervention."
)

try:
    security_results = pd.read_csv(
        "data/account_takeover_results.csv"
    )

    security_events = pd.read_csv(
        "data/security_events.csv"
    )

    st.subheader("Account Security Risk Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Accounts Analysed", len(security_results))
    c2.metric(
        "High Risk Accounts",
        len(security_results[
            security_results["Risk_Level"] == "HIGH"
        ])
    )
    c3.metric(
        "Suspicious Events",
        len(security_events[
            security_events["Event_Type"] == "Suspicious"
        ])
    )

    st.subheader("Account Risk Assessment")

    st.dataframe(
        security_results,
        use_container_width=True
    )

    selected_account = st.selectbox(
        "Select Account for Investigation",
        security_results["Account_ID"].tolist()
    )

    selected = security_results[
        security_results["Account_ID"] == selected_account
    ].iloc[0]

    st.write("### Investigation Details")
    st.metric("Risk Score", f"{selected['Risk_Score']}/100")

    st.write("**Risk Level:**", selected["Risk_Level"])
    st.write("**Evidence:**", selected["Evidence"])

    account_events = security_events[
        security_events["Account_ID"] == selected_account
    ]

    st.write("### Security Event Timeline")
    st.dataframe(account_events, use_container_width=True)

    st.write("### Bank Intervention Centre")

    if selected["Risk_Level"] == "HIGH":

        st.error(
            "High-risk account activity. "
            "Additional verification is recommended."
        )

        operator = st.text_input("Bank Officer Name")

        if st.button("Approve Simulated Security Intervention"):

            if operator.strip():

                audit = {
                    "Account_ID": selected_account,
                    "Risk_Level": selected["Risk_Level"],
                    "Risk_Score": selected["Risk_Score"],
                    "Officer": operator,
                    "Action": "Additional authentication required"
                }

                audit_df = pd.DataFrame([audit])

                audit_df.to_csv(
                    "data/security_intervention_audit.csv",
                    mode="a",
                    header=not __import__("os").path.exists(
                        "data/security_intervention_audit.csv"
                    ),
                    index=False
                )

                st.success(
                    "Simulated intervention approved and recorded!"
                )

            else:
                st.warning("Enter the bank officer name.")

    else:
        st.info(
            "No high-risk intervention required based on "
            "the current simulated indicators."
        )

except FileNotFoundError:
    st.warning(
        "Security dataset missing. Run the security data "
        "generator and account takeover engine first."
    )



# ==========================================
# BANK EMPLOYEE INTERVENTION CENTRE
# ==========================================

import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.markdown("---")
st.header("Bank Employee Intervention Centre")

st.write(
    "AI-powered account takeover detection with "
    "bank-authorised security intervention."
)

results = pd.read_csv("data/account_takeover_results.csv")

account = st.selectbox(
    "Select Suspicious Account",
    results["Account_ID"].tolist(),
    key="employee_case_account"
)

case = results[results["Account_ID"] == account].iloc[0]

st.subheader("Security Case Details")

c1, c2 = st.columns(2)
c1.metric("Risk Score", f"{case['Risk_Score']}/100")
c2.metric("Risk Level", case["Risk_Level"])

st.write("**Detected Evidence:**")
st.write(case["Evidence"])

events = pd.read_csv("data/security_events.csv")
account_events = events[events["Account_ID"] == account]

st.write("### Security Event Timeline")
st.dataframe(account_events, use_container_width=True)

if "employee_decisions" not in st.session_state:
    st.session_state["employee_decisions"] = {}

decision = st.session_state["employee_decisions"].get(
    account, "PENDING"
)

st.markdown("---")
st.subheader("AI Recommended Protective Action")

if case["Risk_Level"] == "HIGH":

    st.error(
        "High-risk account takeover pattern detected."
    )

    st.info(
        "Recommendation: Temporarily block the suspicious "
        "outgoing transaction pending customer verification."
    )

    st.write("### Customer Verification")

    response = st.radio(
        "Customer response",
        [
            "Not yet verified",
            "Customer confirms activity",
            "Customer denies activity",
            "No response received"
        ],
        key="employee_customer_response"
    )

    st.write("### Authorised Bank Employee Decision")

    officer = st.text_input("Bank Employee Name")

    col1, col2, col3 = st.columns(3)

    with col1:
        approve = st.button(
            "Approve Action",
            use_container_width=True
        )

    with col2:
        reject = st.button(
            "Reject Action",
            use_container_width=True
        )

    with col3:
        escalate = st.button(
            "Escalate Case",
            use_container_width=True
        )

    if approve or reject or escalate:

        if not officer.strip():
            st.warning("Enter the bank employee name.")

        else:
            if approve:
                action = (
                    "Approved: Temporary outgoing transaction "
                    "restriction recommended for bank execution"
                )

            elif reject:
                action = "Recommendation rejected by bank employee"

            else:
                action = "Escalated for further security investigation"

            st.session_state["employee_decisions"][account] = action

            audit = pd.DataFrame([{
                "Account": account,
                "Risk_Score": case["Risk_Score"],
                "Customer_Response": response,
                "Employee": officer,
                "Decision": action,
                "Timestamp": datetime.now().isoformat()
            }])

            audit.to_csv(
                "data/bank_intervention_audit.csv",
                mode="a",
                header=not os.path.exists(
                    "data/bank_intervention_audit.csv"
                ),
                index=False
            )

            st.rerun()

    st.markdown("---")
    st.subheader("Intervention Status")

    if decision != "PENDING":
        st.success(decision)
    else:
        st.warning("Awaiting authorised bank employee decision.")

else:
    st.success(
        "No high-risk intervention recommended "
        "for this simulated account."
    )

st.caption(
    "Prototype simulation. Approval records a bank employee's "
    "decision; actual transaction restrictions require authorised "
    "bank-system integration."
)
