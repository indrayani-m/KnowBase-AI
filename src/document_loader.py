
import pymupdf
from langchain_core.documents import Document


def load_pdf(file_bytes, filename):

    documents = []

    pdf = pymupdf.open(
        stream=file_bytes,
        filetype="pdf"
    )

    for page_number, page in enumerate(pdf):

        text = page.get_text("text").strip()

        if text:

            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": filename,
                        "page": page_number + 1
                    }
                )
            )

    pdf.close()

    return documents
