import pandas as pd

# Load dataset
df = pd.read_csv("customer_support.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Keep only required base column
df = df[['text']].dropna()

# Create required label columns
df['message'] = df['text']
df['query'] = df['text']
df['question'] = df['text']
df['customer_message'] = df['text']
df['tweet_text'] = df['text']

# Save processed dataset
df.to_csv("processed_customer_support.csv", index=False)

print("✅ Dataset converted successfully!")
print(df.head())
