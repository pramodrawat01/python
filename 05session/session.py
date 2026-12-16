# tuple set and dictionary
# list - mutable - 
# tuple - immutable / indexing (same as list but element can not be mutateb)
# ------------ 01   -creation of tuple
# tpl = ()
# print(type(tpl))
# print(tpl)
# print(id(tpl))

# ## type of tpl is : <class 'tuple'>

# tpl = (1,2,3,4,5)
# print(tpl)
# print(id(tpl))
# int = 23
# print(type(int))
## both tpl have different memory address means datatypes can be reassigned (not overwrite or overloading) in python

# ttpl = tuple('adgf')
# print(type(ttpl))
# tttpl = ('helo',)              # without comma its type is str
# print(type(tttpl))



# -------------accessing item  --- by indexing 
# tpl = (2,5,3,5,8,6,3,6)
# print(tpl[4])
# tpl[4] = 9                   ## we can not edit the existing tupple as it is immutable 
#                it throws the error : 'tuple' object does not support item assignment

# slicing is also possible in tuple
# tpl1 =(3,1,4,5,6,6,7)
# print(tpl1[1:4])


# -------------editing items
# as it is immutable 

# -------------adding items
# -------------delete items 
# no add edit and delete items in tuple object because of immutability

# -------------operations on tuple 
# add and multiply
# tpl = (4,2,5,56,66)
# tpl2 = (6,6,6,5,6)
# print(tpl + tpl)
# print(tpl *4)


# # membership operator
# print(4 not in tpl)

# # iteration 
# for i in range(0, len(tpl)) : 
#     print(tpl[i], ":", i)

# -------------functions in tuple 
# len / min / max / sorted 
# tpl = (4,25,6,6,6,2)
# print(min(tpl))
# print(max(tpl))
# print(sorted(tpl, reverse=True))         # reverse gives decending order

# # count - counts the frequency of any element
# print(tpl.count(6))         # frequency of 6 in tpl

# # index - find the index
# print(tpl.index(2))         # finds the index of given element

# # we have tuple unpacking
# (a,b,c) = (359,4,5)
# print(a)

# # similer to rest operator in javascript
# (a,b,*rest) = (1,2,3,5,6)
# print(a,b, rest)


#//------------------------------------------------------------------------------------------------------------------

# set - set are mutable and unordered data type in python but set items's can't be mutable, they should be unique and immutable
# set items - no duplicate / all items unique , immutable 
# set1 = {1,2,3,(4,5,6), "string"}
#
#  order of printing a set will be decided by a hashing algorithem itself  
# set1 = {1,2,2,3,(4,5,6), "string"}   # but it can not have list as an set item 
# print(set1)     # output - {1, 2, 3, 'string', (4, 5, 6)}


# # access set item
# # add item in set-    no indexing so not access item or add in particular index but can add at last and randomelly
# set1.add(445)
# # add multipal items at once
# set1.update([9, 67,45])
# print(set1)


# # delete and edit item-
# # del(set1)
# set1.pop()
# # discard and remote
# set1.discard(4454)         # DOESN'T THROW ERROR IF ITEMS DOESN'T FOUND
# set1.remove(445)              # THROW ERROR IF ITEMS DOESN'T FOUND
# print(set1)


# operations on set
# set1 = {1,2,3,4,5,6,7,}
# set2 = {9,8,7,6,5,4,3}
# print("set1 - ", set1)
# print('set2 - ', set2)
# print()

# union       |        --- only store the unique elements
# unionSet = (set1 | set2)
# print("union - ", unionSet)

# # intersection            &      --- only store the common elements
# intersectionSet = (set1 & set2)
# print( "intersection - ",intersectionSet)

# # difference        -            --- items of first set which are not present and second set and vica-verse
# differenceSet = (set1 - set2)
# print("difference - ", differenceSet)

# # symetric difference       ^         --- all items other then common
# symetricSet = (set1 ^ set2)
# print("symetric - ", symetricSet)

# # membership and loops 
# print( 4 in set1)
# print( 96 not in set2)

# # loop
# for i in set1 : 
#     print(i)





# #              FUNCTIONS  IN  SET  -    len, min, max, sum, shorted
# print('length of set1 : ', len( set1))
# print('sum of set1 : ', sum(set1))
# ## and other also works same

# # union/update  ( same as '|' operator) - both are same either ues | or use the function 
# print("union via union functions : " ,set1.union(set2))
# # both works same but update modifies the first set itself, so it return None
# # print("union via update functions : " ,set1.update(set2))
# # print(set1)

# # intersection/intersection-update
# print("intersection function : ",set1.intersection(set2))

# # print("intersection_update function : ", set1.intersection_update(set2))
# # print("intersection_update result ",set1)


# # difference / difference_update
# print(set1.difference(set2))
# # set1.difference_update(set2)
# # print("difference_update : ",set1)

# # symetric_difference/ symetric_difference_update
# print(set1.symmetric_difference(set2))
# set1.symmetric_difference_update(set2)
# print("set1 after symmetric_difference_update : ",set1)
# print(set1 & set2)


# isdisjoint - does both sets have nothing common / issubset - is this the subset of that one/ issuperset
# print(set1.isdisjoint(set2))
# print(set1.issubset(set2))
# print(set1.issuperset(set2))



# copy() - creates a shallow copy - addresses will be different for both set
# set3 = set1.copy()
# print("address of set1 : ",id(set1))
# print('address of set3 : ', id(set3))
# print("set3 - " ,set3)


# frozenset - immutable version of set
# when to use - if required no flexibility then u can use frozenset 
# fs = frozenset([5,3,6,6,5])
# fs = frozenset((97,6,8,0))
# print("frozenset : ", fs)

# # 2D frozenset
# twoDfs = frozenset([2,3,4,5,frozenset([67,9])])
# print("2D frozen set : ",twoDfs)



# set comprihension
# square of each element between 1 to 10
# print({ i*i for i in range(1,11)})


# # functions in set - add('add one item '), update('add multipal item at once')
# set1.add(34)
# set1.update([20,42,53,34])
# print(set1)

# feset = frozenset([4,3,5,6])
# print(feset)




#//------------------------------------------------------------------------------------DICTIONARY----------------------------------------------

# dictionary -  mutable ,  ordered(after python 3.7 +++) , key-value pairs, key-immutable & unique , known as 'assosiative array' in other language, 

# creation of dictionary
# # empty dictionary
# dist = {}               
# print(type(dist))

# 1D dictionary also Homogeneous 
# dist1 = {
#     'key1' : 'value1',
#     'key2' : 'value2',
# }
# # Hetrogeneous dictionary
# hetroDist = {
#     'key1' : 'value1',
#     34 : 45,
#     (4,3,5) : [5,4,5],
#     True : 'boolean'
# }

# # 2D dictionary - this also could be homogeneous / hetrogeneous
# dist2D = {
#     'key1' : 'value1',
#     'key2' : {
#         'subkey1' : 'val',
#         23 : 'alksdjf'
#     }
# }

# # dictionary creation with help of 'dist()' function
# newDist = dict([('key', 'value'), (23 , 23), (True , 'true')])
# print(newDist)
# print('2d dictionary : ', dist2D)

# ## Accessing items from dictionary
# # using [] notation  - 
# print(newDist[True])
# # using .get() function
# print(newDist.get(23))
# # access from 2D dictionary
# print("value from 2d dictionary : ",dist2D['key2']['subkey1'])



# # adding a new key-value pair
# newDist['newkey'] = 'new value'
# print(newDist)


# remove a key -value pair  //// .pop('key')       .popitem() -> remove last key-value pair        del('name of dict') -> delete whole dictionary
#                                                   del my_dict(['key']) -> remove a particular key-value             clear('name of dict') -> empty the dictionary
# newDist.pop('newkey')
# newDist.popitem()
# # del(newDist)
# del newDist['key']

# newDist.clear()
# print(newDist)



# edit a key -value pair
# newDist['key'] = 'updated value'
# print(newDist)





    # DICTIONARY OPERATIONS--------------------------------------------
# membership and iteration 
# print(True in newDist)

# iteration 
# for i in newDist :
#     print(i, ":", newDist[i])      # access values using - newDist[i]



     # FUNCTIONS IN DICTIONARY--------------------------------------------
# print('FUNCTIONS IN DICTIONARY : ')
# print(len(newDist))
# # sorted will only work in same data type 
# print(sorted(dist1))
# # min and max will also work in same way ( same data type )
# print(min(dist1))
# print(max(dist2D))

# # items(), keys(), and values() -:
# print(newDist.items())      # output - list of tuples of key-value pairs
# print(newDist.keys())       # output - list of keys
# print(newDist.values())         # output - list of values

# # update - given dictionary ko new dictionary se update kr skte hai
# d1 = {1 : 2, 3 : 4, 5 : 6}
# d2 = {5 : 7, 8:9}
# print(id(d2))
# d1.update(d2)          # it updates the first dictionary(d1) / same as happens in set.update(set2)   ( union / update - both are mostly same in set)
# print(d2)


#             DICITIONARY COMPRIHENSION ------------------------------
# { key : value for vars in iterable }
# list of 10 numebr and their squars

# distcompri = { (i, i*i) for i in range(1,11) }        # comprihension retunrns new dictionary
# print(distcompri)

# # create new dictionary using existing dictionary 
# # multiply each value with 0.62
# dist = {'first' : 1000, 'second' : 2000, 'third' : 3000, 'fourth' : 4000, 'fifth' : 5000}
# print({ ( key, value*0.62) for (key, value) in dist.items()})

# creating a dictionary using two list
# list1 = ['sunday', 'monday', 'tuesday']
# list2 = [20, 4,67]
# print(list(zip(list1, list2)))
# print('new dictionary : ', {(key,value) for (key, value) in zip(list1, list2)})


# nested comprihesion
# print table form 2, 3 and 4
print({  i:{ (j ,  i*j) for j in range(1,11) } for i in range(2,5) })