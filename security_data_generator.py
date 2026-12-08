
import pandas as pd

def generate_security_events():

    data = [
        ["ACC-1001", "Normal Device Login", "Normal", 1],
        ["ACC-1001", "Regular Transaction", "Normal", 1],
        ["ACC-1002", "New Device Login", "Suspicious", 2],
        ["ACC-1002", "Credential Reset", "Suspicious", 3],
        ["ACC-1002", "New Beneficiary Added", "Suspicious", 4],
        ["ACC-1002", "Rapid Outgoing Transfer", "Suspicious", 5],
        ["ACC-1003", "New Device Login", "Suspicious", 1],
        ["ACC-1003", "Regular Transaction", "Normal", 2],
        ["ACC-1004", "Credential Reset", "Suspicious", 1],
        ["ACC-1004", "New Beneficiary Added", "Suspicious", 2],
        ["ACC-1004", "Rapid Outgoing Transfer", "Suspicious", 3]
    ]

    df = pd.DataFrame(
        data,
        columns=[
            "Account_ID",
            "Security_Event",
            "Event_Type",
            "Sequence"
        ]
    )

    df.to_csv("data/security_events.csv", index=False)

    return df

if __name__ == "__main__":
    import os
    os.makedirs("data", exist_ok=True)

    df = generate_security_events()
    print("Security event dataset generated successfully!")
    print(df)