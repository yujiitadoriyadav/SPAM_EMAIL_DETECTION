import streamlit as st
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("📩 Spam Email Classifier")

msg = st.text_area("Enter your message:")

if st.button("Predict"):
    vec = vectorizer.transform([msg])
    pred = model.predict(vec)

    if pred[0] == 1:
        st.error("🚨 Spam Message")
    else:
        st.success("✅ Not Spam")
