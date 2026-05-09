from fastapi import UploadFile
from pypdf import PdfReader
from docx import Document
from io import BytesIO
import pdfplumber


async def extract_text_from_file(file: UploadFile):

    content = await file.read()

    # =========================
    # PDF PARSING
    # =========================
    if file.filename.endswith(".pdf"):

        text = ""

        try:
            # First Try: pypdf
            pdf = PdfReader(BytesIO(content))

            for page in pdf.pages:
                extracted = page.extract_text()

                if extracted:
                    text += extracted + "\n"

        except:
            pass

        # Fallback: pdfplumber
        if not text.strip():

            try:
                with pdfplumber.open(BytesIO(content)) as pdf:

                    for page in pdf.pages:

                        extracted = page.extract_text()

                        if extracted:
                            text += extracted + "\n"

            except:
                pass

        return text.strip()

    # =========================
    # DOCX PARSING
    # =========================
    elif file.filename.endswith(".docx"):

        doc = Document(BytesIO(content))

        text = "\n".join(
            [para.text for para in doc.paragraphs]
        )

        return text.strip()

    else:
        return "Unsupported file format"