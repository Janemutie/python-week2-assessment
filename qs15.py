myFamily = {
    "father": {"name": "John", "year": 1985},
    "mother": {"name": "Jane", "year": 1990}
}

family_member = input("Enter 'father' or 'mother': ").lower()

if family_member in myFamily:
    family_info = myFamily[family_member]
    print(f"{family_member.capitalize()}'s name: {family_info['name']}, Birth year: {family_info['year']}")
else:
    print("Family member not found.")
