
import pypdf
import sys

with open('log.txt', 'w') as log:
    try:
        log.write("Starting extraction...\n")
        reader = pypdf.PdfReader('swagatam.pdf.pdf')
        log.write(f"Number of pages: {len(reader.pages)}\n")
        text = ""
        for i, page in enumerate(reader.pages):
            extracted = page.extract_text()
            if not extracted:
                log.write(f"Page {i+1} has no text.\n")
            text += (extracted or "") + "\n"
        
        with open('pdf_content.txt', 'w', encoding='utf-8') as f:
            f.write(text)
        log.write("Finished extracting text to pdf_content.txt\n")
    except Exception as e:
        log.write(f"Error extracting text: {e}\n")
