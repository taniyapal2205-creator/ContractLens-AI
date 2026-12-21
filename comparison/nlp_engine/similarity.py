from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the pre-trained NLP model
model = SentenceTransformer('all-MiniLM-L6-v2')


def calculate_similarity(text1, text2):

    # Convert both texts into numerical embeddings
    embedding1 = model.encode([text1])
    embedding2 = model.encode([text2])

    # Calculate cosine similarity
    score = cosine_similarity(embedding1, embedding2)[0][0]

    # Convert score into percentage
    return round(float(score) * 100, 2)


def compare_clauses(clauses_a, clauses_b):

    results = []

    for name_a, text_a in clauses_a.items():

        best_match = None
        best_score = -1

        for name_b, text_b in clauses_b.items():

            score = calculate_similarity(text_a, text_b)

            if score > best_score:
                best_score = score
                best_match = name_b

        results.append({
            "clause_a": name_a,
            "clause_b": best_match,
            "similarity": best_score
        })

    return results
 