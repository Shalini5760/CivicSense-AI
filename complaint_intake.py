import re

def clean_complaint_text(complaint: str) -> str:
    """
    Cleans a citizen complaint text by:
    - Converting to lowercase
    - Removing special characters
    - Removing extra spaces
    """
    text = complaint.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def get_complaint():
    """
    Takes complaint input from user and cleans it
    """
    complaint = input("Enter your complaint: ")
    return clean_complaint_text(complaint)
