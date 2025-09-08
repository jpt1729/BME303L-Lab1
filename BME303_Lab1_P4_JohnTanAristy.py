data = []

for i in range(3):
    name = input(f"Enter patient {i + 1}'s name: ")
    dob = input(f"Enter patient {i + 1}'s date of birth (YYYYMMDD): ")
    id = name.replace(" ", "") + dob

    data.append({"name": name, "dob": dob, "id": id})

print(f'{"Name":<16}{"Date of Birth":<25}{"Identifier":<22}')
for person in data:

    print(f'{person["name"]:<16}{person["dob"]:<25}{person["id"]:<22}')
