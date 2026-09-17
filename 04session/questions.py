# # accessing items from list
# # indexing - positige inderxing and negative indexing
# l = [2,3,4,5,6]
# print(l[0])
# print(l[4])

# # negative indexing
# print(l[-1])   # 6
# print(l[-5])   # 2


# # indexing in 2D list (works both positive and negative)
# ll = [4,6,3,6,[5,2,6]]

# print( "2d indexing : ",ll[4][0])/


# slicing in list
# nt = [2,3,4,5,6]
# print(nt[0:5:2])  # the last one is jump/step

# #negative slicing -
# print("negative index slicing - ", nt[-1:-4: -1]) # here we are moving from backword to frontword -->
# print("negative index slicing - ", nt[-4:-1:])    # here we are moving from frontword to backword  --> so step is already +1 (positive)


# # reverse a list
# print(nt[::-1])   #[6, 5, 4, 3, 2]





# add item in list 1) append 2) insert  3) extend

# L = [1,2,3,4,5]
# #append
# L.append(5)
# L.append([4,5,6])       # this list will be append as one element of existing list
# print('append : ', L )
# #extend
# L.extend([4,5,6])  
# print("list after extend : ", L)
# #insert 
# L.insert(2, 100)
# print("list after insert : ", L)



# # edit items in list
# L = [1,2,3,4]
# # list are mutable so we can edit any item 
# # editing with indexing
# L[0] = 200
# print(L)

# # we can edit using slicing as well
# L[1:3] = [400, 600]
# print(L)


# deletion in list
# this deletation is partial not exactly deleting from the memory level, we will cover this ahead in this course
# del
L = [1,3,4,5]
# del(L[0])
# print(L)
#  #or
# # del(L)
# #delte with slicing
# del(L[1:3])
# print(L)

#remove - remove item by telling value 
# L.remove(4)
# print(L)

#pop 1) delete from particualr index   2) delete from last
# L.pop(0)
# # print(L)

# L.pop()
# print(L)

# # clear    - does not delete but  clear the complete list
# print("before clear : ", L)
# L.clear()
# print("after clear",L)


#Operation in list
### min(), max(), count() , len, sorted

### index, 
# 
# reverse, sort  - permanant change ( change the original list)
# copy 



# list comprehension - a powerful way to create list in python
# create a list and store 1 to 10 in that
# loop way
# L = []
# for i in range(1,11) : 
#     L.append(i)

# print(L)

# # with the help of comprehension
# l = [i for i in range(1,11)]              # single line code 
# print(l)

# # example 02
# scaler multiplication to a vactor 
# 3d vactor and cords are [2,3,4]
# v = [2,3,4]
# s = -3

# print([s*i for i in v])

# l = [3,4,5,6,7]
# Newl = [i*i for i in l ] 
# # [ 'expression' for 'item' in 'iterables' if 'condition' == true]
# print(Newl)


# print all the numebr divisible by 5 between 1 to 50
# l = [i for i in range(1,50) if i%5 == 0]
# print(l)

# find languages which starts from letter 'p' 
# languages = ['java', 'c++', 'python', 'c', 'php', 'javascript', 'rust']
# print([lng for lng in languages if lng.startswith('p') ])


# add new list from ny_fruits and items if the  the fruit exist in basket and also starts with 'a'
# useing the nested if here
# basket = ['apple', 'banana', 'cherry', 'guava','aaod']
# my_fruits = ['apple', 'kiwi', 'grapes', 'banana']
# l = [f for f in basket if f in basket if f.startswith('a') ]
# print(l)


# nested list comprehension
#printing a 2d list
# print([ [i*j for i in range(1,4)] for j in range(1,4)])

## this gives us flexibility to create even 4d or 5d list or tensors (which we will learn in ML later)


# cartesian products - list comprehension on 2 list together
# means first element of L1 will multiply with first ele of L2, then second ele of L2 .. so on

# L1=[1,2,3,4]
# L2=[4,5,6,7]
# print([i*j for i in L1 for j in L2])



# 2 way to traverse a list



## zip function 

## add items of two lists indexwise
L1 = [1,2,3,4]
L2 = [-1,-2,-3,-4]

# print(list((zip(L1, L2))))     - we will do the same with list comprehension
print([ i+j for i,j in zip(L1,L2)])

