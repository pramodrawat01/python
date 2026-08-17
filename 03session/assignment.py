# find length of given string without using len function
# s = input("enter any string")

# length = 0
# for i in s : 
#     length = length + 1 
# print(length)



# extract username from given email

# e = input("ente email : ")
# index = 0

# for i in e : 
#     if i == '@' :
#         break
#     else : 
#         index += 1

# print(index)
# username = e[0 : index]
# print("userName is : ", username)


# # remove a particular character from a given string
# s= input("enter the string")
# char = input("what whould u like to remove ")

# result = ''
# for i in s : 
#     if i != char : 
#         result += i
# print(result)



# check weather a given string is palindrome of not 

# s = input("enter a strng : ")

# newString = ''
# for i in range(len(s) -1 , -1, -1) : 
#     newString += s[i]   # how to get the character from index i?

# print(newString)
# if s == newString :
#     print("given string is palindrome")
# else :
#     print("given string is not palindrome")



# # convert into title case without using title() function 
# s  = 'this is august'

# print(s.split())
# for i in s.split() :
#     print(i.capitalize(), end=" ")


# Problem 5: Write a Python Program to Find the Sum of the Series till the nth term:
# 1 + x^2/2 + x^3/3 + … x^n/n
# n will be provided by the user


n = int(input("enter the nth term : "))
x = int(input("enter the number x : "))

result = 1
for i in range(2, n+1):
    result = result + (x**i)/i

print(result)