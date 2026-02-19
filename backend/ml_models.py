import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score
import joblib

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "mental_health.csv")
MODEL_PATH = os.path.join(BASE_DIR, "mental_health_model.pkl")

# -----------------------------
# Load & clean dataset
# -----------------------------
print("Loading dataset")
data = pd.read_csv(DATA_PATH)

data = data.dropna(subset=["statement", "status"])
data["statement"] = data["statement"].astype(str).str.strip()
data["status"] = data["status"].astype(str).str.strip()

X = data["statement"]
y = data["status"]

# -----------------------------
# Train-test split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# -----------------------------
# ML Pipeline
# -----------------------------
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        stop_words="english",
        max_features=5000,
        ngram_range=(1, 2)
    )),
    ("clf", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])

# -----------------------------
# Train
# -----------------------------
print("Training model")
model.fit(X_train, y_train)

# -----------------------------
# Evaluate
# -----------------------------
y_pred = model.predict(X_test)
print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nReport:\n", classification_report(y_test, y_pred))

# -----------------------------
# Save model
# -----------------------------
joblib.dump(model, MODEL_PATH)
print(f"\nModel saved at: {MODEL_PATH}")
