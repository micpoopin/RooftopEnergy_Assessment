#Get user input
num = input("Enter a number: ")

#Change input to integer datatype
num = int(num)

#Check if number is even
def is_even(a):
    if num % 2 == 0:
        return True
    else:
        return False
    
print(is_even(num))