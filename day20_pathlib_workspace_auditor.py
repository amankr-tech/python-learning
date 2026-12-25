from pathlib import Path

sandbox = Path(__file__).resolve().parent / "audit_sandbox"

def create_sample_workspace(base_dir: Path) -> None:
    folders = [
        base_dir / "invoices",
        base_dir / "scans" / "2026",
        base_dir / "archive",
    ]
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)

    (base_dir / "invoices" / "inv_01.pdf").write_text("Invoice 1 data", encoding="utf-8")
    (base_dir / "invoices" / "inv_02.PDF").write_text("Invoice 2 larger data payload", encoding="utf-8")
    (base_dir / "scans" / "2026" / "page_01.tif").write_text("TIFF binary placeholder", encoding="utf-8")
    (base_dir / "scans" / "2026" / "page_02.tiff").write_text("Second TIFF page", encoding="utf-8")
    (base_dir / "archive" / "notes.txt").write_text("Audit notes", encoding="utf-8")

def audit_directory(base_dir: Path) -> dict[str, int]:
    if not base_dir.exists() or not base_dir.is_dir():
        print(f"Error: {base_dir} does not exist.")
        return {}

    print(f"=== Recursive Audit: {base_dir.name} ===")
    total_files = 0
    total_size = 0
    ext_counts: dict[str, int] = {}

    for p in sorted(base_dir.rglob("*")):
        if p.is_file():
            size = p.stat().st_size
            ext = p.suffix.lower()

            total_files += 1
            total_size += size
            ext_counts[ext] = ext_counts.get(ext, 0) + 1

            print(f"- {p.relative_to(base_dir)} ({size} bytes)")

    print(f"\nTotal Files: {total_files} | Total Size: {total_size} bytes")
    print(f"Counts by Extension: {ext_counts}")
    return ext_counts

create_sample_workspace(sandbox)
audit_directory(sandbox)
