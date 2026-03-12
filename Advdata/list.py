##Q-1 create a list with both homogeneous and heterogeneous data types

# a = [10, 20, 30, 40, 50]
# print(a)

# b = [10, 10.5, True, "Hello"]
# print(b)


##Q-2 create a list and perform append, remove, update and pop operations

a = [1, 2, 3, 4, 5]
print("Original List:", a)
a.append(6)
print("After Appending 6:", a)
a.remove(3)
print("After Removing 3:", a)
a[4] = 10 
print("After Updating index 4 to 10:", a)
a.pop(3)
print("After Popping index 3:", a)

##Q-3 using inbuild function of list implement a question and print list after it.
b = [5, 2, 9, 1, 5, 6]
print("Original List:", b)
b.sort()
print("Sorted List:", b)
b.reverse()
print("Reversed List:", b)