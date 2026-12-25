def calculate_split(pages_input: str, workers_input: str) -> tuple[int, int] | None:
    pages_clean = pages_input.strip()
    workers_clean = workers_input.strip()

    try:
        total_pages = int(pages_clean)
        workers = int(workers_clean)

        if total_pages <= 0:
            raise ValueError("Total pages must be greater than zero.")
        if workers < 0:
            raise ValueError("Workers cannot be negative.")

        per_worker = total_pages // workers
        remainder = total_pages % workers
    except ValueError as err:
        print(f"Input Error: {err}")
        return None
    except ZeroDivisionError:
        print("Math Error: Cannot split pages across 0 workers.")
        return None
    else:
        return (per_worker, remainder)


while True:
    pages_raw = input("Enter total pages (or 'exit'): ")
    if pages_raw.strip().lower() == "exit":
        break

    workers_raw = input("Enter number of workers: ")
    result = calculate_split(pages_raw, workers_raw)

    if result is not None:
        each, left = result
        print(f"Each worker gets {each} pages (Remaining: {left} pages).")
