### ASSIGNMENTS OF OOPS - 



###---------------------------------------------------*------------------------------------------------------------------
# Q-1: Rectangle Class
# Write a Rectangle class in Python language, allowing you to build a rectangle with length and width attributes.

# Create a Perimeter() method to calculate the perimeter of the rectangle and a Area() method to calculate the area of ​​the rectangle.

# Create a method display() that display the length, width, perimeter and area of an object created using an instantiation on rectangle class.

# Eg. After making above classes and methods, on executing below code:-

# my_rectangle = Rectangle(3 , 4)
# my_rectangle.display()
# Output:

# The length of rectangle is:  3
# The width of rectangle is:  4
# The perimeter of rectangle is:  14
# The area of rectangle is:  12

# solution ::::::

# class Rectangle :
#     def __init__(self, h,w):
#         self.length = h
#         self.width =w

#     def perimeter(self):
#         perimeter_of_rect = 2 * (self.length+self.width)
#         return perimeter_of_rect

#     def Area(self) :
#         area_of_rect = self.length*self.width
#         return area_of_rect

#     def Display(self):
#         print("The length of rectangle is: ",  self.length)
#         print("The width of rectangle is:",  self.width)
#         print("The perimeter of rectangle is: ", self.perimeter() )
#         print("The are of rectangel is : ", self.Area() )
        

# my_rectnalge = Rectangle(3,4)
# new_rectangle = Rectangle(3,5)
# my_rectnalge.Display()
# # new_rectangle.Display()











###---------------------------------------------------*------------------------------------------------------------------
# Q-2: Bank Class
# Create a Python class called BankAccount which represents a bank account, having as attributes: accountNumber (numeric type), name (name of the account owner as string type), balance.
# Create a constructor with parameters: accountNumber, name, balance.
# Create a Deposit() method which manages the deposit actions.
# Create a Withdrawal() method which manages withdrawals actions.
# Create an bankFees() method to apply the bank fees with a percentage of 5% of the balance account.
# Create a display() method to display account details. Give the complete code for the BankAccount class.
# Eg. After making above classes and methods, on executing below code:-

# newAccount = BankAccount(2178514584, "Mandy" , 2800)

# newAccount.Withdrawal(700)

# newAccount.Deposit(1000)

# newAccount.display()
# Output:

# Account Number :  2178514584
# Account Name :  Mandy
# Account Balance :  3100 ₹

## solution ::::::::::
# class BankAccount : 
#     def __init__(self, aNumber, name, balance) : 
#         if not isinstance(aNumber, int) :
#             raise("An account number should be a numeric value")
#         if not isinstance(name, str) : 
#             raise("name should be string")
#         if not isinstance(balance, int):
#             raise("balance should be number")
#         self.accountNUmber = aNumber
#         self.name = name
#         self.balance = balance

#     def deposit(self, depositMoney) :
#         self.balance = self.balance + depositMoney

#     def widhdrawal(self, widhdrawalMoney) : 
#         if 0 < widhdrawalMoney < self.balance : 
#             self.balance -= widhdrawalMoney
#         else : 
#             print('balance is not sufficient to withdarawl ')
    
#     def display(self) : 
#         print("Account Number : ", self.accountNUmber)
#         print("Account Holder name : ", self.name)
#         print("Account Balance : ", self.balance)


    
# person1 = BankAccount(3424525266, 'john', 1000) 
# person1.widhdrawal(600)
# person1.deposit(405)
# person1.display()









###---------------------------------------------------*------------------------------------------------------------------
# Q-3:Computation class
# Create a Computation class with a default constructor (without parameters) allowing to perform various calculations on integers numbers.

# Create a method called Factorial() which allows to calculate the factorial of an integer n. Integer n as parameter for this method

# Create a method called naturalSum() allowing to calculate the sum of the first n integers 1 + 2 + 3 + .. + n. Integer n as parameter for this method.

# Create a method called testPrime() in the Calculation class to test the primality of a given integer n, n is Prime or Not? Integer n as parameter for this method.

# Create a method called testPrims() allowing to test if two numbers are prime between them. Two integers are prime to one another if they have only 1 as their common divisor. Eg. 4 and 9 are prime to each other.

# Create a tableMult() method which creates and displays the multiplication table of a given integer. Then create an allTablesMult() method to display all the integer multiplication tables 1, 2, 3, ..., 9.

# Create a static listDiv() method that gets all the divisors of a given integer on new list called Ldiv. Create another listDivPrim() method that gets all the prime divisors of a given integer.
# solution ::::::
# class Computation : 
#     def __init(self) :
#         pass

#     def Factorial(self, n) :
#         fact = 1
#         for i in range(1,n+1) :
#             fact *= i
#         print("the factorial of", n , "is : ", fact)

#     def naturalSum(self, n) :
#         sum = 0
#         for i in range(1, n+1) :
#             sum += i
#         print("the sum of natural number is  : ", sum)

#     def testPrime(self, n) : 
#         if n < 2 :
#             print("invalid number")
#             return
#         elif n == 2 :
#             print("ohh!, 2 is a prime number")
#             return
#         else : pass

#         flag = True
#         for i in range(2,n):
#             if n % i == 0 :
#                 flag = False
               
#                 break

#         if flag==True :
#             print("yes the number is prime")
#         else : 
#             print("No, the number is not prime")

#     def isPrims(self, n1,n2) :
#         n1DivisorList = []
#         for i in range(2, n1):
#             if n1 % i == 0 :
#                 n1DivisorList.append(i)

#         n2DivisorList = []
#         for i in range(2,n2) :
#             if n2 % i == 0 :
#                 n2DivisorList.append(i)

#         for i in n2DivisorList :
#             if i in n1DivisorList :
#                 print("not coprime")
#                 break
#             else :
#                 print("yes both number are coprime")

#     def tableMult(self, number):
#         for i in range(1,11):
#             print(number ," X ", i , " = ", i*number)

    
#     def allTablesMult(self):
#         for i in range(1,10):
#             for j in range(1,11):
#                 print(i ," X ", j , " = ", j*i)

#     def listDiv(self, number):
#         Ldiv = []
#         for i in range(1, number+1):
#             if number % i == 0 :
#                 Ldiv.append(i)

#         print("all the divisor of given number : ",Ldiv)


#         def listDivPrim(self):
#             lPrimeDiv = []
#             for i in Ldiv :
#                 if i < 2 :
#                     pass
#                 elif i == 2 :
#                     lPrimeDiv.append(i) 
#                 else :
#                     flag = True
#                     for j in range(2, i) :
#                         if i % j == 0 :
#                             flag = False

#                     if flag == True :
#                         lPrimeDiv.append(i)

#             print("all the prime divisor of given number : ",lPrimeDiv)
#         listDivPrim(self)

# facto = Computation()
# facto.Factorial(5)
# facto.naturalSum(4)
# facto.testPrime(14)
# facto.isPrims(4, 9)
# # facto.tableMult(6)
# # facto.allTablesMult()
# facto.listDiv(28)








###---------------------------------------------------*------------------------------------------------------------------
# Q-4: Build flashcard using class in Python.
# Build a flashcard using class in python. A flashcard is a card having information on both sides, which can be used as an aid in memoization. Flashcards usually have a question on one side and an answer on the other.

# Example 1:

# Approach:

# Create a class named FlashCard.
# Initialize dictionary fruits using init() method. Here you have to define fruit name as key and it's color as value. E.g., {"Banana": "yellow", "Strawberries": "pink"}
# Now randomly choose a pair from fruits by using random module and store the key in variable fruit and value in variable color.
# Now prompt the user to answer the color of the randomly chosen fruit.
# If correct print correct else print wrong.
# Output:

# welcome to fruit quiz
# What is the color of Strawberries
# pink
# Correct answer
# Enter 0, if you want to play again: 0
# What is the color of watermelon
# green
# Correct answer
# Enter 0, if you want to play again: 1
# solution ::::::::::::

import random
class FlashCard :
    def __init__(self):
        self.fruits = {
            "Banana" : "Yellow",
            "Strawberries" : "Pink",
            "Mango" : "Yellow",
            "Guava" : "Green",
            "Grapes" : "Black"
        }
        self.menu()

    def menu(self) :
        print("welcom to the fruit quiz ")

        while True :
            fruit, color = random.choice(list(self.fruits.items()))
            user_input = input(f"What is the color of {fruit}\n")

            if user_input.strip().lower() == color.lower() :
                print("Correct answer")
            else : 
                print("Wrong answer")

            user_wants = input("enter 0 if u wants to play again : ")
            if user_wants != "0" :
                break

        


f1 = FlashCard()


###---------------------------------------------------*------------------------------------------------------------------

###---------------------------------------------------*------------------------------------------------------------------
