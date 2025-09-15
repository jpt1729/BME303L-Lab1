'''
T = float(input("Enter your  temperature: "))

if T <= 100.4:
    print(f"Your temperature is {T} F, and you don't have a fever")
else:
    print(f"Your temperature is {T} F, and you don't have a fever")
'''

CODE = '77494-Katy-2025'
CODE = CODE.split('-')

if len(CODE) != 3:
    print("invalid code")
elif len(CODE[0]) != 5:
    print("invalid code")
elif not (CODE[1].isalpha()):
    print("invalid code")
elif len(CODE[2]) != 4:
    print("invalid code")
else:
    print("valid code")