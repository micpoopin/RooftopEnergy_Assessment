#Get user input
num = input("Enter a number: ")

#Change input to integer datatype
num = int(num)

#Check if number is even
if num % 2 == 0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is not an even number.")