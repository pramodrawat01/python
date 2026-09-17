# Problem 1: Combine two lists index-wise(columns wise)
# Write a program to add two lists index-wise. Create a new list that contains the 0th index item from both the list, 
# then the 1st index item, and so on till the last element. any leftover items will get added at the end of the new list.
# Given List:
# list1 = ["M", "na", "i", "Kh"]
# list2 = ["y", "me", "s", "an"]

# solution
# zip function can help here
# list1 = ["M", "na", "i", "Kh"]
# list2 = ["y", "me", "s", "an"]

# print([i+j for i,j in zip(list1, list2)])
# print([[i,j] for i,j in zip(list1, list2)])


#**********************************************************************************************************


# Problem 2: Add new item to list after a specified item
# Write a program to add item 7000 after 6000 in the following Python List

# list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
# # solution
# list1[2][2].append(7000)
# print(list1)

# # insert any specific location
# list1[2][2].insert(1, 5500)
# print([list1])
# # print(list1.index(6000))
# print(list1[2][2][1])


#**********************************************************************************************************


# Problem 3: Update no of items available
# Suppose you are given a list of candy and another list of same size representing no of items of respective candy.
# i.e -
# candy_list = ['Jelly Belly','Kit Kat','Double Bubble','Milky Way','Three Musketeers']
# no_of_items = [10,20,34,74,32]
# Write a program to show no. of items of each candy type.
# Output:

# Jelly Belly-10
# Kit Kat-20
# candy_list = ['Jelly Belly','Kit Kat','Double Bubble','Milky Way','Three Musketeers']
# no_of_items = [10,20,34,74,32]
# print([print(i,"-",j ) for i,j in zip(candy_list, no_of_items)])


#**********************************************************************************************************


# Problem 4: Running Sum on list  ( running sum - a sequence of numbers where each value is the sum of the current number and all previous numbers in the list)
# Write a program to print a list after performing running sum on it.

# i.e:
# Input:
list1 = [1,2,3,4,5,6]

# newList = []
# for i in list1 :
#     sum = 0
#     for j in range(0, i) :
#         sum  = sum+j
#     newList.append(sum)  
# print(newList)


#**********************************************************************************************************


# Problem 5: You are given a list of integers. You are asked to make a list by running through elements of the list by adding all elements greater and itself.
# i.e. Say given list is [2,4,6,10,1] resultant list will be [22,20,10,23].
# For 1st element 2 ->> these are greater (4+6+10) values and 2 itself so on adding becomes 22.

# For 2nd element 4 ->> greater elements are (6, 10) and 4 itself, so on adding 20
# like wise for all other elememts.

# [2,4,6,10,1]-->[22,20,16,10,23]
# list = [2,4,6,10,1]
# print(len(list))
# newList = []
# for i in list : 
#     sum = 0
#     for j in list : 
#         if j >= i : 
#             sum += j
#     newList.append(sum)
# print(newList)




#**********************************************************************************************************
###Problem 6: Find list of common unique items from two list. and show in increasing order
# Input
num1 = [23,45,67,78,89,34]
num2 = [34,89,55,56,39,67]
newList = []

print([i+j for i,j in zip(num1, num2) if i == j  ])
## this is checking index by index thats why we are getting an empty array in output



#**********************************************************************************************************
#**********************************************************************************************************
#**********************************************************************************************************
#**********************************************************************************************************
#**********************************************************************************************************
