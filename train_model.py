import pandas as pd
import numpy as np
from feature_extraction import extract_features
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

from sklearn.linear_model import LogisticRegressio
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

# Load dataset
data = pd.read_csv("phishing.csv")

# Feature extraction (list of lists -> ndarray)
X = data['url'].apply(extract_features).tolist()
X = np.array(X)

# Use the 'status' column and map to numeric labels
y = data['status'].map({'legitimate': 0, 'phishing': 1})
# If there are unexpected values, you can inspect them:
# print(data['status'].unique())

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
# model = RandomForestClassifier(n_estimators=100, random_state=42)
# model.fit(X_train, y_train)

# Accuracy
# y_pred = model.predict(X_test)
# print("Accuracy:", accuracy_score(y_test, y_pred))

# Save model
# with open("model.pkl", "wb") as f:
#     pickle.dump(model, f)
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(),
    "Random Forest": RandomForestClassifier(n_estimators=100),
    "SVM": SVC(probability=True),
    "KNN": KNeighborsClassifier(n_neighbors=5)
}
trained_models = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    trained_models[name] = {
        "model": model,
        "accuracy": acc
    }
    print(f"{name} Accuracy: {acc:.4f}")

# Save all models
with open("models.pkl", "wb") as f:
    pickle.dump(trained_models, f)