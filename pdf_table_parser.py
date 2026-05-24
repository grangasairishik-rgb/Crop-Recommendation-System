import pdfplumber


# =====================================================
# EXTRACT TABLES FROM PDF
# =====================================================

def extract_tables_from_pdf(pdf_path):

    extracted_text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            # =========================================
            # EXTRACT TABLES
            # =========================================

            tables = page.extract_tables()

            if tables:

                for table in tables:

                    for row in table:

                        if row:

                            row_text = " ".join(
                                [
                                    str(cell)
                                    for cell in row
                                    if cell is not None
                                ]
                            )

                            extracted_text += (
                                row_text + "\n"
                            )

            # =========================================
            # NORMAL TEXT EXTRACTION
            # =========================================

            text = page.extract_text()

            if text:

                extracted_text += text + "\n"

    return extracted_text


# =====================================================
# TESTING
# =====================================================

if __name__ == "__main__":

    pdf_path = "sample_soil_report.pdf"

    result = extract_tables_from_pdf(
        pdf_path
    )

    print(result)