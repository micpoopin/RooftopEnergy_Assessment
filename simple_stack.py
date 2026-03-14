myStack = [1, 2, 3, 4, 5]

#Python pass muteable object (list) as reference in function

#Add new element at last
def push_stack(stack, a):
    stack.append(a)

#Remove last element
def pop_stack(stack):
    tempStack = stack.copy() #Create a copy of stack    
    stack.clear() #Empty the original stack

    #Loop element from head until second last and re-add into the stack
    for i in range(0, len(tempStack) - 1):
        stack.append(tempStack[i])    

    return tempStack[-1] #Return the last element we poped

#Get the last element
def peek_stack(stack):
    return stack[-1]


print(f"Original Stack: {myStack}")

push_stack(myStack, 10)
print(f"Push 10: {myStack}")

pop_stack(myStack)
print(f"Pop Stack: {myStack}")

print(f"Peep Stack: {peek_stack(myStack)}")