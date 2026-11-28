def get_book_info() -> tuple[str, str, int]:
  book_title = input("Enter book title: ").strip().title()
  author_name = input("Enter author name: ").strip().title()
  while True:
    try:
      total_pages = int(input("Enter total pages: ").strip())
      break
    except ValueError:
      print("Please enter a valid number for pages.")
  return (book_title, author_name, total_pages)


book = get_book_info()
print(f"Data type: {type(book)}")

title, author, pages = book
print(f"Saved Record -> '{title}' by {author} ({pages} pages)")