# **Rooftop Energy Tech Technical Assessment**  
`Position:` *Software Engineering Intern*

## How to run the python scripts?

- Using Command Line
    - Open "PowerShell" or "Command Prompt".
	- Change the directory to the folder.
    ```
    Example:
    cd "C:\User\Desktop\RooftopEnergy_Assessment"
    ```
    - Run a python script.
    ```
    Example:
    python hello.py
    ```

or

- Using IDE
    - Open the project folder in your IDE.
    - Open the Python script.
    - Click the Run button or use the run shortcut.
    - The script will execute and the output will appear in the terminal panel.

## Thought Process
1. hello.py
> Only display a text using print()

2. is_even.py
>`Chosen Method`  
Even number can be determined if the remainder is 0 from division by 2 (a % 2 == 0). I chose this method because it is simpler.  
`Alternative Method`  
Make a while loop, subtract the dividend with 2 until the dividend is less than 2. I the dividend is equal to 0 then, the number is divisble by 2.`

3. greater_of_two.py
>`Chosen method: (a * (a >= b)) + ( b * (b > a))`  
In python, TRUE as 1 and FALSE as 0. For example (10 > 1) will return 1. With this, I can find the largest value between two integers. The first condition need to be `a >= b` instead of `a > b` is, if both a and b are same, the result will be 0. I choose this method because it is easier to understand for me and others.  
`Alternative method: b + (a - b) * (a > b)`  
If b is smaller than a, b will be added with the difference `(a - b)` since `(a > b)` will return 1 and vice versa.

4. count_digit.py
> In python, input() will return a string (eg. "3131"). String contains sequence of characters. To find how many '3' in an integer, I initialize a count and loop through the integer. For every iteration, compare the current digit with 3 and increase the count if satisifed.

5. string_rev.py
>Without using any built-in functions, I need to refer each character starting from the end to the start. This can be done using for loop. I created an empty string, loop through the target string from end to start and append each character into the empty string.

6. get_second_largest.py
> Before getting the second largest number, I need to handle the edge cases. For duplicates, I change the datatype from list to set. In python, a set cannot contains duplicates elements hence, it will drop duplicates after conversion. After that, I sort the set in ascending order using sorted() function. For array with less than 2 unique values, I use if-else. If the array size if more than 2, return the second last element [-2] as second largest number. Else, I return the first element [0] as the second largest number since the array only have one element. 

7. fizzbuzz.py
>`Chosen Method: if-else`  
I use if-else instead of match-case because it is simpler to understand. To print number for 1 to 100, I use for loop. Next, to print "Fizz" if number divisible by 3, "Buzz" divisible by 5, and "FizzBuzz" divsible by both, I need to create 3 conditional statements. To determine wether a number (a) is divisible by number (b), the remainder of the division need to be zero. This can be done using modulus operator %, (a % b == 0). In the if-else, the first condition should be, if the number is divisble by 3 and 5, because If we put it at last, I will be skipped.  
`Alternative methods: match-case`

8. div_mod.py
> Floor division (//), division that return an integer instead of float. Without using / and other built-in functions to get the quotient (result), I define the quotient first as 0, create a while loop that keep substracting the dividend with divisor until divisor is more than dividend. Each substraction will incrase the quotient by 1.  
For the remainder, I use the same method as floor division, using while-loop, substract the dividend with divisor until divisor > dividend and return the remaining dividend. One important thing is to check if the divisor is not 0 because of zero-division is not applicable.

9. first_uniq_char.py
>To start, I need to remove repeating character in a string. First, I define a function that calculate how many time a certain character appear in the string. Next, to get non-repeating character only, I make an empty string, loop through the target string, make a condition if the number of appearances in the target string is 1 (using the function I define earlier), then append to the empty string. Leaving with a string of non-repeating characters, I return the first char [0] as the first non-repaeating character.

10. simple_stack.py
>Beforehand, I understand that STACK is FIRST-IN, LAST-OUT.  
For PUSH, amend an element to the last position. This can be done easily by using amend(element) in python.  
For POP, I need to get the last element and remove it from the array. To remove it, I create a clone of the original array and clear the original. Loop through the clone and amend each element one by one to the original until the second last element. After that, I return the last element from the clone array.  
For PEEK, which is showing the last element, this can be simply done by return the last element in the array [-1].
