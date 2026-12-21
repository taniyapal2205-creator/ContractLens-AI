from comparison.nlp_engine.similarity import calculate_similarity


def compare_contracts(clauses_a, clauses_b):

    results = []

    matched_a = set()
    matched_b = set()

    pairs = []

    # Calculate similarity between all clause pairs
    for name_a, text_a in clauses_a.items():

        for name_b, text_b in clauses_b.items():

            score = calculate_similarity(text_a, text_b)

            pairs.append((score, name_a, name_b))

    # Sort by highest similarity
    pairs.sort(reverse=True)

    # Match clauses only once
    for score, name_a, name_b in pairs:

        if name_a in matched_a or name_b in matched_b:
            continue

        # Experimental matching threshold
        if score < 55:
            continue

        matched_a.add(name_a)
        matched_b.add(name_b)

        if score >= 85:
            status = "Unchanged"
        else:
            status = "Modified"

        results.append({
            "clause_a": name_a,
            "clause_b": name_b,
            "text_a": clauses_a[name_a],
            "text_b": clauses_b[name_b],
            "similarity": score,
            "status": status
        })

    # Identify deleted clauses
    for name_a, text_a in clauses_a.items():

        if name_a not in matched_a:

            results.append({
                "clause_a": name_a,
                "clause_b": None,
                "text_a": text_a,
                "text_b": "",
                "similarity": 0,
                "status": "Deleted"
            })

    # Identify added clauses
    for name_b, text_b in clauses_b.items():

        if name_b not in matched_b:

            results.append({
                "clause_a": None,
                "clause_b": name_b,
                "text_a": "",
                "text_b": text_b,
                "similarity": 0,
                "status": "Added"
            })

    return results