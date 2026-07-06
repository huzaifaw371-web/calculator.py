# Function to add two numbers
def add(x, y):
    return x + y

# Function to multiply two numbers
def multiply(x, y):
    return x * y

# Take input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform calculations
sum_result = add(num1, num2)
product_result = multiply(num1, num2)

# Display the results
print(f"Addition: {num1} + {num2} = {sum_result}")
print(f"Multiplication: {num1} \times {num2} = {product_result}")
