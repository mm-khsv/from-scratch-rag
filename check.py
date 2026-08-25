import pymupdf

doc = pymupdf.open("data/rag.pdf")

for i in range(1, 3):
    page = doc[i]

    print(f"\n{'=' * 60}")
    print(f"PAGE {i + 1}")
    print(f"{'=' * 60}")

    print(page.get_text()[:5000])