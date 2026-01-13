def assign_priority(text: str) -> str:
    if "fire" in text or "accident" in text:
        return "Critical"
    if "garbage" in text or "sewage" in text:
        return "High"
    if "not working" in text:
        return "Medium"
    return "Low"
