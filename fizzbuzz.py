for i in range(1, 101): #Iterates number from 1 to 100
    # Using modulus which return the remainder
    # Returning 0 means number is divisible by the number

    if i % 3 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)