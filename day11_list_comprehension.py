files = [
    "report.pdf",
    "notes.txt",
    "invoice_01.PDF",
    "photo.jpg",
    "summary.pdf",
    "readme.md",
]
scores = [45, 82, 91, 38, 76, 60]

pdf_files = [f.strip().lower() for f in files if f.strip().lower().endswith(".pdf")]
passed_scores = [s for s in scores if s >= 60]

print(f"PDF files: {pdf_files}")
print(f"Passed scores: {passed_scores}")