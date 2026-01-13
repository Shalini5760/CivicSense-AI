def predict_days(priority):
    """
    ML-based (rule simulated) resolution time prediction
    """
    if priority == "Critical":
        return "1-2 days"
    elif priority == "High":
        return "3-5 days"
    elif priority == "Medium":
        return "6-10 days"
    else:
        return "10-15 days"
