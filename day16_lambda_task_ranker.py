tasks = [
    {"name": "OCR_Batch_01", "pages": 120, "priority": 2},
    {"name": "PDF_Merge_04", "pages": 45, "priority": 1},
    {"name": "TIFF_Export_02", "pages": 310, "priority": 3},
    {"name": "Audit_Check_09", "pages": 85, "priority": 1},
]
def analyze_tasks(task_list: list[dict]) -> None:
    if not task_list:
        print("No tasks to analyze.")
        return
by_sort = sorted(tasks, key=lambda t: (t["priority"], -t["pages"]))
max_page = max(tasks, key=lambda item: item["priority"])
min_page = min(tasks, key=lambda item: item["priority"])

print("=== Execution Queue (By Priority, Then Largest Page Count) ===")
for idx, task in enumerate(by_sort, start=1):
    print(f"{idx}. {task['name']} (Priority: {task['priority']}, Pages: {task['pages']})")

print()
print("Heaviest Task:",max_page)
print("Lightest Task:",min_page)
