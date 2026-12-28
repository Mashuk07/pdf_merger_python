from pypdf import PdfReader

files = ["your_final_1.pdf", "your_file_2.pdf", "your_file_3.pdf"]

for file in files:
    try:
        pdf = PdfReader(file, strict=False)
        print(f"OK: {file} - {len(pdf.pages)} pages")
    except Exception as e:
        print(f"ERROR: {file}")
        print(e)
