# print('Enter a Number')
# A = int(input())
# print('Enter another Number')
# B = int(input())
# C = A + B
# print(C)


##Question-1:- Write a lines of code taking input from the console and print to the monitor.

# name = input("Enter your name: ")
# print("Hello,", name)


##Question-2:- Write a program that takes a input from the console as int and check Even or Odd and print to the monitor

# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print(num, "is an Even number.")
# else:
#     print(num, "is an Odd number.")


##Question-3:- Take a character from console chech it is consonet or vowel and print to the monitor

# char = input("Enter a character: ").lower()
# if char in 'aeiou':
#     print(char, "is a Vowel.")
# else:
#     print(char, "is a Consonant.") 


##Question-4:- Input age check it is eligible for voting or not and print to the monitor

# age = int(input("Enter your age: "))
# if age >= 18:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote")


##Question-5:- check whether a year is leap year or not and print to the monito

# year = int(input("Enter a year: "))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(year, "is a Leap Year.")
# else:
#     print(year, "is not a Leap Year.")


##Question-6:- check whether a number is divisible by 3 or 7 and print to the monitor

# num  = int(input("Enter a number: ")) 
# if num % 3 == 0 and num % 7 == 0:
#     print(num, "is divisible by both 3 and 7.")
# elif num % 3 == 0:
#     print(num, "is divisible by 3.")
# elif num % 7 == 0:
#     print(num, "is divisible by 7.")
# else:
#     print(num, "is not divisible by 3 or 7.")



## Qustion-7:- print only even numbers from a list using def keyword

# Lst = [1,2,3,4,5,6,7,8,9,10]
# evn_lst = []
# def fltr_arry(lst):
#     for num in lst:
#         if num % 2 == 0:
#             evn_lst.append(num)
# fltr_arry(Lst)
# print(evn_lst)


##Using Lambda Function for the same question:-

# lst = [1,2,3,4,5,6,7,8,9,10]
# even_lst = list(filter(lambda x: x % 2 == 0, lst))
# print(even_lst)


## Reference type assingment in list

# a = 10
# print(a)
# print(id(a))
# b= a
# print(b)
# print(id(b))



## Assessing each element of list using for loop.

# a = [[1,2],[3,4],[5,6]]
# for i in a:
#     for j in i:
#         print(j)


## Assessing each element of list along with there index using for loop.

# a = [1,2,3,4,5]
# for i,j in enumerate(a):
#     print("Index:", i, "Value:", j)




## Hashing Practise:-
# S = {1,2,3,4,5,6}
# S1 = {1,2,3}
# print(S.issuperset(S1)) 
# print(S1.issubset(S))


# S = {1,2,3,4,5,6}
# S1 = {10,11,12}
# print(S.isdisjoint(S1))# should not have any matching element

##Question:- arr = [10,20,30,40,50,60,70,80,90,100] output should be  only 10,40,80,100    

# import numpy as np
# arr = np.array([10,20,30,40,50,60,70,80,90,100])
# lst = [0,3,7,9]  
# arr1 = np.array([0,3,7,9])
# print(arr[arr1])
# print(arr[lst])
# arr = np.arange(1,19).reshape(2,3,3)
# print(arr)
# print(arr[[0,1,1,1],[0,1,0,1],[1,0,1,2]])


##Question:- arr = [1,2,3,4,5] output should be 1:-[1   8  27 
#                                         64 125  0]

# import numpy as np
# arr = np.array([1,2,3,4,5])
# matrix = np.append(arr**3, 0).reshape(2,3)
# print("[", end="")
# for i, row in enumerate(matrix):
#     if i == 0:
#         print(*row)
#     else:
#         print(*row, end="")
# print("]")


##Question:- arr1 = ([['A' 'B' 'C',  arr2 = ([['G' 'H' 'I',   the output should be in 2d and 3d array  
#           'D' 'E' 'F']])          'J' 'K' 'L']])  
#2-D:-                         
# import numpy as np
# arr1 = np.array([['A','B','C'],
#                  ['D','E','F']])
# arr2 = np.array([['G','H','I'],
#                  ['J','K','L']])
# result = np.vstack((arr1, arr2))
# print(result)

# ##3-D:-
# import numpy as np
# arr1 = np.array([['A','B','C'],
#                  ['D','E','F']])
# arr2 = np.array([['G','H','I'],
#                  ['J','K','L']])
# arr3d = np.stack((arr1, arr2), axis=0)
# print(arr3d)


## Question:- arr1=([[1 2  3  4,   arr2 =([[13 14 15 16],  output should be in arr(4,3,2) form,
#                    5 6  7  8,             17 18 19 20],
#                    9 10 11 12]])          21 22 23 24]])
import numpy as np
# arr1 = np.array([[1,2,3,4],
#                  [5,6,7,8],
#                  [9,10,11,12]])
# arr2 = np.array([[13,14,15,16],
#                  [17,18,19,20],
#                  [21,22,23,24]])
# arr3d = np.dstack((arr1, arr2))
# result = arr3d.transpose(1,0,2)
# print(result)
# print(result.shape)

# a = np.arange(1,25).reshape(2,3,4)
# b = np.transpose(a, (1,0,2))
# print(b.shape)
# c = np.swapaxes(a,2,0)
# print(c.shape)


###
# a = np.arange(2)
# b = np.resize(a,(2,2))
# c = np.bool_(b)
# print(c)


###
# import numpy as np
# arr = np.full((2,3),fill_value=4)
# print(arr)
# for i in arr.flat:
#     print(2)


### print(np.strings.multiply(c,0)) (Extra trick that can be used)
# a = np.arange(1,7).reshape(2,3)
# b = np.array(['one','two','three'])
# c = np.vstack((a,b))
# c.fill("")
# print(c)


### arr = [  [ 1     2      3],
#           ['one' 'two' 'three']] output should be [1'one'  2'two'  3'three']
# import numpy as np
# a = np.array([[1, 2, 3],['one', 'two', 'three']])
# print(a)
# print(a.flatten(order='F'))


