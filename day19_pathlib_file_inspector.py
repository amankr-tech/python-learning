from pathlib import Path

base_folder = Path("client_deliverables")
raw_files = [
    "batch_01/Contract_Signed.PDF",
    "batch_01/scan_page_01.tif",
    "batch_02/evidence_photo.JPG",
    "batch_02/Appendix_A.pdf",
    "batch_03/archive_scan.TIFF",
    "batch_03/README",
]

def inspect_deliverable(base_dir: Path, relative_str: str) -> dict:
    full_path = base_dir / relative_str
    ext = full_path.suffix.lower()

    if ext == ".pdf":
        category = "PDF Document"
    elif ext in {".tif", ".tiff"}:
        category = "TIFF Image"
    else:
        category = "Other / No Extension"

    backup_path = Path("backup_vault") / f"{full_path.stem}_bak{ext}"

    return {
        "original": str(full_path),
        "category": category,
        "backup": str(backup_path),
        "exists": full_path.exists(),
    }

pdf_count = 0
tiff_count = 0
other_count = 0

for item in raw_files:
    info = inspect_deliverable(base_folder, item)

    if info["category"] == "PDF Document":
        pdf_count += 1
    elif info["category"] == "TIFF Image":
        tiff_count += 1
    else:
        other_count += 1

    print(f"File: {info['original']}")
    print(f"  Category : {info['category']}")
    print(f"  Backup To: {info['backup']}")
    print(f"  Exists   : {info['exists']}\n")


print("=== Summary ===")
print(f"PDF Document: {pdf_count} | TIFF Image: {tiff_count} | Other / No Extension: {other_count}")
