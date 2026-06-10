from sklearn.metrics.pairwise import cosine_similarity
from services.embedding_service import get_embedding

def semantic_agent(state):

    results = []

    for pair in state["section_pairs"]:

        emb_old = get_embedding(pair["old"])
        emb_new = get_embedding(pair["new"])

        similarity = cosine_similarity(
            [emb_old],
            [emb_new]
        )[0][0]

        results.append({
            "similarity": float(similarity),
            "old": pair["old"],
            "new": pair["new"]
        })

    state["semantic_results"] = results

    return state