#Get user input
num = input("Enter a number: ")

try:
    int(num)
except:
    print("Input must be a number!")
else:
    #Only positive integer
    if int(num) < 0:
        print("Number must be positive!")
    else:
        #Set a counter
        count = 0

        for digit in num:
            if digit == '3':
                count += 1

        print(f"Digit 3 appeared {count} times in {num}")