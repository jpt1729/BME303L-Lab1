height = int(input('Enter your height in in: '))
weight = int(input('Enter your weight in lbs: '))

height_m = height/39.37
weight_kgs = weight/2.205

print(f"Height: {height}")
print(f"Weight: {weight}")
print(f"BMI: {round(weight_kgs/(height_m**2), 1)}")