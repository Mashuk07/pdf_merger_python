from pypdf import PdfReader

files = ["Final_Thesis.pdf", "Thesis_Maimun_(AI)_(1).pdf", "Thesis_Maimuna_(AI)_(2).pdf"]

for file in files:
    try:
        pdf = PdfReader(file, strict=False)
        print(f"OK: {file} - {len(pdf.pages)} pages")
    except Exception as e:
        print(f"ERROR: {file}")
        print(e)