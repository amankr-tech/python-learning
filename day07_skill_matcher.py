candidate_skills = set()
required_skills = set()
while True:
    user = input("ENTER candidate skills (or 'exit' to quit): ").strip().lower()
    if user == "exit":
        break
    if user:
        candidate_skills.add(user)

    while True:
        req = input("ENTER required skills (or 'exit' ): ").strip().lower()
        if req == "exit":
            break
        if req:
            required_skills.add(req)
matching_skills  = candidate_skills & required_skills
missing_skills = required_skills - candidate_skills
extra_skills = candidate_skills - required_skills
if len(required_skills) > 0:
    match_percentage = (len(matching_skills) / len(required_skills)) * 100
else:
    match_percentage = 0.0

print(f"Matching skills: {matching_skills}")
print(f"Match percentage: {match_percentage:.2f}%")
print(f"Missing skills: {missing_skills}")
print(f"Extra skills: {extra_skills}")
