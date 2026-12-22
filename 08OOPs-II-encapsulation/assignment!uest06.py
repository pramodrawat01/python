# Q-6: Ice-Cream Scoops and Bowl shop
# Create a class Scoop which has one public property flavor and one private proptery price. Take flavor values during object creation.

# Create a class Bowl with private prperty scoop_list which will have list of scoopd object.

# Create a method add_scoops in Bowl class which will add any no of Scoop objects given as parameter and store it in scoops_list.

# Make getter and setter method for price property.

# Make a method display to display flavour and price of each Scoop in scoop_list and print total price of the bowl by adding all flavour scoops prices.

# Make a method sold in both Scoop class and Bowl class to print no of quantity sold.

# solution :::::::::::::::::::::::::::
#? example parameters - 
#? choco = Scoop('chocolate')
#? print(choco)
#? choco.set_price(100)

#? berry = Scoop('berry')
#? berry.set_price(120)
#? print(berry)

#? vanilla = Scoop('vanilla')
#? vanilla.set_price(150)

#? bowl = Bowl()

#? bowl.add_scoops(choco) # Giving one parameter
#? bowl.add_scoops(berry, vanilla) # Multiple
#? # add_scoops should handle both scenerios

#? print(bowl)

#? bowl.display()

#? Scoop.sold()
#? Bowl.sold()

#? Output

#? Flavor - chocolate Price - None
#? Flavor - berry Price - 120
#? chocolate
#? berry
#? vanilla
#? Dsiplaying Bowl
#? Flavor - chocolate Price - 100
#? Flavor - berry Price - 120
#? Flavor - vanilla Price - 150
#? Price of Bowl - 370
#? 3 scoops sold
#? 1 bowls sold





class Scoop :
    #sold quantity
    sold_qty = 0
    def __init__(self, flavor, qty = 1):
        self.flavor = flavor
        self.__price = None
        self.no_of_scoop = qty 
        Scoop.sold_qty += 1
        
    def __str__(self):
        return 'flavor : {}, No of scoops : {}, price : {}'.format(self.flavor, self.no_of_scoop, self.__price)

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if isinstance(price, int):
            self.__price = price
        else : 
            return False

    def sold():
        print(Scoop.sold_qty, " scoop sold")
        
    

class Bowl:

    # static attribute / class attribute
    sold_qty = 0

    def __init__(self, max_scoop = 3):
        self.__scoop_list = []
        self.max_scoop = max_scoop
        Bowl.sold_qty += 1

    def __str__(self):
        for scoop in self.__scoop_list:
            print(scoop.flavor)
        return ''

    def add_scoops(self, *args):
        for i in args :
            if len(self.__scoop_list) >= 3 :
                print('Bowl is Full')
                return
            else :
                if i.no_of_scoop > 1 :
                    for j in range(0, i.no_of_scoop) :
                        if len(self.__scoop_list) < 3 :
                            self.__scoop_list.append(i)
                        else :
                            print("Bowl is Full")
                            return
                else :
                    self.__scoop_list.append(i)
                print(i.flavor, ' added')
        
    def get_scoop_list(self):
        return self.__scoop_list


    def display(self):
        total_price = 0
        seen_flavors = set()
        for i in self.__scoop_list:
            if i.flavor not in seen_flavors :
                print('flavor - ', i.flavor, 'no. of scoops - ', 'i.no_of_scoop, i couldnt find this correctly ' ', price - ',i.get_price())
                seen_flavors.add(i.flavor)
            total_price += i.get_price()
        print('total price of bowl is ', total_price)
        # print('no of pices in bowl are - ', len(self.__scoop_list))
        
    # def sale(self, flavor):
    #     for scoop in self.__scoop_list :
    #         if scoop.flavor == flavor :
    #             print('sold 1 piece of ', flavor)
    #             self.sold()
    #             self.__scoop_list.remove(scoop) 

    def sold():
        print(Bowl.sold_qty, " bowls sold")



choco = Scoop('chocolate')
choco.set_price(70)
print(choco)

berry = Scoop('strawberry', 2)
berry.set_price(90)
print(berry)

vanilla = Scoop('vanilla')
vanilla.set_price(120)
print(vanilla)

rasmalai = Scoop('rasmalai', 4)
rasmalai.set_price(200)
print(rasmalai)
          

bowl = Bowl()
bowl.add_scoops(choco)
bowl.add_scoops(rasmalai)
bowl.add_scoops(berry, vanilla)


# print(bowl)
bowl.display()
print('\n')

bowl2 = Bowl(2)
bowl2.add_scoops(berry)
bowl2.add_scoops(rasmalai)

bowl2.display()
Bowl.sold()
# Scoop.sold()
# Bowl.sold()




#!-----------------------------------------------------------------------------------------
#!-----------------------------------------------------------------------------------------

# Q-7:Ice-Cream Bowl continue..
# Making advancement in the above classes. Scoop and Bowl

# Introduce a property max_scoops in Bowl class to signify maximum scoops that a bowl can have, exceeding that it will display Bowl is full. Take default value as 3.

# no_of_scoop in Scoop class with default value of 1

# Print <flavour> added with every scoop added.

# solution ::::::::::::::::::