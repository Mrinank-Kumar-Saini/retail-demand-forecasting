##Create a tuple

# Tup = (10, 20, 30, 40, 50)
# Tup1 = (10, 20.5, 'skyllax', True, 40+5j)
# print(Tup)
# print(Tup1) 

## create a tuple and store 10 in it.Singleton Tuple

# tup = (10,)
# print(type(tup))


## create a tuple without paranthesis
# tup = 10, 20, 30, 40, 50
# tup1 = 10,
# print(tup)
# print(type(tup))
# print(tup1)
# print(type(tup1))


##Unpacking a tuple:
# tup = (10, 20, 30)
# tup1 = 10, 20, 30
# a,b,c = tup
# print(a)
# print(b)
# print(c)
# a,b,c = tup1
# print(a)
# print(b)
# print(c)



##tup = ((10,20), (30,40)) change it so that the output is 10 20 30 40 in vertical format only once.

# tup = ((10,20), (30,40))
# for i in tup:
#     for j in i:
#         print(j)

 ##Extra
# tup = 10,20,30,40
# # for i in range(5):
# for i in range(len(tup)):
#     print(tup[i])


##Perform concatenation of two tuples
a = 1,2,3
b = 4,5,6
c = a + b
print(c)
