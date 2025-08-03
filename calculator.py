# Calculator Program
# Step 1: Ask the user to input the first number
num1 = float(input("Enter the first number: "))
# Step 2: Ask the user to input the second number
num2 = float(input("Enter the second number: "))

# Add the two numbers 
sum_result = num1 + num2
print(f"{num1} + {num2} = {sum_result}")

# Subtract the second number from the first 
difference_result = num1 - num2
print(f"{num1} - {num2} = {difference_result}")

# Multiply the two numbers 
product_result = num1 * num2
print(f"{num1} * {num2} = {product_result}")

# Divide the first number by the second 
if num2 != 0:
    quotient_result = num1 / num2
    print(f"{num1} / {num2} = {quotient_result}")
else:
    print("Cannot divide by zero! ")
