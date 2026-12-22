# Q1:Count number of instances of a class created in Python?
# Example: Say Car is any class.

# maruti = Car()
# bmw = Car()
# honda = Car()
# So after creating above instances. We want to count how many instances are created of Car class.

# For above example no of instances = 3.

# Write a program for above problem.

# class Car : 

#     #& static variable
#     count = 0

#     def __init__(self, carColor):
#         self.color = carColor
#         Car.count += 1

# maruti = Car('red')
# tata = Car('black')
# ford = Car('blue')

# print('number of objects create by class "Car" are :  ', Car.count)




#? --------------------------------------------------QUESTION 02----------------------------------------------
# Q-2: Create a deck of cards class. Internally, the deck of cards should use another class, a card class. Your requirements are:
# The Deck class should have a deal method to deal a single card from the deck
# After a card is dealt, it is removed from the deck.
# There should be a shuffle method which makes sure the deck of cards has all 52 cards and then rearranges them randomly.
# The Card class should have a suit (Hearts, Diamonds, Clubs, Spades) and a value (A,2,3,4,5,6,7,8,9,10,J,Q,K)
# Deck Class

# It is class of all possible cards in a deck. Total 52 cards.
# Methods - deal() it will take out one card from the deck of cards.
# Deck of cards should get shuffeled while creating the deck object.
# no of cards remaining in deck - <number> should dsiplay on printing any deck object.
# Card class

# It is a class of card
# Atrributes - suit and value
# <suit> of <value> should dsiplay on printing any card object.

# composition - one class uses objects of another class as its internal components.


# import random

# class Card :
#     def __init__(self, suit,value):
#         self.suit = suit
#         self.value = value

#     def __str__(self):
#         return "{} of {}".format(self.suit, self.value)


# class Deck:
#     def __init__(self):
#         self.suits = ['Heart', 'Spades', 'Dimands', 'Clubs']
#         self.cards = ['A',2,3,4,5,6,7,8,9,10,'j','Q','k']
#         self.allCards = []
        
#         self.shuffle()

#     def __str__(self):
#         return "No of cards in deck - {}".format(len(self.allCards))
    
#     def shuffle(self):
#         self.allCards = []
#         for suit in self.suits:
#             for value in self.cards :
#                 self.allCards.append(Card(suit,value))
#         random.shuffle(self.allCards)

#     def deal(self):
#         if len(self.allCards) == 0 :
#             return None
#         return self.allCards.pop()
    


# # card1 = Card('Heart', 'A')
# # print(card1)

# deck = Deck()
# print(deck)

# dealt_card = deck.deal()
# print(dealt_card)
# print(deck)
# dealt2=deck.deal()
# print(dealt2)
# print(deck)

# deck.shuffle()
# print('after shuffleling \n', deck)


#?-----------------------------------------------QUESTION 03--------------------------------------
# Q-3: Find the area of a rectangle.
# Approach:

# The class name should be Rectangle.
# The constructor should accept two parameters length and height but you can't pass the values directly to it while creating the constructor. E.g., rectangle = Rectangle(length=10, height=8) <-- you can't do that while creating the instances.
# Create a method called area() which has no parameters.
# Create a method called is_square() which also has no parameters. Return True if the rectangle is a square otherwise return False.
# If you are using a if-else block inside the is_square() method, then use the one-linear syntax.

# class Rectangle :

#     #static variable
#     length = 8
#     height=8
#     def __init__(self):
#         self.length = Rectangle.length
#         self.height = Rectangle.height

#     # static method
#     def area():
#         return Rectangle.length * Rectangle.height

#     def is_square() :
#         return True if  Rectangle.length == Rectangle.height else False

    
# rect = Rectangle()

# print(Rectangle.area())
# print(Rectangle.is_square())



#?--------------------------------------QUESTION -04---------------------------------------
# Q-4: Problem 4
# Statement: Write a program that uses datetime module within a class. Enter manufacturing date and expiry date of the product. 
# The program must display the years, months and days that are left for expiry.

from datetime import date 
from datetime import datetime

class Expiry :

    def __init__(self, mfg, exp):
        self.manufacturing = datetime.strptime(mfg, "%Y-%m-%d").date()
        self.expiry = datetime.strptime(exp, "%Y-%m-%d").date()

    def check_expiry(self):
        print(date.today())
        # return datetime.date
        print(self.manufacturing)
        today = date.today()
        if self.expiry < date.today() :

            # product is already expired so calculate the expired days
            return
        else :
            #check for how many days left before expiry
            totalDays = self.expiry - date.today()
            year = self.expiry.year - today.year
            months = self.expiry.month - today.month
            days= self.expiry.day - today.day
            print("total days : ", totalDays)
            print(year, "Year", months , "Month", days, "days")

product = Expiry('2026-05-13', '2027-04-13')
product.check_expiry()