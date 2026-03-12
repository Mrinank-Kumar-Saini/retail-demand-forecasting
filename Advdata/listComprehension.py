##Question: write line of code to do cube of each element of list = [1,2,3,4,5] using for loop

# lst = [1,2,3,4,5]
# cube_lst = []
# for i  in lst:
#     cube_lst.append(i**3)
# print(cube_lst)


##Question: write a line of code to find the even numbers from the lst = 1,2,3,4,5,6,7,8,9,10 using frist for loop and  then list comprehension

# lst = [1,2,3,4,5,6,7,8,9,10]
# # Using for loop
# even_lst = []
# for i in lst:
#     if i % 2 == 0:
#         even_lst.append(i)
# print(even_lst)
# # Using list comprehension
# even_lst_comp = [i for i in lst if i % 2 == 0]
# print(even_lst_comp)


##Question: write a line of code to return single string from lst = [1,2,'a','b','skyllx] and output should be 'a' , 'b'.using for loop and list comprehension

# #List Comprehension:
# lst = [1,2,'a','b','skyllx']
# string_lst = [i for i in lst if isinstance(i, str) and len(i) == 1]
# print(string_lst)
# #For Loop:
# string_lst = []
# for i in lst:
#     if isinstance(i, str) and len(i) == 1:
#         string_lst.append(i)
# print(string_lst)        


##Question: write a line of code for lst a = [1,2,3,4,5,6,7,8,9,10] to change the power to 2 if number is even and power to 3 if number is odd using for loop and list comprehension.

# a = [1,2,3,4,5,6,7,8,9,10]
# # Using for loop
# power_lst = []
# for i in a:
#     if i % 2 == 0:
#         power_lst.append(i**2)
#     else:
#         power_lst.append(i**3)
# print(power_lst)
# # Using list comprehension
# power_lst_comp = [i**2 if i % 2 == 0 else i**3 for i in a]
# print(power_lst_comp)


##Question: write a line of cofe to change each odd element of list a = [1,2,3,4,5,6,7,8,9,10] to '*' and each even element to remain same using for loop and list comprehension.

# lst = [1,2,3,4,5,6,7,8,9,10]
# # Using for loop
# modified_lst = []
# for i in lst:
#     if i % 2 == 0:
#         modified_lst.append(i)
#     else:
#         modified_lst.append('*')
# print(modified_lst)
# # Using list comprehension
# modified_lst_comp = [i if i % 2 == 0 else '*' for i in lst]
# print(modified_lst_comp)


                                                           ## List Comparision:
# a = [10,20,30,40,50]
# b = [10,20,30,40,50]
# print(a == b) 
# print(a is b) 
# print([] == [])


                                                           ##Reverse a list:

# lst = [1,2,3,4,5,6,7,8,9,10]
# # Using slicing
# rev = lst[::-1]
# print(rev) 



                                                           ##Sorting List in ascending and descending order using for loop:

# lst = [10,40,20,70,30,80,50,100]
# # Using for loop to sort in ascending order
# for i in range(len(lst)):
#     for j in range(i+1, len(lst)):
#         if lst[i] > lst[j]:
#             lst[i], lst[j] = lst[j], lst[i]
# print("Ascending order:", lst)
# # Using for loop to sort in descending order
# for i in range(len(lst)):
#     for j in range(i+1, len(lst)):
#         if lst[i] < lst[j]:
#             lst[i], lst[j] = lst[j], lst[i]
# print("Descending order:", lst)


                                                           ## Membership checking in list:

# lst = [1,2,3,4,5,6,7,8,9,10]
# print(8 in lst)
# print(11 in lst)


