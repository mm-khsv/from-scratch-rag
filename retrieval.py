from sklearn.metrics.pairwise import cosine_similarity


def retrieve(query_embedding, chunk_embeddings, chunks, top_k=2):
    similarities = cosine_similarity(
        [query_embedding],
        chunk_embeddings
    )[0]

    ranked_indices = similarities.argsort()[::-1]

    results = []

    for index in ranked_indices[:top_k]:
        results.append({
            "chunk": chunks[index],
            "score": similarities[index]
        })

    return results
