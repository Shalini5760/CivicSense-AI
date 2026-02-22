def assign_priority(words):
    if "danger" in words or "accident" in words or "children" in words:
        return "Critical"
    if "dirty" in words or "garbage" in words:
        return "High"
    return "Medium"
