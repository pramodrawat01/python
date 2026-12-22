## OOPS object oriented programming - class is a blue print and object are instances of class
#  types of classes - 
# 01 build  in classes 
# 02 - user defined classes


#  let's create a banking applicatin - 
# features - create pin, check balance , withdrawl 
# class Atm :
#     #constructor : 
#     def __init__(self):
#         self.pin = ''
#         self.balance = 10000
#         self.menu()

#     # all the functions we create inside the class are called methods
#     def menu(self) :
#         print('wlecome to the ssr atm')
#         user_input = input("""
#             1 : press 1 for creating pin
#             2 : press 2 for check balance
#             3 : press 3 withdrawl 
#             4 : anything else for exit

#         """)

#         if user_input == '1' :
#             # create pin
#             self.create_pin()
#         elif user_input == '2':
#             # check balance
#             self.check_balance()
#         elif user_input == '3' :
#             # withdrawl money
#             self.withdrawl()
#         else : exit()

#     def create_pin(self) :
#         user_pin = int(input('enter 4 digit pin'))
#         self.pin = user_pin
#         print("pin created successfully")
#         self.menu()

#     def check_balance(self) : 
#         user_pin = int(input("enter your pin"))
#         if user_pin == self.pin :
#             print("your current ballence is : ", self.balance)
#         else : 
#             print("incorrect pin ")

#         self.menu()

#     def withdrawl(self) : 
#         user_pin = int(input('enter your pin '))
#         if user_pin == self.pin : 
#             withdrawl_amount = int(input("enter withdrawl amount"))
#             if 0 < withdrawl_amount < self.balance :
#                 remaning_balance = self.balance - withdrawl_amount
#                 self.balance = remaning_balance
#                 print(withdrawl_amount, " withdrawl successfully. Your remaning balance is : ", remaning_balance)
#             else :
#                 print("you don't have sufficient amount of money ")

#         self.menu()

# obj = Atm()




## why we use constructor - to write configuration related code
## golden rule of OOPS - data and function inside class can only be accessed by the obj/instance of that class
# this is solved by """ self """
# 
# self is nothing but the current object itself 


# creating our first data type - Fraction (we don't have this data type in python where we can do 3/6*5/6 and it gives the fraction answer so we are going to create our own)

class Fraction :

    # constructor function
    def __init__(self, x,y):
        self.num = x
        self.den = y


    # second magic method __str__ ( this is the method everytime looked for when we wants to print the  obj)
    def __str__(self):
        return "{}/{}".format(self.num, self.den)

    # third magic method __add__ ( this is the methdo triggers whenever a class instance use + operator )
    def __add__(self, other):
        new_num = self.num * other.den + self.den * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __sub__(self, other) :
        new_num = self.num * other.den + self.den * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)


    def __mul__(self, other) : 
        new_num = self.num * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __truediv__(self, other):
        new_num = self.num * other.den
        new_den = self.den * other.num
        return Fraction(new_num, new_den)


fr1 = Fraction(2,4)
fr2 = Fraction(3,5)
fr3= Fraction(4,6)

## and this is how we can create any kind of funcationality in our own data type in python using the classes

result = fr1+fr2+fr3
multiply_result = fr1*fr2*fr3
print(result)
print("multiply : ", multiply_result)