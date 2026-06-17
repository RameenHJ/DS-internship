print("Addition: 1")
print("Subtraction: 2")
print("Multiplication: 3")
print("Division: 4")
option = float(input("Choose an operation: "))

if option in [1, 2, 3, 4]:
 num1 = float(input("Enter number 1: "))
 num2 = float(input("Enter number 2: "))

if option == 1:
    result = num1 + num2
    print("Result: ", result)
elif option == 2:
    result = num1 - num2
    print("Result: ", result)
elif option == 3:
    result = num1 * num2
    print("Result: ", result)
elif option == 4:
    if num2 != 0:
        result = num1 / num2
        print("Result: ", result)
    else:
        print("Error: Division by zero is not allowed.")