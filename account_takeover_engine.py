
import pandas as pd

def analyse_accounts():

    df = pd.read_csv("data/security_events.csv")
    results = []

    for account, group in df.groupby("Account_ID"):

        events = group["Security_Event"].tolist()
        score = 0
        reasons = []

        if "New Device Login" in events:
            score += 20
            reasons.append("New device login")

        if "Credential Reset" in events:
            score += 25
            reasons.append("Credential reset")

        if "New Beneficiary Added" in events:
            score += 25
            reasons.append("New beneficiary added")

        if "Rapid Outgoing Transfer" in events:
            score += 30
            reasons.append("Rapid outgoing transfer")

        score = min(score, 100)

        if score >= 70:
            risk = "HIGH"
        elif score >= 40:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        results.append({
            "Account_ID": account,
            "Risk_Score": score,
            "Risk_Level": risk,
            "Evidence": ", ".join(reasons)
        })

    result_df = pd.DataFrame(results)
    result_df.to_csv("data/account_takeover_results.csv", index=False)

    return result_df

if __name__ == "__main__":
    print(analyse_accounts().to_string(index=False))