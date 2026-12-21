import re


def clean_text(text):

    # Remove extra spaces
    text = re.sub(r'[ \t]+', ' ', text)

    # Normalize multiple line breaks
    text = re.sub(r'\n\s*\n+', '\n\n', text)

    # Remove leading and trailing spaces
    text = text.strip()

    return text


def normalize_text(text):

    # Convert text to lowercase
    text = text.lower()

    return text


def split_sentences(text):

    # Split text into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)

    return [sentence.strip() for sentence in sentences if sentence.strip()]