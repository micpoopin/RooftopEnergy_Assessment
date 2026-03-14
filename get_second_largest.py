myArray =  [3, 1, 4, 1, 5, 9, 7]

#Sort the array and change to set datatype becuase set doesnt allow duplicates
mySet = sorted(set(myArray))
secondLargestNum = mySet[0] #Set to the first element

if len(mySet) > 1:
    secondLargestNum = mySet[-2] #Set to the second last element only if array have more than 1 unique element

print(f"{secondLargestNum} is the second largest number in the array")