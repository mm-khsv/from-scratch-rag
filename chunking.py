def create_chunks(pages, chunk_size=3, chunk_overlap=1):

    lines = []

    for page in pages:

        page_number = page["page"]
        text = page["text"]

        for line in text.split("\n"):

            line = line.strip()

            if line:
                lines.append({
                    "text": line,
                    "page": page_number
                })

    chunks = []

    start = 0

    while start < len(lines):

        end = start + chunk_size

        chunk_lines = lines[start:end]

        pages_in_chunk = sorted(
            set(
                item["page"]
                for item in chunk_lines
            )
        )

        chunks.append({
            "lines": [
                item["text"]
                for item in chunk_lines
            ],
            "pages": pages_in_chunk
        })

        start += chunk_size - chunk_overlap

    return chunks
