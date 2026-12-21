from comparison.nlp_engine.comparison_engine import compare_contracts

contract_a = {
    "PAYMENT": "Payment must be completed within 30 days.",
    "TERMINATION": "Either party may terminate the agreement with notice."
}

contract_b = {
    "PAYMENT": "Payment must be completed within 60 days.",
    "CONFIDENTIALITY": "Both parties must protect confidential information."
}

results = compare_contracts(contract_a, contract_b)

print("\nCONTRACT COMPARISON REPORT")
print("=" * 40)

for item in results:
    print("\nStatus:", item["status"])
    print("Contract A:", item["clause_a"])
    print("Contract B:", item["clause_b"])
    print("Similarity:", item["similarity"], "%")
    