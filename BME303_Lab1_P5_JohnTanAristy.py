total = float(input("What is the total price of your order: "))
num_tubes = int(input("How many test tubes will be ordered: "))

real_price = (total - 11.99)/1.0825
print(f"The price per test tube is: {round(real_price/num_tubes, 2)}")