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

# print( "2d indexing : ",ll[4][0])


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