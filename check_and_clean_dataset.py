import pandas as pd

print("🔍 Starting Dataset Verification...\n")

# -------- LOAD DATA -------- #
df = pd.read_csv("master_dataset.csv")

# -------- BASIC INFO -------- #
print("📊 Shape of dataset:", df.shape)
print("\n📌 Columns found:", df.columns.tolist())

# -------- AUTO COLUMN FIX -------- #
# Try to standardize column names
possible_text_cols = ['text', 'message', 'content', 'sms']
possible_label_cols = ['label', 'spam', 'category', 'type']

text_col = None
label_col = None

for col in df.columns:
    if col.lower() in possible_text_cols:
        text_col = col
    if col.lower() in possible_label_cols:
        label_col = col

if text_col is None or label_col is None:
    print("\n❌ ERROR: Could not detect text/label columns automatically.")
    print("👉 Please check your dataset manually.")
    exit()

# Rename properly
df = df.rename(columns={text_col: 'text', label_col: 'label'})

print("\n✅ Standardized columns → ['label', 'text']")

# -------- LABEL CLEANING -------- #
print("\n🔄 Cleaning labels...")

df['label'] = df['label'].astype(str).str.lower()

df['label'] = df['label'].replace({
    'spam': 1, 'ham': 0,
    '1': 1, '0': 0,
    'junk': 1, 'legit': 0,
    'spam ': 1, ' ham': 0
})

# Convert to numeric
df['label'] = pd.to_numeric(df['label'], errors='coerce')

# -------- REMOVE BAD DATA -------- #
print("\n🧹 Cleaning dataset...")

before_rows = len(df)

# Remove nulls
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

after_rows = len(df)

print(f"✅ Removed {before_rows - after_rows} bad/duplicate rows")

# -------- FINAL CHECK -------- #
print("\n📊 Final Label Distribution:")
print(df['label'].value_counts())

print("\n📌 Sample Data:")
print(df.head())

# -------- BALANCE CHECK -------- #
spam_count = df[df['label'] == 1].shape[0]
ham_count = df[df['label'] == 0].shape[0]

print("\n⚖️ Balance Check:")
print(f"Spam: {spam_count}, Ham: {ham_count}")

if spam_count < ham_count * 0.5:
    print("⚠️ Dataset is imbalanced (too few spam messages)")
else:
    print("✅ Dataset looks reasonably balanced")

# -------- SAVE CLEAN DATA -------- #
df.to_csv("cleaned_dataset.csv", index=False)

print("\n💾 Clean dataset saved as: cleaned_dataset.csv")
print("🚀 Dataset is READY for training!")