                                                             ## Hashing Function:-

# S = {1,2,3,4}
# S1 = {3,4,5,6}
# print(S.union(S1))  #Output- 1,2,3,4,5,6
# print(S.intersection(S1)) #Output- 3,4
# print(S1.difference(S))  #Output- 5,6
# print(S.symmetric_difference(S1)) #Output- 1,2,5,6
# S.add(5)
# S1.remove(5)
# print(S)
# print(S1)
# S2 = frozenset({1,2,3,4,5,6})
# print(S2)


##Question:- S = {1,2,3,4,5} use for loop and i**2 to get the output as just {1,4,9,16,25}
# S = {1,2,3,4,5}
# S1 = set()
# # for i in S:
# #     S1.add(i**2)
# # print(S1)
# # print(type(S1))
# S1 = {i**2 for i in S}
# print(S1)


##Question:- S = {1,2,3,4,5,6,7} if number is odd then i**3 and if number is even then i**2 and it should be in set
# S = {1,2,3,4,5,6,7}
# #Using Set Comprehension:-
# S1 = {i**3 if i%2!=0 else i**2 for i in S}
# print(S1)
# print(type(S1))
# #using for loop:-
# S1 = set()
# for i in S:
#     if i%2!=0:
#         S1.add(i**3)
#     else:
#         S1.add(i**2)
# print(S1)        


##Question:- S = {1,2,3,4,5,6,7} if number is odd then # and if number is even then print the number and it should be in set using for loop and set comprehension both.
# S = {1,2,3,4,5,6,7}
# #Using Set Comprehension:-
# S1 = {'#' if i%2!=0 else i for i in S}
# print(S1)
# print(type(S1))
# #using for loop:-
# S1 = set()
# for i in S:
#     if i%2!=0:
#         S1.add('#')
#     else: 
#         S1.add(i)
# print(S1)        


##Question:- S = {1,2,3,4,5,6} and S1 = {3,4,5,6,7,8,9 the common elements in both set should get i**2 and use this using for loop and set comprehension both.
S = {1,2,3,4,5,6}
S1 = {3,4,5,7,8,9}
#Using Set Comprehension:-
S2 = {i**2 for i in S if i in S1}
print(S2)
print(type(S2))
#using for loop:-
S2 = set()
for i in S:
    if i in S1:
        S2.add(i**2)
print(S2)        