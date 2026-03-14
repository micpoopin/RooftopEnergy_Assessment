#Get user input
myString = input("Enter any text: ")

def reverse_string(in_string):
    reversed_String = "" #create empty string

    #Loop inversely
    for i in range(len(myString) - 1, -1, -1):
        reversed_String += myString[i] #Append each character

    return reversed_String

print(reverse_string(myString)) 