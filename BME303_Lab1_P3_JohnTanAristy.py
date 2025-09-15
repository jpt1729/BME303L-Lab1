height = int(input('Enter your height in inches: '))
weight = int(input('Enter your weight in pounds: '))

print(f"Height: {height} inches")
print(f"Weight: {weight} pounds")
print(f"BMI: {int(weight/(height**2)*703)}")