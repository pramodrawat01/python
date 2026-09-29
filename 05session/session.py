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
set1 = {1,2,3,4,5,6,7,}
set2 = {9,8,7,6,5,4,3}
print("set1 - ", set1)
print('set2 - ', set2)
print()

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
print({ i*i for i in range(1,11)})


# functions in set - add('add one item '), update('add multipal item at once')




#//------------------------------------------------------------------------------------------------------------------

# dictionary - 