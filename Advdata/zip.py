##Zip():-

# a = ["bicycle", "car", "bus"]
# b = [2,3,4]
# c = ["pedals", "gas", "petrol"]
# # for i in zip(a,b,c):
# #     print(i)
# z = zip(a,b,c)
# print(list(z))


##All():-

# lst = [True, True, False]
# res = all(lst)
# print(res)


##Any():-

# lst = [0==1, 1==3, 2==2]
# res = any(lst)
# print(res)


##String:-

# a = '''Thala 
#         for
#         a 
#         reason'''
# a = 'Skyllx for a "Person"'
# print(a)

# a = 'hello'
# b = 'world'
# print(id(a[2]))
# print(id(a[3]))
# print(id(b[3]))




##Formatting a String:-

# S1 = "Skyllx"
# S2 = "For"
# S3 = "Tech"
# # S4 = "{} {} {}".format(S1,S2,S3)
# # S4 = "{1} {2} {0}".format(S1, S2, S3)
# S4 = "{name} {verb} {domain}".format(S1,S2,S3)
# print(S4)


##Different type of  formatting option:-

# a = 45
# b = 16
# print("a={:b} b={:b}".format(a,b))# converts the number into binary
# y = 231.1234567 
# print("{:e}".format(y)) # used to move the decimal to get one digit before the decimal
# Pi = 3.14537346478
# print("{:2f}".format(Pi))# used to print the remaing 6 digitas after the decimal
# x = 0.25
# print("{:%}".format(x))# change the number to percentage by multiplying it by 100 and adding % to it be showing the 6 digits after the decimal


## % Specifies:-

# a = 10.25
# print("%d"% a)
# b = 10
# print("%f" % b)
# A = 45
# print("%x" % A)
# B = 20
# print("%s" % B)

# a = "Hello world, Skyllx for Tech"
# # print(a.lower())
# # print(a.upper())
# # print(a.title())
# # print(a.capitalize())
# # print(a.swapcase()) #change the upper case the lower case and vice versa
# # print(a.index(''))
# table= a.maketrans("aeiou","12345")
# print(table)
# print(a.translate(table))


##Question:- a = "skyllx for tech" access each and every element of the string and the output should be like in vertical order usin for loop
# a = "skyllx for tech" 
# # for ch in a:
# #     print(ch)
# print(a.split(","))


##Question:- S = 'Hello World' the output should be ['H','e'] and soo on
# S = 'Hello World'
# result = list(S)
# print(result)
# print(S.startswith('H'))


##Question:- S1 = "skyllx" S2 = "tech" compare both if same then output is string vaules are equal if not then string value is not equal, if id is same then print id is same for both S1 and s2
S1 = "skyllx"
S2 = "SKYLLX"
if S1 == S2:
    print("string values are equal")
else:
    print("string value is not equal")
if id(S1) == id(S2):
    print("id is same for both S1 and S2")
else:
    print("id is not same for both S1 and S2")
