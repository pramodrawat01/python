# abstraction - hidden from others 
# abstraction is a concept in which abstract class can apply some constranints to their inheritance child classes which must
# have to implement in child classes

#  Python allows you to provide a default implementation of an abstract method while still forcing child classes to 
# explicitly override it.

# we must have to implement abstract method in child class, while we can use super() to use the abstract method of parent 
# class inside our abstract method.

# example 
from abc import ABC, abstractmethod

# main class has to inherit from ABC class
class BankApp(ABC):

    def __init__(self):
        pass

    def database(self):
        print("connected to database")

    @abstractmethod
    def security(self):
        print('default security implementation ')

# we can not create object of abstract class

class MobileApp(BankApp):

    def mobile_login(self):
        print("mobile login successfull")

    # def security(self):
    #     return super().security()

    def security(self):
        super().security()
        print("additional mobile security implementation ")

obj1 = MobileApp()
# if we try to create object of child class without implementing the abstract methods, it will throw an error : 
# TypeError: Can't instantiate abstract class MobileApp without an implementation for abstract method 'secutiry'
obj1.security()
