import PyPDF2

def extract_text_from_pdf(file_path):
    with open(file_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text += page.extract_text() + "\n"
    return text

# Extract text from the DPDP Act PDF
text = extract_text_from_pdf('/workspace/dpdp-act.pdf')
print(text[:2000])  # Print first 2000 characters to get an overview