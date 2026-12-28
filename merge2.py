import os
from pypdf import PdfWriter

print("Starting PDF merger...")

merger = PdfWriter()

files = ["your_final_1.pdf", "your_file_2.pdf", "your_file_3.pdf"]


for file in files:
    if not os.path.exists(file):
        print(f"ERROR: Cannot find {file}")
        input("Press Enter to exit...")
        exit()

    merger.append(file)
    print(f"Added: {file}")

merger.write("combined.pdf")
merger.close()

print("SUCCESS! combined.pdf created.")

input("Press Enter to exit...")
