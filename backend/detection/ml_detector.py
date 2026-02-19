import os
import joblib
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "mental_health_model.pkl")

model = None

def load_model():
    global model
    if model is None:
        model = joblib.load(MODEL_PATH)
        print("✅ ML model loaded")
    return model

def predict_mental_health(text: str):
    clf = load_model()

    probs = clf.predict_proba([text])[0]
    classes = clf.classes_

    idx = int(np.argmax(probs))
    label = classes[idx]
    confidence = float(probs[idx])

    print(f"[ML OUTPUT] {label} ({confidence:.2f})")

    return label, confidence
