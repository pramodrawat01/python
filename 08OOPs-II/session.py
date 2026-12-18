## Encapsulation 
# write oops classes to handle the following scenarios
## 1- A user can create and view 2d coordinates 
## 2- user can find the distance between two coordinates
# 3- user can find the distance of coordinates from origin
# 4- user can check weather point lies on a given line 
# 5 - user can find the distance between  a given 2D point and a given line
#


# class Point :

#     def __init__(self, x, y) :
#         self.x_cord = x
#         self.y_cord = y

#     # 1st senerio
#     def __str__(self) :
#         return "<{},{}>".format(self.x_cord, self.y_cord)

#     # 2nd
#     def euclideanDistance(self, otherCoords):
#         return ((self.x_cord - otherCoords.x_cord)**2 + (self.y_cord - otherCoords.y_cord)**2)**0.5

#    # 3rd 
#     def distance_from_origin(self):
#         return self.euclideanDistance(Point(0,0))


# # 4th senerio
# class Line :
#     def __init__(self, A,B,C):
#         self.A = A 
#         self.B = B
#         self.C = C 

#     def __str__(self):
#         return "{}x + {}y + {} = 0".format(self.A, self.B, self.C)

#     # check point lies on line or not - 
#     # put the value of x,y in equation, if it becomes 0 (LHS == RHS) then the point lies on the given line 

#     def liesOnLine(self, point) :
#         if self.A*point.x_cord + self.B*point.y_cord + self.C == 0 :
#             return "yes, this point lies on the line"
#         else : 
#             return "No, does not lies on line"

#     #shortest distance between a point coords and a line - |Ax0 + By0 + c | / (A2 + B2)**0.5
#     def shortest_distance(self, point) : 
#         return abs( self.A*point.x_cord + self.B*point.y_cord + self.C) / ((self.A)**2 + (self.B)**2 )**0.5


# # p1 = Point(2,4)
# # p2 = Point(3,5)
# # print(p1)
# # print(p2.euclideanDistance(p1))
# # print("distance from origin : ",p1.distance_from_origin())

# l1 = Line(1,1,-2)
# print("line", l1)

# p1 = Point(1,1)
# print('point :', p1)

# print(l1.liesOnLine(p1))
# print("shortest distance between a point and a line ", l1.shortest_distance(p1))



#### ----------- we have to find weather two lines intersect or not ?? by creating a method inside the line Class.
#### solution ::::::::::::::::::::::





#### Reference variable - p1 = Point(1,5)  , here p1 is not an object but a reference variable which hold the reference
#### of the object created in memory.



# #### Pass by reference - 
# class Person :
#     def __init__(self, p_name, p_gender):
#         # instance variable - name and gender are instence variables - for every object the value of instance variables changes, so that name and gender are instance variables
#         self.name = p_name
#         self.gender = p_gender

# ## function outside the class
# def greet(p):
#     print("hi my name is ", p.name, "and my gender is ", p.gender)

#     # we can also return a class object 
#     p1 = Person("rani", 'female')
#     return p1

# p = Person('rohan', 'male')

# # we can pass this p object to the the greet function as argument 
# g1 = greet(p)
# # and now g1 is the new returned object
# print(g1.name)





### -----------------------------------------ENCAPSULATION IN PYTHON-----------------------------------------------
# in simple words - encapsulation - private - getter & setter 
# lets understand with the help of this atm class

# balance should be private instance variable 
# we have one more concept which is static variable and static method 
# static variable and static methods - class ke hote hai and can be accessed using class name like - Atm.
# instance variable and normal methods - object ke hote hai and we access them using obj like - obj.get_balance()


# class Atm :

#     # we are creating a counter to give a uique id for each object ( each user )
#     # static variable - remain same for whole class and all object created using this class
#     counter  = 121

#     #constructor : 
#     def __init__(self):

#         # instance variable - changes for each object
#         self.pin = ''
#         self.__balance = 10000
#         # self.menu()

#     ## accessing by name of class 'Atm.counter' and incressing by 1 every time new object created 
#         self.uid = Atm.counter
#         Atm.counter += 1

#     ## static method - these are class method and access by class name - 
#     # used as utility functions and we always add a decorator for static methods

#     @staticmethod        # decorator 
#     def watch_counter():
#         return Atm.counter

#     # but we can change the value of the private variable out side from the class still ?? 
#     # yes we can but because python is the programmign language made for adults 
#     # to access the private attribute from outside the class we can create a getter and setter methods for each attribute
    
#     # getter method to access the private attribute from outside the class
#     def get_balance(self):
#         return self.__balance

#     def set_balance(self, new_balance):
#         self.__balance = new_balance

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
#             print("your current ballence is : ", self.__balance)
#         else : 
#             print("incorrect pin ")

#         self.menu()

#     def withdrawl(self) : 
#         user_pin = int(input('enter your pin '))
#         if user_pin == self.pin : 
#             withdrawl_amount = int(input("enter withdrawl amount"))
#             if 0 < withdrawl_amount < self.__balance :
#                 remaning_balance = self.__balance - withdrawl_amount
#                 self.balance = remaning_balance
#                 print(withdrawl_amount, " withdrawl successfully. Your remaning balance is : ", remaning_balance)
#             else :
#                 print("you don't have sufficient amount of money ")

#         self.menu()

# obj = Atm()
# obj.set_balance(200)

# print(obj.get_balance())

# print( "this is static method : ", Atm.watch_counter())



#_______--------------- collection of objects
# List of objects and its operations 
class Car :
    def __init__(self, car_color):
        self.color = car_color


maruti = Car('red')
tata = Car('black')
suzuki = Car('yellow')

l = [maruti, tata, suzuki]
# print(id(l))

# for i in l :
#     # print(id(i))
#     print(i.color)
#     i.color ='green'

# print(tata.color)

# Dictionary of objects and their operations -
d = {'car1' : maruti, 'car2' : tata, 'car3' : suzuki}

for i in d :
    print("id : ", id(i))
    print('key : ', i)
    print('object : ' , d[i])
    print( "color : " , d[i].color, "\n")

