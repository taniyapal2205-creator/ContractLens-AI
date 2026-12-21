from nlp_engine.preprocessing import clean_text
from nlp_engine.clause_extraction import extract_clauses


sample_text = """
1. PAYMENT TERMS

The employee shall receive Rs. 30,000 per month.

2. CONFIDENTIALITY

The employee must protect company information.

3. TERMINATION

Either party may terminate this agreement.
"""


# Text preprocessing
cleaned_text = clean_text(sample_text)

print("CLEANED TEXT:")
print(cleaned_text)


# Clause extraction
clauses = extract_clauses(cleaned_text)

print("\nEXTRACTED CLAUSES:")

for name, content in clauses.items():

    print("\nClause:", name)
    print("Content:", content)