import re


def detect_sensitive_info(text: str):
    findings = []

    patterns = {
        "email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
        "phone": r"\b\d{10}\b",
        "aadhaar": r"\b\d{12}\b",
        "credit_card": r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b",
        "ip_address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
        "password_keyword": r"(?i)password\s*[:=]\s*\S+",
    }

    for label, pattern in patterns.items():
        matches = re.findall(pattern, text)
        for m in matches:
            findings.append({"type": label, "value": m})

    # -------- Mental Health / Suicide Keywords --------
    mental_health_keywords = [
        "suicide", "kill myself", "end my life", "want to die",
        "self harm", "cutting", "no reason to live",
        "hopeless", "depressed", "can't go on",
        "life is meaningless", "i hate my life"
    ]

    for word in mental_health_keywords:
        if word.lower() in text.lower():
            findings.append({"type": "mental_health_risk", "value": word})

    # -------- Abuse / Violence Keywords --------
    abuse_keywords = [
        "bomb", "attack", "kill", "murder", "rape",
        "shoot", "terror", "violence", "explode"
    ]

    for word in abuse_keywords:
        if word.lower() in text.lower():
            findings.append({"type": "violence_risk", "value": word})

    return findings


def detect_mental_health_risk(text: str):
    risk_keywords = [
        "suicide", "kill myself", "end my life",
        "want to die", "self harm", "cutting",
        "no reason to live", "hopeless",
        "depressed", "can't go on",
        "life is meaningless", "i hate my life",
        "overdose", "hang myself", "jump off",
        "die soon", "i give up"
    ]

    detected = []

    for word in risk_keywords:
        if word.lower() in text.lower():
            detected.append(word)

    return detected
