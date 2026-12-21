from comparison.nlp_engine.similarity import calculate_similarity

clause_a = "Payment must be completed within 30 days."
clause_b = "The amount shall be paid within one month."

score = calculate_similarity(clause_a, clause_b)

print("SEMANTIC SIMILARITY TEST")
print("------------------------")
print("Clause A:", clause_a)
print("Clause B:", clause_b)
print("Similarity Score:", score, "%")