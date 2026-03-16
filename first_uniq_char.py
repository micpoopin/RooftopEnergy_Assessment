#Get user input string
inputString = input("Enter a string: ")

#Initiate an empty string
myString = ""

#Loop through each character in the input string

def get_char_count(a):
    counter = 0

    for char in inputString:
        if char == a:
            counter += 1
    
    return counter

for char in inputString:
    if get_char_count(char) == 1: #Only append non-duplicate character in a string
        myString += char

print(f"First non-repeating character in {inputString} is {myString[0]}")