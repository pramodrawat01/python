# assignment questions - 
#?!---------------------------------------------------------------------------------------------------------------
# Problem-1: Class inheritence
# Create a Bus child class that inherits from the Vehicle class. The default fare charge of any vehicle is seating 
# capacity * 100. If Vehicle is Bus instance, we need to add an extra 10% on full fare as a maintenance charge. So 
# total fare for bus instance will become the final amount = total fare + 10% of the total fare.

# Note: The bus seating capacity is 50. so the final fare amount should be 5500. You need to override the fare() method 
# of a Vehicle class in Bus class.
# solution :::::::::::::
# class Vehicle :

#     def __init__(self, capacity):
#         self.capacity = capacity

#     def fare(self):
#         return self.capacity * 100

# class Bus(Vehicle):

#     def __init__(self, capacity):
#         super().__init__(capacity)

#     def fare(self):
#         return (self.capacity * 100) + (self.capacity *100)/10  


# class Car(Vehicle):

#     def __init__(self, capacity):
#         super().__init__(capacity)

# car1 = Car(100)
# print(car1.fare())

# bus1 = Bus(50)
# print(bus1.fare())

# bus2 = Bus(75)
# print(bus2.fare())



#?!---------------------------------------------------------------------------------------------------------------
# Problem-2: Class Inheritence
# Create a Bus class that inherits from the Vehicle class. Give the capacity argument of Bus.seating_capacity() a default value of 50.

# Use the following code for your parent Vehicle class.

# class Vehicle :
#     def __init__(self):
#         pass

# class Bus(Vehicle):

#     def __init__(self):
#         pass

#     def seating_capacity():
#         bus_capacity = 50
#         print('total bus fair is : ', bus_capacity*100)

# bus1 = Bus()
# Bus.seating_capacity()


#?!---------------------------------------------------------------------------------------------------------------
# Problem-3: Write a program that has a class Point. Define another class Location which has two objects (Location & Destination) 
# of class Point. Also define a function in Location that prints the reflection of Destination on the x axis.
# reflection means : (2,4) ---> (2,-4)  - taking y axis to the negative side 
# class Point:
#     def __init__(self, x,y):
#         self.x_cord = x
#         self.y_cord = y


# class Location:

#     def __init__(self, obj1, obj2):
#         self.Location = obj1
#         self.Destination = obj2

#     def reflection_of_destination(self):
#         print("Reflection : ", (self.Destination.x_cord, - self.Destination.y_cord))

# obj1 = Point(2,3)
# obj2 = Point(4,5)

# location = Location(obj1, obj2)
# location.reflection_of_destination()



#?!---------------------------------------------------------------------------------------------------------------
# Problem-4: Write a program that has an abstract class Polygon. Derive two classes Rectangle and Tringle from Polygon 
# and write methods to get the details of their dimensions and hence calculate the area.
# from abc import ABC, abstractmethod

# class Polygon(ABC) :
#     @abstractmethod
#     def area(self):
#         pass

# class Rectangle(Polygon):
#     def __init__(self, h, b):
#         self.height = h
#         self.width = b

#     def show_details(self):
#         print("height : ", self.height)
#         print("width : ", self.width)

#     def area(self):
#         return self.height * self.width

# class Triangle(Polygon):
#     pass
#     # find the area of tringle in same way 

# rect = Rectangle(10,8)
# rect.show_details()
# print("reactangle's area : ", rect.area())






#?!---------------------------------------------------------------------------------------------------------------
# Problem-5: Write a program with class Bill. The users have the option to pay the bill either by cheque or by cash. 
# Use the inheritance to model this situation.
# class Bill:
#     def __init__(self, amount, mode):
#         self.__amount= amount
#         self.__payment_mode = mode

#     def pay_bill(self):
#         print("Bill paid amout of ", self.__amount , " using ", self.__payment_mode)

# class Cheque(Bill):
#     def __init__(self, amount):
#         super().__init__(amount, 'cheque')


# class Cash(Bill):
#     def __init__(self, amount):
#         super().__init__(amount, 'cash')

# print('user is paying bill ')
# cash = Cash( 2000, )
# cash.pay_bill()

# cheque = Cheque(3400,)
# cheque.pay_bill()





#?!---------------------------------------------------------------------------------------------------------------
# Q-6: FlexibleDict
# As of now we are accessing values from dictionary with exact keys. Now we want to amend accessing values functionality. 
# if a dict have key 1 (int) the even if we try to access values by giving '1' (1 as str) as key, we should get the same 
# result and vice versa.

# Write a class FlexibleDict upon builtin dict class with above required functionality.

# Hint- dict[key] => dict.__getitem__(key)


class FlexibleDict(dict):

    def __init__(self, key, value):
        super().__dict__(key, value)

    def __getitem__(self, key):
        return super().__getitem__(key)
        







#?!---------------------------------------------------------------------------------------------------------------
#?!---------------------------------------------------------------------------------------------------------------