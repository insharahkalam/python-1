# # ======== First Program of python ========
# # Task 1: Write a program which take input from the user  about their Name, age, address, salary
# # (data type float)and last meal which they ate. The program should be able to print the output line by line.

name = input("Enter Your Name: ")
age = input("Enter Your Age: ")
address = input("Enter Your Complete Address: ")
salary = float(input("Enter your Salary: "))
meal = input("Enter Your Last Meal: ")

print(
    "My name is",
    name,
    "I am",
    age,
    "years old. I live in",
    address,
    "My salary is",
    salary,
    "The last meal I ate was",
    meal,
)


# ======== Second Program of python ========

# Task2: Write a program which takes the input from the user about shopping list and their prices. List should
# consist of at least 5 items.

# Optional:
# User should be able to list the price of each item.
# At the end the output should also show the total cost of the grocery items

print(
    "\nPLEASE ENTER THE NAMES OF YOUR GROCERY ITEMS AND THEIR CORRESPONDING PRICES BELOW.\n"
)

item1 = input("Enter Item 1: ")
price1 = int(input(f"Enter price of {item1}: "))
item2 = input("Enter Item 2: ")
price2 = int(input(f"Enter price of {item2}: "))
item3 = input("Enter Item 3: ")
price3 = int(input(f"Enter price of {item3}: "))
item4 = input("Enter Item 4: ")
price4 = int(input(f"Enter price of {item4}: "))
item5 = input("Enter Item 5: ")
price5 = int(input(f"Enter price of {item5}: "))

total_cost = price1 + price2 + price3 + price4 + price5
print("Your Total Costs is: ", total_cost)


# ======== Third Program of python ========
# Create two variables in which user can assign values in it. Sary Arithmetic operations output mai print ho ny cahahiye
# Hint: Use typecasting and user input function

num1 = int(input("Enter A Random Number 1: "))
num2 = int(input("Enter A Random Number 2: "))

print("\nsum of given two number is:", num1 + num2)
print("subtract of given two number is:", num1 - num2)
print("multiple of given two number is:", num1 * num2)
print("division of given two number is:", num1 / num2)
print("modulus of given two number is:", num1 % num2)
print("integer devision of given two number is:", num1 // num2)

# ======== Fourth Program of python ========

# Task4: Write a program jiskay output mai ye aye.
# Output:
# Enter your name: Ali
# Enter your age: 18
# Enter your favorite color: Blue

# Hello Ali!
# You are 18 years old and your favorite color is Blue.

name = input("Enter your name: ")
age = input("Enter your age: ")
color = input("Enter your favorite color: ")

print("\nHello", name)
print("You are", age, "years old and your favorite color is", color)
