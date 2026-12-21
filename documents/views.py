from django.shortcuts import render

from documents.utils import extract_text

from comparison.nlp_engine.preprocessing import clean_text
from comparison.nlp_engine.clause_extraction import extract_clauses
from comparison.nlp_engine.comparison_engine import compare_contracts


def upload_contracts(request):

    if request.method == "POST":

        contract_a = request.FILES.get("contract_a")
        contract_b = request.FILES.get("contract_b")

        if not contract_a or not contract_b:

            return render(request, "documents/upload.html", {
                "error": "Please upload both contracts."
            })

        try:

            # Extract text
            text_a = clean_text(extract_text(contract_a))
            text_b = clean_text(extract_text(contract_b))

            # Extract clauses
            clauses_a = extract_clauses(text_a)
            clauses_b = extract_clauses(text_b)

            if not clauses_a or not clauses_b:

                return render(request, "documents/upload.html", {
                    "error": "Could not identify clauses in both documents."
                })

            # Compare contracts
            results = compare_contracts(clauses_a, clauses_b)

            # Calculate summary
            summary = {
                "total": len(results),
                "unchanged": sum(
                    1 for item in results
                    if item["status"] == "Unchanged"
                ),
                "modified": sum(
                    1 for item in results
                    if item["status"] == "Modified"
                ),
                "added": sum(
                    1 for item in results
                    if item["status"] == "Added"
                ),
                "deleted": sum(
                    1 for item in results
                    if item["status"] == "Deleted"
                )
            }

            return render(request, "documents/result.html", {
                "results": results,
                "summary": summary
            })

        except Exception as error:

            return render(request, "documents/upload.html", {
                "error": f"Comparison failed: {error}"
            })

    return render(request, "documents/upload.html")