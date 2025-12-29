# Phishing URL Detector

A simple machine-learning based tool to classify URLs as "phishing" or "legitimate".  
Includes a small feature extractor, training script that produces models, a CLI predictor and a Streamlit web app with explanations for each decision.

## What it does
- Converts a URL into a few measurable properties (length, number of dots, presence of IP, '@', subdomains, HTTPS).
- Trains several models (Logistic Regression, Decision Tree, Random Forest, SVM, KNN) and ranks them by accuracy.
- Lets you pick the best model in the web UI, test a URL, and shows why the model flagged it as phishing or legitimate.

## Prerequisites
- Windows machine
- Python 3.8+ (3.11 tested)
- Internet access to install packages

## Installation (quick)
1. Open PowerShell in the project folder:
   powershell
2. (Recommended) Create and activate virtual environment:
   powershell
3. Install dependencies:
   powershell

Required packages:
- pandas
- numpy
- scikit-learn
- streamlit
- tldextract

Example commands:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install pandas numpy scikit-learn streamlit tldextract
```

## Project files (important)
- dataset/phishing.csv — CSV dataset (column `status` with values `legitimate`/`phishing`)
- feature_extraction.py — converts a URL to numeric features
- train_model.py — trains multiple models and saves `models.pkl`
- model.pkl / models.pkl — trained model(s) saved by training script
- app.py — Streamlit web app (loads models and explains results)
- predict.py — simple CLI predictor

## How to train models
Run:
```powershell
python train_model.py
```
This:
- Reads dataset/phishing.csv
- Extracts features for all URLs
- Trains models and computes accuracy on a hold-out test set
- Saves all trained models (and their accuracy) into `models.pkl`

If you prefer a single model file named `model.pkl`, modify the script to save one model.

## How to run the web app
Start Streamlit:
```powershell
streamlit run app.py
```
What you'll see:
- A dropdown of trained models sorted by accuracy (highest first). The top model is selected by default.
- Input box to enter a URL and a "Check URL" button.
- Prediction result (Phishing / Legitimate), model probability (if available) and an itemised list of reasons based on extracted features (e.g., "contains IP", "no HTTPS", "many subdomains").

## How to use CLI predictor
```powershell
python predict.py
```
Type a URL when prompted. It uses `model.pkl` (single-model loader).

## Explanation logic (brief, for laymen)
The app explains decisions using simple signals extracted from the URL:
- Presence of an IP address in the host — suspicious
- '@' symbol inside URL — suspicious
- Many subdomains or many dots — suspicious
- Very long URLs — suspicious
- Missing HTTPS — suspicious
If none of these are present, the URL is more likely to be legitimate. The ML model combines these signals to reach a decision; the app lists the prominent signals for the specific URL you entered.

## Troubleshooting
- KeyError: 'label' or 'status' — the training script expects `status` column. Confirm CSV header. Use `print(data.columns)` in `train_model.py` to inspect.
- FileNotFoundError for models — run `python train_model.py` to create `models.pkl`.
- tldextract network call slow — first run may download suffix list; allow a short delay.

## Notes & limitations
- This is a proof-of-concept based on a small feature set and dataset. It can produce false positives/negatives.
- Do not rely on this tool as the only protection—use it for triage and education.

