import pandas as pd

print("🚀 Merging datasets...")

# --- LOAD YOUR DATA ---
df1 = pd.read_csv("cleaned_dataset.csv")

# --- LOAD PHISHING DATA ---
df2 = pd.read_csv("phishing_email.csv")

print("Columns in phishing dataset:", df2.columns)
df2 = df2.rename(columns={'text_combined': 'text'})

# 🔧 FIX COLUMN NAMES (IMPORTANT)
# Adjust depending on what you see printed above

if 'text' not in df2.columns:
    if 'message' in df2.columns:
        df2 = df2.rename(columns={'message': 'text'})
    elif 'email' in df2.columns:
        df2 = df2.rename(columns={'email': 'text'})

if 'label' not in df2.columns:
    if 'type' in df2.columns:
        df2 = df2.rename(columns={'type': 'label'})

# --- CLEAN LABELS ---
df2['label'] = df2['label'].astype(str).str.lower()

df2['label'] = df2['label'].replace({
    'phishing': 1,
    'spam': 1,
    'fraud': 1,
    'legit': 0,
    'ham': 0,
    'safe': 0,
    '0': 0,
    '1': 1
})

# --- KEEP ONLY REQUIRED COLUMNS ---
df1 = df1[['label', 'text']]
df2 = df2[['label', 'text']]

# --- MERGE ---
df_final = pd.concat([df1, df2], ignore_index=True)

# --- CLEAN ---
df_final = df_final.dropna()
df_final = df_final.drop_duplicates()

# --- SAVE ---
df_final.to_csv("final_dataset.csv", index=False)

print("✅ Final dataset created!")
print("📊 Total rows:", len(df_final))