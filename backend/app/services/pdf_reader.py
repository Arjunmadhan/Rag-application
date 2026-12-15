import pymupdf


def read_pdf(data: bytes) -> tuple[int, list[tuple[int, str]]]:
    try:
        pdf = pymupdf.open(stream=data, filetype="pdf")
    except (pymupdf.FileDataError, ValueError) as error:
        raise ValueError("Choose a valid PDF file.") from error

    with pdf:
        if not pdf.is_pdf or pdf.needs_pass:
            raise ValueError("Choose a PDF that opens without a password.")

        passages = []
        for page_number, page in enumerate(pdf, start=1):
            words = page.get_text(sort=True).replace("\x00", "").split()
            for start in range(0, len(words), 120):
                passages.append((page_number, " ".join(words[start:start + 150])))
                if start + 150 >= len(words):
                    break

        if not passages:
            raise ValueError("This PDF contains no searchable text. Choose a text-based PDF.")
        return pdf.page_count, passages
