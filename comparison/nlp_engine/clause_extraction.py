import re


def extract_clauses(text):

    clauses = {}

    pattern = r'(?m)^\s*(?:\d+(?:\.\d+)*\.?\s*)?([A-Z][A-Z\s&/-]{2,})\s*$'

    matches = list(re.finditer(pattern, text))

    for index, match in enumerate(matches):

        clause_name = match.group(1).strip()

        start = match.end()

        if index + 1 < len(matches):
            end = matches[index + 1].start()
        else:
            end = len(text)

        clause_content = text[start:end].strip()

        if clause_content:
            clauses[clause_name] = clause_content

    return clauses