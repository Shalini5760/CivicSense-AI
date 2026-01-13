def classify(words):
    """
    Simple rule-based classifier
    """
    if not words:
        return "General", "Municipal Office"

    keywords = {
        "road": ("Infrastructure", "Public Works Department"),
        "pothole": ("Infrastructure", "Public Works Department"),
        "garbage": ("Sanitation", "Municipal Corporation"),
        "water": ("Water Supply", "Water Board"),
        "electricity": ("Electricity", "Electricity Board"),
        "streetlight": ("Electricity", "Electricity Board"),
        "drain": ("Drainage", "Drainage Department"),
        "sewage": ("Drainage", "Drainage Department")
    }

    for word in words:
        if word in keywords:
            return keywords[word]

    return "General", "Municipal Office"
