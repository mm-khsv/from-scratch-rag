from pathlib import Path


def save_chunks(chunks, output_dir="chunks"):

    output_path = Path(output_dir)

    output_path.mkdir(parents=True, exist_ok=True)

    for i, chunk in enumerate(chunks):

        file_path = output_path / f"chunk_{i}.txt"

        text = "\n".join(chunk["lines"])

        file_path.write_text(
            text,
            encoding="utf-8"
        )

    print(f"{len(chunks)} chunks saved in: {output_path}")