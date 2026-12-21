import re
import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")


def extract_entities(text):

    doc = nlp(text)

    entities = {
        "PERSON": [],
        "ORGANIZATION": [],
        "DATE": [],
        "MONEY": [],
        "DURATION": [],
        "EMAIL": [],
        "PHONE": []
    }

    # Extract standard NLP entities
    for ent in doc.ents:

        if ent.label_ == "PERSON":
            entities["PERSON"].append(ent.text)

        elif ent.label_ == "ORG":
            entities["ORGANIZATION"].append(ent.text)

        elif ent.label_ == "DATE":
            entities["DATE"].append(ent.text)

        elif ent.label_ == "MONEY":
            entities["MONEY"].append(ent.text)

    # Extract contract duration
    duration_pattern = r'\b\d+\s*(?:days?|weeks?|months?|years?)\b'

    entities["DURATION"] = re.findall(
        duration_pattern, text, re.IGNORECASE
    )

    # Extract email
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

    entities["EMAIL"] = re.findall(email_pattern, text)

    # Extract phone number
    phone_pattern = r'(?<!\w)(?:\+91[\s-]?)?[6-9]\d{9}(?!\w)'

    entities["PHONE"] = re.findall(phone_pattern, text)

    # Remove duplicates
    for key in entities:
        entities[key] = list(dict.fromkeys(entities[key]))

    return entities