import streamlit as st
import pickle
import numpy as np
import pandas as pd
from feature_extraction import extract_features

st.set_page_config(page_title="Phishing URL Detector", page_icon="🔐", layout="centered")

# --- Load models (try models.pkl, then model.pkl) ---
trained_models = None
try:
    with open("models.pkl", "rb") as f:
        trained_models = pickle.load(f)
except FileNotFoundError:
    try:
        with open("model.pkl", "rb") as f:
            single = pickle.load(f)
        trained_models = {"Model": {"model": single, "accuracy": None}}
    except FileNotFoundError:
        st.error("No trained model found. Run `python train_model.py` to train models.")
        st.stop()

st.title("🔐 Phishing URL Detection")
st.write("Enter a URL, pick a model (best is selected by default) and see a clear, friendly explanation for the result.")

# --- Model selection sorted by accuracy (high -> low) ---
def _acc_key(name):
    acc = trained_models[name].get("accuracy")
    return acc if acc is not None else -1.0

model_names = sorted(list(trained_models.keys()), key=_acc_key, reverse=True)

def _label_with_acc(name):
    acc = trained_models[name].get("accuracy")
    return f"{name} ({acc*100:.1f}%)" if acc is not None else f"{name} (N/A)"

model_name = st.selectbox("Select model", model_names, index=0, format_func=_label_with_acc)
selected_model = trained_models[model_name]["model"]
accuracy = trained_models[model_name].get("accuracy")
if accuracy is None:
    st.info("Model accuracy: N/A")
else:
    st.success(f"Model accuracy: {accuracy*100:.2f}%")

url = st.text_input("Enter URL to test")


# --- Explain prediction ---
def explain(features):
    # features order from feature_extraction: [length, nb_dots, ip, at, nb_subdomains, https_present]
    length, nb_dots, ip_flag, at_flag, nb_subdomains, https_flag = features
    reasons_pos = []
    reasons_neg = []

    # Suspicious checks
    if ip_flag:
        reasons_pos.append("URL contains an IP address.")
    if at_flag:
        reasons_pos.append("Contains '@' symbol (possible URL obfuscation).")
    if nb_subdomains > 2:
        reasons_pos.append(f"Many subdomains ({nb_subdomains}).")
    if nb_dots > 3:
        reasons_pos.append(f"High number of dots ({nb_dots}).")
    if length > 75:
        reasons_pos.append(f"Very long URL (length {length}).")
    if https_flag == 0:
        reasons_pos.append("No HTTPS (insecure).")

    # Indicators of legitimacy
    if not ip_flag:
        reasons_neg.append("No IP address in URL.")
    if not at_flag:
        reasons_neg.append("No '@' symbol.")
    if nb_subdomains <= 2:
        reasons_neg.append(f"Subdomains count is reasonable ({nb_subdomains}).")
    if nb_dots <= 3:
        reasons_neg.append(f"Number of dots is reasonable ({nb_dots}).")
    if length <= 75:
        reasons_neg.append(f"URL length is moderate ({length}).")
    if https_flag == 1:
        reasons_neg.append("Uses HTTPS.")

    return reasons_pos, reasons_neg

# --- URL submission and prediction ---
if st.button("Check URL"):
    if url.strip() == "":
        st.warning("Please enter a URL")
    else:
        features = extract_features(url)
        prediction = selected_model.predict([features])
        # probability if available
        prob = None
        try:
            prob = selected_model.predict_proba([features])[0][1]
        except Exception:
            prob = None

        reasons_pos, reasons_neg = explain(features)

        if prediction[0] == 1:
            st.error("⚠️ Phishing URL Detected")
            if prob is not None:
                st.write(f"Model phishing probability: {prob:.2%}")
            if reasons_pos:
                st.write("Primary suspicious indicators:")
                for r in reasons_pos:
                    st.write("- " + r)
            if reasons_neg:
                st.write("Non-suspicious indicators (do not outweigh risks):")
                for r in reasons_neg:
                    st.write("- " + r)
        else:
            st.success("✅ Legitimate URL")
            if prob is not None:
                st.write(f"Model phishing probability: {prob:.2%}")
            st.write("Reasons supporting legitimacy:")
            for r in reasons_neg:
                st.write("- " + r)
            if reasons_pos:
                st.write("Minor suspicious indicators (monitor):")
                for r in reasons_pos:
                    st.write("- " + r)
