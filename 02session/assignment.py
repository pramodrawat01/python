# Problem 1: Write a program that will give you in hand monthly salary after deduction on CTC - HRA(10%), DA(5%), PF(3%) and taxes deduction as below:

# Salary(Lakhs) : Tax(%)

# Below 5 : 0%
# 5-10 : 10%
# 10-20 : 20%
# aboove 20 : 30%

# ctc = int(input('enter your ctc in lpa'))
# tax = 0
# if ctc < 500000 : 
#     tax = 0
# elif 500000 < ctc <= 1000000 : 
#     tax = 10
# elif 1000000 < ctc < 2000000 : 
#     tax = 20
# else : 
#     tax = 30

# print("tax u pay : ", tax, "%")

# # the deduction is hra + da + pf
# deduction = 10 + 5 + 3 + tax
# print("allowence + tax : ", deduction)
# inhand_Annual = ctc - (deduction / 100 ) * ctc
# monthly_inHand = inhand_Annual / 12

# print("this is your in Hand salary : ", inhand_Annual)
# print("this is your monthly in Hand salary : ", monthly_inHand)




# Problem 2: Write a program that take a user input of three angles and will find out whether it can form a triangle or not.
# ang1 = int(input("enter first angle"))
# ang2 = int(input("enter second angle"))
# ang3 = int(input("enter third angle"))


# if ang1 + ang2 + ang3 == 180 : 
#     print("can form a tringle")
# else : 
#     print("can not form a tringle")



#Problem 3: Write a program that will take user input of cost price and selling price and determines whether its a loss or a profit.

# costPrice = int(input("enter cost price"))
# sellingPrice = int(input("enter selling price"))

# if costPrice < sellingPrice : 
#     print('profit')
# elif costPrice == sellingPrice : 
#     print('no profile and loss either')
# else : 
#     print("loss")


# Problem 4: Write a menu-driven program -
# if user sends cm convert ft
# if user sends km then convert to miles so on...
# cm to ft
# km to miles
# USD to INR
# exit

# value = int(input("enter the value"))



# #Exercise 12: Display Fibonacci series up to 10 terms. first two number are 0 and 1
# prev = 0
# curr = 1

# for i in range(1, 9) : 
#     nextNum = prev + curr
#     print(nextNum)
#     prev = curr
#     curr = nextNum



# #Problem 6 - Find the factorial of a given number.
# num = int(input("enter number"))
# fact = 1
# for i in range(1, num+1):
#     fact *= i 
# print("factorial of ", num , "is ", fact)



# # Problem 7 - Reverse a given integer number.
# num = int(input("enter number"))
# reverse_int = 0
# for i in range(1, len(str(num)) + 1) : 
#     rem = 0
#     rem = num % 10
#     reverse_int = reverse_int * 10 + rem
#     num = int(num/10)

# print(reverse_int)



# Problem 8: Take a user input as integer N. Find out the sum from 1 to N. If any number if divisible by 5, 
# then skip that number. And if the sum is greater than 300, don't need to calculate the sum further more. 
# Print the final result. And don't use for loop to solve this problem.

# num = int(input('enter number'))
# result = 0
# i = 1
# while i <= num : 
#     if result >= 300 :
#         break
#     elif i % 5 == 0 :
#         i += 1
#         continue
#     else :

#         result = result + i
#     i += 1

# if result > 300:
#     print("result exided from 300")
#     print(result)
# else :
#     print(result)



#Problem 9: Write a program that keeps on accepting a number from the user until the user enters Zero. 
# Display the sum and average of all the numbers.

# num = int(input('enter number'))
# result = 0

# while num != 0 :
#     result += num
#     num = int(input('enter number again'))

# else : 
#     print(result)


#Problem 9: Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5, 
# between 2000 and 3200 (both included). The numbers obtained should be printed in a comma-separated sequence on a single line.


# for i in range(2000, 3201) :
#     if i % 7 == 0 and i % 5 != 0 :
#         print(i , end=",")


#Problem 10: Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number. 
# The numbers obtained should be printed in a space-separated sequence on a single line.

# for i in range(1000, 3001) : 
#     num = i
#     for j in range(1, len(str(i)) + 1):
#         rem  = num % 10
#         if rem % 2 != 0 :
#             break
#         num = int(num/10)
#     else : 
#         print(i , end="-")




#Problem 11: A robot moves in a plane starting from the original point (0,0). The robot can move toward UP, DOWN, LEFT and RIGHT with a given steps.
# The trace of robot movement is shown as the following:

# UP 5
# DOWN 3
# LEFT 3
# RIGHT 2
# !
# The numbers after the direction are steps.

# ! means robot stop there.

# Please write a program to compute the distance from current position after a sequence of movement and original point.

# If the distance is a float, then just print the nearest integer.

# Example:

# Input:

# UP 5
# DOWN 3
# LEFT 3
# RIGHT 2
# !
# Output:

# 2

# solution
# import math

# print('enter how robot should move')
# up = int(input('UP : '))
# down = int(input('DOWN : '))
# left = int(input('LEFT : '))
# right = int(input('RIGHT : '))

# # starting points of robot ( 0, 0 )

# x = right + (-left)
# y = up + (-down)
# print ( "current position of robot : " ,"(", x , ",", y, ")")

# # find the distance
# # distance = sqrRoot of (sqr(x) + sqr(y))
# distance = math.sqrt(x**2 + y**2)
# print("the distance robot traveled is :", round(distance), "unit")




#Problem 12:Write a program to print whether a given number is a prime number or not
# num = int(input('enter the number'))
# flag = 1
# for i in range(2,num) : 
#     if num % i == 0 :
#         flag = 0
#         break

# if flag :
#     print("prime number")
# else :
#     print("not prime number")



#Problem 13:Print all the Armstrong numbers in a given range.
# Range will be provided by the user
# Armstrong number is a number that is equal to the sum of cubes of its digits. For example 0, 1, 153, 370, 371 and 407 are the Armstrong numbers.

# lower = int(input("enter lower limit"))
# upper = int(input("enter upper limit"))

# for i in range(lower, upper+1) :
#     digitSum = 0
#     num = i
#     for j in range(1, len(str(i))+1 ):
#         rem = num % 10
#         digitSum = digitSum + rem ** 3
#         num = int(num / 10)

#     if digitSum == i :
#         print("arms number - ", i)




# Problem 14:Calculate the angle between the hour hand and minute hand.
# Note: There can be two angles between hands; we need to print a minimum of two. Also, we need to print the floor of the final result angle. For example, if the final angle is 10.61, we need to print 10.

# Input:
# H = 9 , M = 0
# Output:
# 90
# Explanation:
# The minimum angle between hour and minute hand when the time is 9 is 90 degress.

# solution : 
# per hour degree = 30 degree
# per minute degree is 6 degree

h = int(input('enter hour hand '))
m = int(input('enter minute hand'))

# EXAMPLE = h-7 m-20
hDegree = h * 30   # 210 degree
mDegree = m * 6  # 120 degree

dis1 = abs(hDegree-mDegree)    # 90
dis2 = 360 - dis1


# mininum will the the ans
ans = min(dis1, dis2)
print("the minimum distance is :", ans, "degree")


