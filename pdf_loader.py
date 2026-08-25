import fitz
import re


def remove_page_number(text, page_number):

    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        line = line.strip()

        if line == str(page_number):
            continue

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def load_pdf(path):

    document = fitz.open(path)

    pages = []

    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        text = remove_page_number(
            text,
            page_number
        )

        pages.append({
            "page": page_number,
            "text": text
        })

    document.close()

    return pages