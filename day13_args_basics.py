def build_tag_line(category: str, *tags: str) -> str:
  if not tags:
    return f"{category}: No tags"
  joined_tags = ", ".join(t.strip().lower() for t in tags)
  return f"{category}: {joined_tags}"


print(build_tag_line("Backend", "Python", "FastAPI", "SQL"))
print(build_tag_line("Tools", "Git"))
print(build_tag_line("Notes"))