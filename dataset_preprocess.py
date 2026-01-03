import pandas as pd

# Load Kaggle dataset (change filename if needed)
df = pd.read_csv("customer_support.csv")

# Keep only required column
df = df[['text', 'category']]
df.dropna(inplace=True)

# Map dataset categories to chatbot intents
intent_map = {
    "Refund": "refund_request",
    "Order Status": "order_status",
    "Payment Issue": "payment_issue",
    "Login Issue": "login_issue",
    "Account Help": "account_help"
}

df["intent"] = df["category"].map(intent_map)
df.dropna(inplace=True)

# Generate Rasa NLU file
with open("data/nlu.yml", "w", encoding="utf-8") as f:
    f.write("version: '3.1'\n\nnlu:\n")
    for intent in df["intent"].unique():
        f.write(f"- intent: {intent}\n  examples: |\n")
        samples = df[df["intent"] == intent]["text"].head(20)
        for s in samples:
            f.write(f"    - {s}\n")

print("NLU file created successfully!")
