from pathlib import Path

from metadata import create_metadata
from chunking import create_chunks
from embedding import create_embeddings
from vector_store import create_index, search
from generator import generate_answer
from pdf_loader import load_pdf
from save_chunks import save_chunks

def main():

    content = load_pdf(
        "data/rag.pdf"
    )

    chunks = create_chunks(
        content,
        chunk_size=10,
        chunk_overlap=2
    )
    save_chunks(chunks)

    print("\n===== CHUNKS =====\n")

    for i, chunk in enumerate(chunks):
        print(f"Chunk {i}")
        print("pages")
        print(chunk["pages"])
        print("\n".join(chunk["lines"]))
        print("-" * 50)

    metadata = create_metadata(
        chunks,
        source="rag.pdf"
    )

    print("\n===== METADATA =====\n")

    for item in metadata:
        print(item)
        print("-" * 50)

    chunk_texts = [
        "\n".join(chunk["lines"])
        for chunk in chunks
    ]

    chunk_embeddings = create_embeddings(
        chunk_texts
    )

    print("\nEmbedding shape:")
    print(chunk_embeddings.shape)

    index = create_index(
        chunk_embeddings
    )

    query = "Where are embeddings stored?"

    query_embedding = create_embeddings(
        [query]
    )[0]

    scores, indices = search(
        index,
        query_embedding,
        top_k=2
    )

    print("\n===== RETRIEVAL RESULTS =====\n")

    retrieved_chunks = []

    for rank, (score, chunk_index) in enumerate(
        zip(scores, indices),
        start=1
    ):

        item = metadata[chunk_index]

        print(f"Rank: {rank}")
        print(f"Score: {score:.4f}")
        print(f"Chunk ID: {item['chunk_id']}")
        print(f"Source: {item['source']}")
        print(f"Page: {item['pages']}")
        print("Text:")
        print(item["text"])
        print("-" * 50)

        retrieved_chunks.append(
            item["text"]
        )

    context = "\n\n".join(
        retrieved_chunks
    )

    print("\n===== CONTEXT =====\n")
    print(context)


    answer = generate_answer(
        query,
        context
    )

    print("\n===== GENERATED ANSWER =====\n")
    print(answer)


if __name__ == "__main__":
    main()
    