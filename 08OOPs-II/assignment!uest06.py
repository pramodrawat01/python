# Q-6: Ice-Cream Scoops and Bowl shop
# Create a class Scoop which has one public property flavor and one private proptery price. Take flavor values during object creation.

# Create a class Bowl with private prperty scoop_list which will have list of scoopd object.

# Create a method add_scoops in Bowl class which will add any no of Scoop objects given as parameter and store it in scoops_list.

# Make getter and setter method for price property.

# Make a method display to display flavour and price of each Scoop in scoop_list and print total price of the bowl by adding all flavour scoops prices.

# Make a method sold in both Scoop class and Bowl class to print no of quantity sold.

# solution :::::::::::::::::::::::::::


# Q-7:Ice-Cream Bowl continue..
# Making advancement in the above classes. Scoop and Bowl

# Introduce a property max_scoops in Bowl class to signify maximum scoops that a bowl can have, exceeding that it will display Bowl is full. Take default value as 3.

# no_of_scoop in Scoop class with default value of 1

# Print <flavour> added with every scoop added.

# solution ::::::::::::::::::


class Scoop :

    def __init__(self, flavor):
        self.flavor = flavor
        self.__price = 0
        

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if isinstance(price, int):
            self.__price = price
        else : 
            return False

    def sold(self):
        return

    
        
    

class Bowl:

    # static attribute / class attribute
    sold_qty = 0

    def __init__(self):
        self.__scoop_list = []

    def set_scoop_list(self, scoop):
        self.__scoop_list.append(scoop)

    def get_scoop_list(self):
        return self.__scoop_list

    def add_scoops(self, *args):
        for i in args :
            self.__scoop_list.append(i)

    def display(self):
        total_price = 0
        for i in self.__scoop_list:
            print('flavor - ', i.flavor)
            print('price - ',i.get_price())
            total_price += i.get_price()
        print('total price of bowl is ', total_price)
        print('no of pices in bowl are - ', len(self.__scoop_list))
        
    def sale(self, flavor):
        for scoop in self.__scoop_list :
            if scoop.flavor == flavor :
                print('sold 1 piece of ', flavor)
                self.sold()
                self.__scoop_list.remove(scoop) 

    def sold(self):
        Bowl.sold_qty += 1
            


b1 = Bowl()

s1 = Scoop('rusmalai')
s1.set_price(20)

s2 = Scoop('vanilla')
s2.set_price(30)

b1.add_scoops(s1,s2)


print(b1.get_scoop_list())
scoopList = b1.get_scoop_list()
# for i in scoopList:
#     print(i.flavor)


b1.display()

print('total sold pices are :', Bowl.sold_qty)

print('\n user purchased an icecreem')
b1.sale('vanilla')
print('total sold pices are :', Bowl.sold_qty)
b1.display()



