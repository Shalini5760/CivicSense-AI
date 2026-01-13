def format_complaint(text, category, department, priority, resolution_time):
    return {
        "issue": text,
        "category": category,
        "department": department,
        "priority": priority,
        "resolution_time": resolution_time
    }
