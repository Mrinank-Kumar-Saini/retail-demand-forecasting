##create a dictionary and perform update, delete and add operations

# a = { 1:'M', 2:'B', 3:'C'}
# a[4] = 'S'
# a[2] = 'K'
# del a[3]
# print(a)


# D = {'Name':'M', 'Age': 20, 'City': 'Bangalore'}
# D['City'] = 'Mumbai'
# D = {1:[10,20],2:[30,40],3:[1,'a']}
# print(D)
# print(type(D))


##Adding elemnts in dictionary
# D = {1:'M', 2:'B', 3:'C'}
# D[4] = 'S'
# print(D)
# D.update({5:'K'})
# D.update([(6,'L')])
# D.update(one=1, two=2, three=3)
# print(D)
# print(type(D))


##Excessing the element in Dictionary
# D = {1:'a',2:'b',3:[10,20,30,40],4:'d'}
# print(D)
# lst = D[3]
# print(lst)
# lst.append(50)
# print(lst)
# print(D)
# print(D.get(4))
# print(D.pop(2)) 
# D.clear()
# print(D)


##Random Question:-
# D = {1:'a',2:'b',3:'c',4:'d'}
# for i in D.keys():
#     print(i)
# for i in D.values():
#     print(i)
# for i in D.items():
#     print(i)


##Question:- D1 = {1:'a',2:'b',3:'c'} D2 = {4:'d',5:'e'} merge both the dictionary and print the output
# D1 = {1:'a',2:'b',3:'c'}
# D2 = {4:'d',5:'e'}
# #Using update method:-
# D1.update(D2)
# print(D1)


##Question:- i want a dictionary where the key is a = [1,2,3,4,5] and then the dictionary should be like {1:1, 2:4, 3:9, 4:16, 5:25}.
# a = [1,2,3,4,5]
# D = {i:i**2 for i in a}
# print(D)


##Quesiton:- a = [1,2,3,4,5] change it to dictionary where ifthe element is odd then make the key as i**3 and the  value should be printed as cube but if the element if even then key should be i**2 and value should be square so the output should be {1:'cube', 4:'square', 27:'cube', 64:'square', 125:'cube'}.
a = [1,2,3,4,5]
D = { (i**3 if i%2!=0 else i**2):('cube' if i%2!=0 else 'square')for i in a }
print(D)
