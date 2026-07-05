import re
import spacy

nlp = spacy.load("en_core_web_sm")


def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return match.group(0) if match else "Not Found"


def extract_phone(text):
    match = re.search(r'(\+91[- ]?)?[6-9]\d{9}', text)
    return match.group(0) if match else "Not Found"


def extract_name(text):
    doc = nlp(text)

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text

    return "Not Found"


def extract_education(text):
    keywords = [
        "B.Tech",
        "Bachelor",
        "M.Tech",
        "Master",
        "B.E",
        "MCA",
        "BCA",
        "MBA",
        "Diploma"
    ]

    education = []

    for word in keywords:
        if word.lower() in text.lower():
            education.append(word)

    if education:
        return ", ".join(set(education))

    return "Not Found"


def extract_experience(text):
    match = re.search(r'(\d+)\+?\s*(years|year|yrs|yr)', text.lower())

    if match:
        return match.group(0)

    return "Not Mentioned"