import pickle
from feature_extraction import extract_features

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

url = input("Enter URL: ")
features = extract_features(url)

prediction = model.predict([features])

if prediction[0] == 1:
    print("⚠️ Phishing URL Detected")
else:
    print("✅ Legitimate URL")
