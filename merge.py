from pypdf import PdfWriter

merger = PdfWriter()

files = ["your_final_1.pdf", "your_file_2.pdf", "your_file_3.pdf"]

for file in files:
    merger.append(file)

merger.write("combined.pdf")
merger.close()

print("PDFs merged successfully!")
