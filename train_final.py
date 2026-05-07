# import pandas as pd
# import re
# import joblib
# import time
# from textblob import TextBlob
# from sklearn.model_selection import train_test_split
# from sklearn.feature_extraction.text import TfidfVectorizer
 
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.compose import ColumnTransformer
# from sklearn.pipeline import Pipeline
# from sklearn.preprocessing import StandardScaler
# from sklearn.metrics import accuracy_score, classification_report
# from sklearn.metrics import confusion_matrix


# print("🚀 Starting Pro-Security Training Engine...")
# start_time = time.time()

# # --- 1. DATA LOADING ---
# # df = pd.read_csv(r"C:\Users\aniud\Downloads\SpamDetectionAML\master_dataset.csv")
# df = pd.read_csv("cleaned_dataset.csv")
# print(f"📊 Dataset Loaded: {len(df)} rows found.")

# # --- 2. INTELLIGENCE FEATURE EXTRACTION ---
# # def extract_features(text):
# #     text = str(text)
# #     blob = TextBlob(text)
# #     # Measuring the 'Emotional' weight of the text (Social Engineering detection)
# #     subj = blob.sentiment.subjectivity 
# #     # Detecting 'Pressure' words
# #     urgency = sum(1 for w in ['urgent', 'verify', 'winner', 'action', 'immediately'] if w in text.lower())
# #     # Detecting bypass attempts (Numbers mixed with letters)
# #     mixed = 1 if re.search(r'[0-9][a-zA-Z]', text) else 0
# #     # Standard Metadata
# #     url = 1 if re.search(r'http[s]?://\S+', text) else 0
# #     caps = sum(1 for c in text if c.isupper()) / len(text) if len(text) > 0 else 0
# #     return pd.Series([subj, urgency, mixed, url, caps, len(text)])

# def extract_features(text):
#     text = str(text)
#     blob = TextBlob(text)
#     text_lower = text.lower()

#     return pd.Series([
#         blob.sentiment.subjectivity,                     # emotion
#         sum(w in text_lower for w in ['urgent','verify','immediately']),  # urgency
#         sum(w in text_lower for w in ['win','free','money']),             # greed
#         sum(w in text_lower for w in ['blocked','alert','suspend']),      # fear
#         1 if re.search(r'[0-9][a-zA-Z]', text) else 0,  # obfuscation
#         1 if re.search(r'http[s]?://\S+', text) else 0, # url
#         sum(1 for c in text if c.isupper()) / (len(text)+1), # caps
#         len(text)
#     ])

# print("⏳ Extracting behavioral features (this may take a moment)...")
# # df[['subj', 'urgency', 'mixed', 'url', 'caps', 'len']]
# df[['subj', 'urgency', 'greed', 'fear', 'mixed', 'url', 'caps', 'len']] = df['text'].apply(extract_features) 

# # --- 3. THE HYBRID ARCHITECTURE ---
# # We use Tfidf for words + StandardScaler for the behavioral numbers
# preprocessor = ColumnTransformer(
#     transformers=[
#         ('text', TfidfVectorizer(stop_words='english', ngram_range=(1,2), max_features=3000), 'text'),
#         # ('num', StandardScaler(), ['subj', 'urgency', 'mixed', 'url', 'caps', 'len'])
#         ('num', StandardScaler(), ['subj', 'urgency', 'greed', 'fear', 'mixed', 'url', 'caps', 'len'])
#     ])

# # Random Forest is the 'Gold Standard' for mixed data types
# model_pipeline = Pipeline([
#     ('preprocessor', preprocessor),
#     ('classifier', RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=42,class_weight='balanced'))
# ])

# # --- 4. TRAINING & EVALUATION ---
# X = df[['text', 'subj', 'urgency', 'greed', 'fear', 'mixed', 'url', 'caps', 'len']]
# y = df['label']
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42 , stratify=y)

# print("🧠 Training the AI Brain (using all CPU cores)...")
# model_pipeline.fit(X_train, y_train)

# # --- 5. THE ACCURACY REVEAL ---
# y_pred = model_pipeline.predict(X_test)
# acc = accuracy_score(y_test, y_pred)
# elapsed = time.time() - start_time

# print(confusion_matrix(y_test, y_pred))
# print("\n📊 Classification Report:")
# print(classification_report(y_test, y_pred))
# print("\n" + "="*30)
# print(f"✅ TRAINING COMPLETE!")
# print(f"⏱️ Total Time: {elapsed:.2f} seconds")
# print(f"🎯 MODEL ACCURACY: {acc:.2%}") # This is where your accuracy will show!
# print("="*30)

# # Save the brain
# joblib.dump(model_pipeline, 'pro_security_model.pkl')
# print("💾 File saved as: pro_security_model.pkl")

import pandas as pd
import re
import joblib
import time
from textblob import TextBlob
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

print("🚀 Starting Pro-Security Training Engine...")
start_time = time.time()

# --- 1. DATA LOADING ---
df = pd.read_csv("final_dataset.csv")
print(f"📊 Dataset Loaded: {len(df)} rows found.")

# --- 2. FEATURE ENGINEERING ---
def extract_features(text):
    text = str(text)
    blob = TextBlob(text)
    text_lower = text.lower()

    return pd.Series([
        blob.sentiment.subjectivity,                         # emotion
        sum(w in text_lower for w in ['urgent','verify','immediately']),  # urgency
        sum(w in text_lower for w in ['win','free','money']),             # greed
        sum(w in text_lower for w in ['blocked','alert','suspend']),      # fear
        sum(w in text_lower for w in ['gift card','buy','purchase','send','payment']), # scam
        1 if re.search(r'[0-9][a-zA-Z]', text) else 0,       # obfuscation
        1 if re.search(r'http[s]?://\S+', text) else 0,      # url
        sum(1 for c in text if c.isupper()) / (len(text)+1), # caps
        len(text)                                            # length
    ])

print("⏳ Extracting features...")
features = df['text'].apply(extract_features)
features.columns = ['subj','urgency','greed','fear','scam','mixed','url','caps','len']
df = pd.concat([df, features], axis=1)

# --- 3. MODEL PIPELINE ---
preprocessor = ColumnTransformer(
    transformers=[
        ('text', TfidfVectorizer(stop_words='english', ngram_range=(1,2), max_features=4000), 'text'),
        ('num', StandardScaler(), ['subj','urgency','greed','fear','scam','mixed','url','caps','len'])
    ])

model_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(
        n_estimators=200,
        class_weight='balanced',
        random_state=42,
        n_jobs=-1
    ))
])

# --- 4. TRAINING ---
X = df[['text','subj','urgency','greed','fear','scam','mixed','url','caps','len']]
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

print("🧠 Training model...")
model_pipeline.fit(X_train, y_train)

# --- 5. EVALUATION ---
y_pred = model_pipeline.predict(X_test)

print("\n📊 Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\n📊 Classification Report:")
print(classification_report(y_test, y_pred))

acc = accuracy_score(y_test, y_pred)
elapsed = time.time() - start_time

print("\n" + "="*30)
print(f"🎯 ACCURACY: {acc:.2%}")
print(f"⏱️ Time: {elapsed:.2f}s")
print("="*30)

# --- SAVE MODEL ---
joblib.dump(model_pipeline, 'pro_security_model.pkl')
print("💾 Model saved successfully!")