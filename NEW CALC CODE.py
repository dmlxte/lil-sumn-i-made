# NEW CALC CODE LET'S GOOOOOOO

# ARITHMETIC

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "ERROR; CANNOT DIVIDE BY 0"
    return x / y

# EXPONENTIAL

import cmath

def sqrt(x):
    return cmath.sqrt(x)

def square(x):
    return x * x

def cube(x):
    return x * x * x

def power(x, y):
    return x ** y

# SELECTION

print("TYPE SELECTION")
print("1. ARITHMETIC")
print("2. EXPONENTIAL")
print("3. CALCULUS (WIP)")

while True:
    choice = input("\n" "CHOICE 1, 2, 3: ")
    if choice in ('1'):
        try:
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Divsion")

            choice = input("\n" "CHOICE 1, 2, 3, 4: ")
            if choice in ('1','2','3','4'):
                try:
                    num1 = int(input("\n" "ENTER FIRST NUMBER: "))
                    num2 = int(input("ENTER SECOND NUMBER: "))
                except ValueError:
                    print ("\n" "SYNTAX ERROR; TRY NUMBERS NEXT TIME")
                    continue

                if choice == '1':
                    print(f"{num1} + {num2} = {add(num1, num2)}")
                    print("\n" "Your answer is: ")
                    print(float(add(num1, num2)), "\n")
                elif choice == '2':
                    print(f"{num1} - {num2} = {subtract(num1, num2)}")
                    print("\n" "Your answer is: ")
                    print(float(subtract(num1, num2)), "\n")
                elif choice == '3':
                    print(f"{num1} * {num2} = {multiply(num1, num2)}")
                    print("\n" "Your answer is: ")
                    print(float(multiply(num1, num2)), "\n")
                elif choice == '4':
                    print(f"{num1} / {num2} = {divide(num1, num2)}")
                    print("\n" "Your answer is: ")
                    print(float(divide(num1, num2)), "\n")
            else:
                print("\n" "CHOICE ERROR; PICK ONE OF FOUR")
                continue

        except ValueError:
            print ("\n" "CHOICE ERROR")
            continue

    if choice in ('2'):
        try:
            print("5. Square Root")
            print("6. Square")
            print ("7. Cube")
            print ("8. Power")

            choice = input("\n" "CHOICE 5, 6, 7, 8: ")
            if choice in ('5', '6', '7', '8'):
                try:
                    num1 = int(input("\n" "ENTER NUMBER: "))
                    num2 = int(input("ENTER SECOND NUMBER (IF NEEDED): "))
                except ValueError:
                    print ("\n" "SYNTAX ERROR; TRY NUMBERS NEXT TIME")
                    continue

                if choice == '5':
                    print(f"√{num1} = {sqrt(num1)}")
                elif choice == '6':
                    print(f"{num1}² = {square(num1)}")
                elif choice == '7':
                    print(f"{num1}³ = {cube(num1)}")
                elif choice == '8':
                    print(f"{num1}^{num2} = {power(num1, num2)}")
            else:
                print("\n" "CHOICE ERROR; PICK ONE OF FOUR")

        except ValueError:
            print ("\n" "CHOICE ERROR")
            continue

    another_calculation = input("\n" "TRY AGAIN? (yes/no): ")
    if another_calculation.lower() != 'yes':
        break