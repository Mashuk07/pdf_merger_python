from pypdf import PdfWriter

merger = PdfWriter()

files = ["Final_Thesis.pdf", "Thesis_Maimun_(AI)_(1).pdf", "Thesis_Maimuna_(AI)_(2).pdf"]

for file in files:
    merger.append(file)

merger.write("combined.pdf")
merger.close()

print("PDFs merged successfully!")