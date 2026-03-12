                                ##User Defined Function:-


# #No input & no output:
# def add():
#     a = 10
#     b = 20
#     c = a + b
#     print(c)
# add()


# #no input but output:-
# def add():
#     a = 10
#     b = 20
#     c = a + b
#     return c
# res = add()
# print(res)


# #input but no output:-
# def add(a,b):
#     c = a + b
#     print(c)
# x=10
# y=20
# add(x,y)    


# #Both input & output:-
# def add(a,b):
#     c = a + b
#     return c
# x=10
# y=20
# res = add(x,y)
# print(res)

                                     # # Power of Python:
# def calc(a,b):
#     c = a+b
#     d = a-b
#     e = a*b
#     f = a/b
#     return c,d,e,f
# res1, res2, res3, res4 = calc(10,5)
# print(res1,res2,res3,res4)



 
                                                        ##Lambda Function:-

# add=(lambda a,b: a+b)
# print(add(100, 234))
# print(add(124, 875))

                                                         ##Recursion Function:-

##Questione:- write a line of code to print factorial of a number.

# def fact(n):
#     if n == 0:
#         return 1
#     else:
#         return n * fact(n-1)
# num = int(input('Enter a number:'))
# res = fact(num)
# print('Factorial of', num, 'is', res)


##Question:- take 2 input from console 'Hello' and 'World' and output is 'Hello World' using 3 line of code.

# def concat(a,b):
#     return a + ' ' + b
# A = input('Enter the first string:')
# B = input('Enter the second string:')
# print(concat(A,B))

