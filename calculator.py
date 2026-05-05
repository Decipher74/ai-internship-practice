
#this is comment

num1 = float(input("Enter the first number: "))
operation = input("Enter the required operation: ")
num2 = float(input("Enter the second number: "))


if operation == "+":
    print(num1 + num2)

elif operation == "-":
    print(num1 - num2)

elif operation == "*":
    print(num1 * num2)

elif operation == "/":
    print(num1 / num2)

else:
    print("Kindly input valid operation")