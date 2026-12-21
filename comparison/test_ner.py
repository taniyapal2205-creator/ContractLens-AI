from comparison.nlp_engine.entity_extraction import extract_entities


sample_text = """
SERVICE AGREEMENT

This agreement is signed between ABC Technologies
and Rahul Sharma on 21 December 2026.

The company will pay Rahul Sharma Rs. 50,000 per month
for a period of 12 months.

Email: rahul@example.com

Phone: 9876543210
"""


results = extract_entities(sample_text)

print("\nCONTRACT ENTITY EXTRACTION RESULTS")

for entity_type, values in results.items():

    print("\n", entity_type)

    for value in values:
        print(" -", value)