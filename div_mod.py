num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

def floor_division(a, b):
    #Check for zero division
    if b == 0:
        print("Cant divide by 0")
        return
    
    #Initiate a quotient
    quotient = 0
    while a >= b:
        a -= b
        quotient += 1

    return quotient

def get_remainder(a, b):
    #Check for zero division
    if b == 0:
        print("Cant divide by 0")
        return
    
    while a >= b:
        a -= b

    return a

#Only allow valid inputs
try:
    num1 = int(num1)
    num2 = int(num2)
except:
    print("Invalid inputs!")
else:
    division_result = floor_division(num1, num2)
    remainder_result = get_remainder(num1, num2)
    
    print(f"Floor division: {division_result}")
    print(f"Remainder: {remainder_result}")