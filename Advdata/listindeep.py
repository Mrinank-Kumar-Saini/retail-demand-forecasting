# lst = [[1,2,3],(4,5,6),{7,8,9},{1:'a',2:'b'}] 
# print(lst[1][0])
# print(lst[1][1])
# print(lst[3].pop(1))


                                          ##List Slicing:

# lst = [1,2,3,4,5,6,7,8]
# print(lst[3:6])
# print(lst[:4])
# print(lst[3:])
# print(lst[1: :2])
# print(lst[ : ]) 


                                    ##Question: lst = [1,2,3,0,4]
                                    #1. insert 33 at index 3
                                    #2. add list to existing list=[5,6,7]
                                    #3. delete a portion of list from a = [1,2,3,4,5,6,7,8,9,10]              

# lst = [1,2,3,0,4]
# lst.insert(3,33)
# print("After insert:", lst)
# lst.extend([5,6,7])
# print("After extend:", lst)
# lst.remove(4)
# print("After remove:", lst)


                                    ##Question: lst = [10,20,30,40]
                                    ##1. remove last element from list
                                    ##2. remove 0 element from list

# lst = [10,20,30,40]
#lst.pop(2)
#print("After pop(2):", lst)
# lst.pop()
# print("After pop:", lst)
# lst.pop(0)
# print("After pop(0):", lst)


                                ##add a list inside another list at a specific index

# lst1 = [1,6,7,8,9]
# lst2 = [2,3,4,5]
# lst1[1:1] = lst2
# print(lst1)


                               ##Replication of list a = [1,2,3] 10 times
# lst =[1,2,3]
# # lst = lst * 10 
# for i in range(10):    #can use any of the method for this question
#     print(lst)


#Reference Type Assingment:

# lst = [1,2,3,4]
# print(id(lst))
# a = lst
# print(id(a))
# lst.remove(4)
# print(a)
# print(lst)
# print(id(a))
# print(id(lst))


                                        #Shallow Copy of List:

##Question: copy the lst = [1,2,3,4,5] with 2 approach and there id should come different.

lst = [1,2,3,4,5]
#Approach 1: TypeCasting or Copy Module
# lst1 = lst.copy()
lst1 = list(lst)
print("lst1:", lst1)
print("id of lst:", id(lst))
print("id of lst1:", id(lst1))
#Approach 2: List Slicing
lst2 = lst[:]
print("lst2:", lst2)
print("id of lst:", id(lst))
print("id of lst2:", id(lst2))
