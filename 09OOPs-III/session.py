# today we are going to learn abstruction, polymorphism, and inheritence

# befor that we will understand Class Relations -
# 1 - Aggrigation 
# 2 - Inheritence

# Aggrigation - "has a relation" : when a class owns another class, they have aggrigation relation .
# remember - Upper class does not have the access of private attributes of lower class even Upper class owns Lower class

# Ex - Customer has a Address - 'Customer class' has a aggrigation relation with 'Address class'
# 
#  

# class Customer :
    
#     def __init__(self, name, age, address):
#         self.__name = name
#         self.__age = age
#         self.__address = address

#     def print_customer_details(self):
#         print("Name : ", self.__name)
#         print("Age : ", self.__age)
#         print("Address : ", self.__address.get_city(), self.__address.get_state(), self.__address.get_pin())

#     def print_address(self):
#         print(self.__address.get_city(), self.__address.get_state(), self.__address.get_pin())

#     def edit_profile(self, new_name, new_age, new_city, new_state , new_pin):
#         self.__name = new_name
#         self.__age = new_age
#         self.__address = self.__address.edit_address(new_city, new_state, new_pin)



# class Address :
#     def __init__(self, city, state, pin):
#         self.__city = city
#         self.__state = state
#         self.__pin = pin

#     # because all the attributes are private so we have to create getter function for each attributes
#     #  so we can access them outside this class as well
#     def get_city(self):
#         return self.__city
#     def get_state(self):
#         return self.__state
#     def get_pin(self):
#         return self.__pin

#     def edit_address(self, new_city, new_state, new_pin):
#         self.__city = new_city
#         self.__state = new_state
#         self.__pin = new_pin
#         return self




# addr1 = Address('San Fransisco', 'California', 432422)
# customer1 = Customer('John', 43,  addr1)

# # customer1.print_address()
# customer1.print_customer_details()

# print('\n editing profile... ')
# customer1.edit_profile('jahn', 22, 'LA', 'america' , 123123 )
# customer1.print_customer_details()
# # customer1.print_address()


#?----------Aggrigation class diagram


#? ------------inheritance - inhariting constructor / method / class attribute from its parent class 
# what is inheritance 

# what get inherited - ?
# constructor
# not private methods
# non private class attributes
# non private instance attributes
# example -
# class User :
#     def __init__(self , name, age):
#         self.__name = name
#         self.__age = age

#     def get_name(self):
#         return self.__name

#     def get_age(self):
#         return self.__age

#     def login(self):
#         print('login successfull')


# class Student(User):
#     def __init__(self, course, name, age):
#         super().__init__(name, age)
#         self.__course = course

    

#     def print_std_details(self):
#         print('name : ', self.get_name())
#         print('age : ', self.get_age())
#         print('course : ', self.__course)

# std01 = Student('CS', 'john', 23)
# std01.print_std_details()

# std02 = Student('Economics', 'herry', 32)
# std02.print_std_details()

# std02.login()


####? -------------- a class is also possible without constructor but methods 

# class Phone:

#     def __init__(self, brand, price):
#         self.brand = brand
#         self.__price = price

#     def buy(self):
#         print('buying ', self.brand , ' phone')

# class Smartphone(Phone):
#     pass

# sm= Smartphone('Apple', 23000)
# # the method and the attribute are accessible via smartphone instance
# sm.buy()
# print(sm.brand)





#? ------------------------------
# class Parent:

#     def __init__(self,num):
#         self.__num = num

#     def get_num(self):
#         return self.__num

# class Child(Parent):
#     # no constructor, so the parent constructor will run directly

#     def show (self):
#         print('inside the child class method')

# child01 = Child(109)
# print(child01.get_num())
# child01.show()








#?-------------------------------------------
# if we wants to run the constructor of parent and child both then we have to use super() keyword to initilize the parent constructor 
# inside the child constructor
# also using super() keyword we can access methods of parent class inside the child class

# class Parent:
#     count = 1
#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print('inside parent class')

# class Child(Parent) :
#     def __init__(self, name, age):
#         super().__init__(name)
#         self.age = age
    
#     def show_child(self):
#         print("inside child class")
#         super().show()
#         print(super().count)

# child01 = Child('john', 32)
# child01.show_child()


#?------------------------ inheritance in summery 
# child class inherit constructor of parent class if it hasn't constructor
# if child class a constructor yet it wants to access constructor of parent class it can use super() keyword 
# super keyword helps to inherit the methos of parent class (ex -  super().__init__()) 
# inheritance improves code reusability 
# child inherites constructor, methods and class attributes ( not instance attributes )
# parent has no access to child class
# private properties of parent class are not accessible directly in child class ( required getter / setter functions )
# child class can override the attributes or methods of parent class . This is called method overriding
##  super() is an inbuild function which is used to invoke parent class's methods and constructor 


## we have types of inheritance 

# 1 - Single Inheritance - ( one parent -> one child )
# 2- Multilevel inheritance - (... grandfather -> father -> child ....)
# 3 - Hierarchical inheritance - ( one parent -> multipal child )
# 4- Multipal inhritance  - ( multipal parent -> one child )
# 5 - Hybrid inheritance - ( this can have any of these inheritance above )

# Multileve inheritance -
class User :
    def __init__(self):
        self.name = ''

    def login(self):
        print('login')

class SuperAdmin(User) :
    def __init__(self):
        self.name = ''

    def signup(self):
        print('signup')

    print('inside super admin')
    

class Admin(SuperAdmin):
    def __init__(self,name):
        self.name = name
    print('inside admin')
    

superad = SuperAdmin()
superad.login()

ad = Admin('john')
ad.signup()
