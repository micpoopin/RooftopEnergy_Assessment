#Get two number
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

#Check weather input is number
try:    
    num1 = int(num1)
    num2 = int(num2)
except:
    print("Invalid input!")
else:
    def calculate_largest_num(a, b):
        return (a + b + abs(a - b)) // 2 #used floor division (//) to get integer instead of float

    print(calculate_largest_num(num1, num2))