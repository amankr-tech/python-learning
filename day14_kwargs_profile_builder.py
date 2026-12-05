ALLOWED_FIELDS = {"age", "city", "course", "role", "skills", "github"}


def build_profile(name: str, **fields) -> dict:
  profile = {"name": name.strip().title()}
  for k, v in fields.items():
    clean_key = k.strip().lower()
    if clean_key not in ALLOWED_FIELDS:
      print(f"Warning: Ignoring unsupported field '{k}'")
      continue
    profile[clean_key] = v
  return profile


def display_profile(profile: dict) -> None:
  print("=== Profile Card ===")
  print(f"Name: {profile['name']}")
  if len(profile) == 1:
    print("No additional details provided.\n")
    return
  for k, v in profile.items():
    if k == "name":
      continue
    print(f"{k.capitalize()}: {v}")
  print()


p1 = build_profile(
    "aman", age=20, city="New Delhi", course="BCA", github="amankr-tech"
)
display_profile(p1)

p2 = build_profile(
    "priya", role="Backend Intern", salary=45000, skills="Python, SQL"
)
display_profile(p2)

p3 = build_profile("rahul")
display_profile(p3)