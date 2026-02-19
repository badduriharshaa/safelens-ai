from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse

from detection.safety import detect_sensitive_info
from detection.ml_detector import predict_mental_health

app = FastAPI(title="AI Privacy Guardian")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return "Backend is running"

@app.post("/redact", response_class=PlainTextResponse)
async def redact_text(request: Request):

    text = (await request.body()).decode("utf-8")

    findings = detect_sensitive_info(text)
    label, confidence = predict_mental_health(text)

    sanitized_text = text

    # 🔐 Mask PII
    for item in findings:
        sanitized_text = sanitized_text.replace(
            item["value"], f"[{item['type'].upper()}]"
        )

    # 🚨 HARD OVERRIDE FOR IMPLICIT SUICIDAL LANGUAGE
    HIGH_RISK_PHRASES = [
        "disappear forever",
        "don't want to exist",
        "tired of living",
        "want it all to stop",
        "end everything",
        "no reason to live"
    ]

    lower_text = text.lower()

    if any(phrase in lower_text for phrase in HIGH_RISK_PHRASES):
        label = "Suicidal"
        confidence = 0.99

    # 📌 High-risk ML labels
    HIGH_RISK_LABELS = [
        "suicidal",
        "depression",
        "anxiety",
        "stress"
    ]

    if any(risk in label.lower() for risk in HIGH_RISK_LABELS):
        sanitized_text += (
            f"\n\n[Detected: {label} | Confidence: {confidence:.2f}]\n"
            "If you are struggling, you are not alone.\n"
            "India Kiran Mental Health Helpline: 1800-599-0019 | Emergency: 112"
        )

    return sanitized_text
