#Get user input string
inputString = input("Enter a string: ")

#Initiate an empty string
myString = ""

#Loop through each character in the input string
for char in inputString:
    if not char in myString: #Only append character that no in the empty string
        myString += char


print(f"First non-repeating character in {inputString} is {myString[0]}")