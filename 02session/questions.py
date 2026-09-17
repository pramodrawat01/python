# # find the sum of 3 digit number given by user

# number = int(input("enter a 3 digit number"))
# # print(number)
# # suppose user entered 876

# # we will find the integer division of given number
# a = number%10
# number = number//10     # // this is integer division ( this will return the integer ans only or we can do it simplly like this - int(number/10))

# # now we have number = 87
# b = number % 10
# number = number//10

# #now we have number = 8
# c = number % 10  ## when we do number%10 and number is smaller then  the result will be the number

# result = a + b +c
# print('the sum is : ',result)







# # login programme

# email = input('enter your eamil')
# password = input('enter password')

# if email == "example@gmail.com" and password == 'strongpassword' : 
#     print("welcome bhai welcome")
# elif email == "example@gmail.com" and password != 'strongpassword' : 
#     print('incorrect password')
#     newPassword = input("enter correct password")
#     if newPassword == "storngpassword" : 
#         print("welcome")
#     else : 
#         print("tumse na ho pyega beta ! ")
# elif email != "example@gmail.com" and password == "strongpassword" : 
#     print('Incorrect email')
#     newEmail = input("enter correct email")
#     if newEmail == "example@gmail.com" : 
#         print('welcome')
#     else : 
#         print("tumse to ho hi nhi pyage beta ! mat bat...")
# else : 
#     print('incorrect credentials')




# print minimum of 3 numbers

# a = int(input('first number'))
# b = int(input('second num'))
# c = int(input('third number'))

# if a < b and a < c : 
#     print('a is smallast' , a)
# elif b < c :
#     print('b is smallest', b)
# else : 
#     print('c is smallest', c)


# # menu driven calculator - 

# # menu driven atm - 

# menu = input("""
# Welcome to nsb atm.
# Hi! how can i help you
# Enter 1 to check balance
# Enter 2 to chenage password
# Enter 3 for money widrawal
# """)

# if menu == "1" : 
#     print("balance")
# elif menu == "2" : 
#     newpass = input('enter new password')
#     print("password is updated successfully: ", newpass)
# elif menu == "3":
#     print("money widrawal")
# else :
#     print("thanks for visiting our atm")






# help("modules")
# help("modules tenserflow")
# import math
# print(math.__doc__)
# # help('modules')



# # print table
# number = int(input("enter a numbwer"))

# i=1
# while i<=10 : 
#     print(number * i)
#     i += 1


# # while loop with else
# num =1 
# while num < 5 : 
#     print(num)
#     num += 1
# else : 
#     print('limit reached')




# guess the number game

# first lest generate a random from 1 to 100

# import random

# jackpot = random.randint(1,100)
# guess = int(input("guess the number"))

# attempts = 0
# while guess != jackpot : 
#     attempts += 1
#     if guess < jackpot : 
#         print("guess the number in higher range")
#     else : 
#         print('guess the numebr in lower range')

#     guess = int(input("guess the number again !"))

# else : 
#     attempts += 1
#     print("""
#     congratulation !!!!
#     u guessed the correct number !
     
#     NUmber of attempts u took : 
#      """, attempts)


# # for loop 

# for i in range(1,11) : 
#     print(i)


# for i in 'DELHI' : 
#     print(i)

# # iteration in list
# for i in [1,3,4,4,2] : 
#     print(i)

# # iteration in tupple
# for i in (4,2,5,) : 
#     print(i)

# # iteration  in set
# for i in {1,4,5} : 
#     print(i)

# for i in range (4,11, 2) :
#     print(i)

# for i in range(20 , 1, -1 ) : 
#     print(i)


# curr_population = 10000
# for i in range(10, 0 , -1) : 
#     print ( i , "th year - " , int(curr_population))
#     curr_population = curr_population / 1.1



# for i in range(1, 5, 2):
#     print(i)

# for i in [2,3,5,6] : 
#     print(i)




# import keyword
# import cmath
# # print(keyword.kwlist)
# # help("modules")


# print('hi my name is {} and age is {}'.format('john', 43))
# length of a gicen string
# s = 'hello m'
# length = 0
# for i in s : 
#     length += 1

# print(length)

# email = 'john@gmail.com'
# result = email.split('@')
# print(result[0], "is the username")
# # print(email.index('@'))


# remove a particular character from a string
s = 'hello'
ns = ''
for i in s : 
    if i != 'o':
        ns = ns + i

print(ns)