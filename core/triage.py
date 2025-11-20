# core/triage.py
def triage_message(message: str):
    msg = message.lower()

    red_flags = ["chest pain", "severe headache", "can't breathe", "seizure", "bleeding", "suicidal"]
    yellow_flags = ["fever", "rash", "weight loss", "cough blood", "persistent pain"]

    if any(flag in msg for flag in red_flags):
        return "red", "⚠️ EMERGENCY: A doctor will contact you immediately."
    if any(flag in msg for flag in yellow_flags):
        return "yellow", "Needs doctor review within 4 hours."
    return "green", "Low risk – monitor symptoms and rest."