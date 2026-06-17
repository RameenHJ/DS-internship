number = int(input("Enter a number: "))

if number % 2 == 0: # % is modulus operator, it gives the remainder of the division
    print("{0} is an even number".format(number))
else:
    print("{0} is an odd number".format(number))