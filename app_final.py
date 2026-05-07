# import streamlit as st
# import joblib
# import pandas as pd
# import re
# from textblob import TextBlob

# # Load the Pro Brain
# model = joblib.load('pro_security_model.pkl')

# st.set_page_config(page_title="AI Threat Analyzer", layout="wide")
# st.title("🛡️ Pro AI Threat & Spam Analyzer")
# st.markdown("---")

# input_text = st.text_area("Analyze Message Content:", height=150, placeholder="Paste suspicious email/SMS here...")

# if st.button("Deep Scan Content"):
#     if input_text:
#         # 1. Real-time Feature Extraction
#         blob = TextBlob(input_text)
#         features = {
#             'text': input_text,
#             'subj': blob.sentiment.subjectivity,
#             'urgency': sum(1 for w in ['urgent', 'action', 'verify'] if w in input_text.lower()),
#             'mixed': 1 if re.search(r'[0-9][a-zA-Z]', input_text) else 0,
#             'url': 1 if re.search(r'http[s]?://\S+', input_text) else 0,
#             'caps': sum(1 for c in input_text if c.isupper()) / len(input_text) if len(input_text) > 0 else 0,
#             'len': len(input_text)
#         }
        
#         # 2. Prediction logic
#         input_df = pd.DataFrame([features])
#         prob = model.predict_proba(input_df)[0][1] * 100  # Probability of Spam
        
#         # 3. The "Standout" Visual Result
#         col1, col2 = st.columns(2)
        
#         with col1:
#             st.subheader("Analysis Metrics")
#             st.progress(prob / 100)
#             st.write(f"**Threat Probability:** {prob:.1f}%")
            
#         with col2:
#             st.subheader("Security Flags")
#             if features['url']: st.warning("🚩 Suspicious Link Detected")
#             if features['caps'] > 0.3: st.warning("🚩 High Urgency Tone Detected")
#             if features['mixed']: st.warning("🚩 Character Obfuscation Detected")

#         if prob > 80:
#             st.error("🚨 CRITICAL: This message matches known phishing/scam patterns.")
#         elif prob > 40:
#             st.warning("⚠️ CAUTION: Suspicious behavioral anomalies found.")
#         else:
#             st.success("✅ SECURE: No significant threats detected.")