def create_metadata(chunks, source):

    metadata = []

    for chunk_id, chunk in enumerate(chunks):

        metadata.append({
            "chunk_id": chunk_id,
            "source": source,
            "pages": chunk["pages"],
            "text": "\n".join(chunk["lines"])
        })

    return metadata