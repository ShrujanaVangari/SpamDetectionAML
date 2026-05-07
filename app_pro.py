# # import streamlit as st
# # import joblib
# # import pandas as pd
# # import re
# # from textblob import TextBlob

# # # Load the Pro Brain
# # model = joblib.load('pro_security_model.pkl')

# # st.set_page_config(page_title="AI Threat Analyzer", layout="wide")
# # st.title("🛡️ Pro AI Threat & Spam Analyzer")

# # # --- CLEAR LOGIC ---
# # # Initialize the text in session state if it doesn't exist
# # if "text_input" not in st.session_state:
# #     st.session_state.text_input = ""

# # def clear_text():
# #     st.session_state.text_input = ""

# # # Create two columns for the input area
# # input_area, button_area = st.columns([4, 1])

# # with input_area:
# #     # We link the value to the session state
# #     user_msg = st.text_area("Analyze Message Content:", 
# #                             value=st.session_state.text_input, 
# #                             key="text_area_input", 
# #                             height=150)
# #     # Update the state when the user types
# #     st.session_state.text_input = user_msg

# # with button_area:
# #     st.write("###") # Just to align with the text area
# #     st.button("🧹 Clear Input", on_click=clear_text)

# # # --- SCAN LOGIC ---
# # if st.button("🚀 Deep Scan Content", type="primary"):
# #     if user_msg:
# #         # (Rest of your extraction and prediction logic remains the same)
# #         blob = TextBlob(user_msg)
# #         features = {
# #             'text': user_msg,
# #             'subj': blob.sentiment.subjectivity,
# #             'urgency': sum(1 for w in ['urgent', 'action', 'verify'] if w in user_msg.lower()),
# #             'mixed': 1 if re.search(r'[0-9][a-zA-Z]', user_msg) else 0,
# #             'url': 1 if re.search(r'http[s]?://\S+', user_msg) else 0,
# #             'caps': sum(1 for c in user_msg if c.isupper()) / len(user_msg) if len(user_msg) > 0 else 0,
# #             'len': len(user_msg)
# #         }
        
# #         input_df = pd.DataFrame([features])
# #         prob = model.predict_proba(input_df)[0][1] * 100
        
# #         st.markdown("---")
# #         # Result columns...
# #         st.write(f"**Analysis for:** _{user_msg[:50]}..._")
# #         st.subheader(f"Threat Probability: {prob:.1f}%")

# import streamlit as st
# import joblib
# import pandas as pd
# import re
# from textblob import TextBlob

# # Load model
# model = joblib.load('pro_security_model.pkl')

# st.set_page_config(page_title="AI Threat Analyzer", layout="wide")
# st.title("🛡️ Pro AI Threat & Spam Analyzer")

# # --- SESSION STATE ---
# if "text_input" not in st.session_state:
#     st.session_state.text_input = ""

# def clear_text():
#     st.session_state.text_input = ""

# # --- INPUT UI ---
# input_area, button_area = st.columns([4, 1])

# with input_area:
#     user_msg = st.text_area(
#         "Analyze Message Content:",
#         value=st.session_state.text_input,
#         key="text_area_input",
#         height=150
#     )
#     st.session_state.text_input = user_msg

# with button_area:
#     st.write("###")
#     st.button("🧹 Clear Input", on_click=clear_text)

# # --- FEATURE EXTRACTION (MATCH TRAINING) ---
# def extract_features(text):
#     text = str(text)
#     blob = TextBlob(text)
#     text_lower = text.lower()

#     return {
#         'text': text,
#         'subj': blob.sentiment.subjectivity,
#         'urgency': sum(w in text_lower for w in ['urgent','verify','immediately']),
#         'greed': sum(w in text_lower for w in ['win','free','money']),
#         'fear': sum(w in text_lower for w in ['blocked','alert','suspend']),
#         'mixed': 1 if re.search(r'[0-9][a-zA-Z]', text) else 0,
#         'url': 1 if re.search(r'http[s]?://\S+', text) else 0,
#         'caps': sum(1 for c in text if c.isupper()) / (len(text)+1),
#         'len': len(text)
#     }

# # --- EXPLANATION ENGINE ---
# def explain(text):
#     reasons = []
#     text_lower = text.lower()

#     for w in ['win','free','money']:
#         if w in text_lower:
#             reasons.append("💰 Greed trigger detected")

#     for w in ['urgent','immediately','verify']:
#         if w in text_lower:
#             reasons.append("⚡ Urgency pressure detected")

#     for w in ['blocked','alert','suspend']:
#         if w in text_lower:
#             reasons.append("🚨 Fear-based manipulation")

#     if "http" in text:
#         reasons.append("🔗 URL detected")

#     if any(c.isupper() for c in text):
#         reasons.append("🔠 Excessive capital letters")

#     return reasons

# # --- RISK LEVEL ---
# def risk_level(prob):
#     if prob > 75:
#         return "🔴 HIGH RISK"
#     elif prob > 40:
#         return "🟠 MEDIUM RISK"
#     else:
#         return "🟢 LOW RISK"

# # --- SCAN BUTTON ---
# if st.button("🚀 Deep Scan Content", type="primary"):
#     if user_msg:

#         features = extract_features(user_msg)
#         input_df = pd.DataFrame([features])

#         prediction = model.predict(input_df)[0]
#         prob = model.predict_proba(input_df)[0][1] * 100

#         st.markdown("---")
#         st.write(f"**Analysis for:** _{user_msg[:50]}..._")

#         # RESULT
#         if prediction == 1:
#             st.error("🚫 SPAM DETECTED")
#         else:
#             st.success("✅ SAFE MESSAGE")

#         st.subheader(f"Threat Probability: {prob:.2f}%")
#         st.subheader(f"Risk Level: {risk_level(prob)}")

#         # EXPLANATION
#         st.markdown("### 🧠 Why this result?")
#         reasons = explain(user_msg)

#         if reasons:
#             for r in reasons:
#                 st.write("•", r)
#         else:
#             st.write("No strong suspicious patterns detected.")

#     else:
#         st.warning("⚠️ Please enter a message to analyze.")

import streamlit as st
import joblib
import pandas as pd
import re
from textblob import TextBlob

model = joblib.load('pro_security_model.pkl')

st.set_page_config(page_title="AI Threat Analyzer", layout="wide")
st.title("🛡️ Pro AI Threat & Scam Analyzer")

# --- INPUT ---
user_msg = st.text_area("Enter Message:", height=150)

# --- FEATURE EXTRACTION ---
def extract_features(text):
    text = str(text)
    blob = TextBlob(text)
    text_lower = text.lower()

    return {
        'text': text,
        'subj': blob.sentiment.subjectivity,
        'urgency': sum(w in text_lower for w in ['urgent','verify','immediately']),
        'greed': sum(w in text_lower for w in ['win','free','money']),
        'fear': sum(w in text_lower for w in ['blocked','alert','suspend']),
        'scam': sum(w in text_lower for w in ['gift card','buy','purchase','send','payment']),
        'mixed': 1 if re.search(r'[0-9][a-zA-Z]', text) else 0,
        'url': 1 if re.search(r'http[s]?://\S+', text) else 0,
        'caps': sum(1 for c in text if c.isupper()) / (len(text)+1),
        'len': len(text)
    }

# --- EXPLAIN ---
def explain(text):
    reasons = []
    t = text.lower()

    if 'gift card' in t:
        reasons.append("💳 Gift card scam pattern")
    if any(w in t for w in ['urgent','immediately']):
        reasons.append("⚡ Urgency pressure")
    if any(w in t for w in ['win','free','money']):
        reasons.append("💰 Greed trigger")
    if any(w in t for w in ['blocked','alert']):
        reasons.append("🚨 Fear tactic")
    if "http" in t:
        reasons.append("🔗 URL detected")

    return reasons

# --- RISK ---
def risk(prob):
    if prob > 75:
        return "🔴 HIGH"
    elif prob > 40:
        return "🟠 MEDIUM"
    return "🟢 LOW"

# --- PREDICTION ---
if st.button("🚀 Analyze"):
    if user_msg:
        df = pd.DataFrame([extract_features(user_msg)])

        prob = model.predict_proba(df)[0][1] * 100
        pred = 1 if prob > 30 else 0   # 🔥 lowered threshold

        st.markdown("---")

        if pred == 1:
            st.error("🚫 SPAM / SCAM DETECTED")
        else:
            st.success("✅ SAFE MESSAGE")

        st.subheader(f"Threat Probability: {prob:.2f}%")
        st.subheader(f"Risk Level: {risk(prob)}")

        st.markdown("### 🧠 Explanation")
        for r in explain(user_msg):
            st.write("•", r)

    else:
        st.warning("Enter message first")