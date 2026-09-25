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

# -------------editing items
# as it is immutable 

# -------------adding items
# -------------delete items 
# no add edit and delete items in tuple object because of immutability

# -------------operations on tuple 
# add and multiply
tpl = (4,2,5,56,66)
tpl2 = (6,6,6,5,6)
print(tpl + tpl)
print(tpl *4)


# membership operator
print(4 not in tpl)

# iteration 
for i in tpl : 
    print(tpl[i], i)

# -------------functions in tuple 





# set - 

# dictionary - 