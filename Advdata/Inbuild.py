

                                      #Map Function:-

# lst=[1,2,3,4,5,6,7,8,9,10]
# res =list(map(lambda i: i**2, lst))
# print(res)


                                      #Reduce Function:-

# lst = [1,2,3,4,5,6,7,8]
# def reduce_lst(Lst):
#     Sum = 0
#     for i in Lst:
#         Sum = Sum + i
#     return Sum
# res = reduce_lst(lst)
# print(res)
    

#Using Lambda for the same question:-
# from functools import reduce
# lst = [1,2,3,4,5,6,7,8]
# res = reduce(lambda x,y: x+y, lst)
# print(res)


# from functools import reduce
# lst = [1,2,3,4,5,6,7,8]
# res = reduce(lambda x,y: x*y, lst)
# print(res)



                                      #Practise Function:-

# def fun(n):
#     return lambda x: x*n
# res = fun(10)
# print(res(5))


##Question:- write a function which takes input from user in integer and print its table using lambda function.

# def table(num):
#     for i in range(1,11):
#         print(num,'x',i,'=',num*i)
# n = int(input('Enter a number:'))
# table(n)


