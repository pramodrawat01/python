# Q6:- Write a program that will tell the number of dogs and chicken are there when the user will provide the value of total heads and legs.
# For example: Input: heads -> 4 legs -> 12
# Output: dogs -> 2 chicken -> 2


heads = int(input('enter the numbers of heads  : '))
legs = int(input("enter how many legs : "))

dogs = 0
chickens = 0

for i in range(1, int(legs / 2) + 1) : 
    if heads >= 1 and legs >= 4: 
        dogs += 1
        heads -= 1
        legs -= 4
    if heads >= 1 and legs >= 2 : 
        chickens += 1
        heads -= 1
        legs -= 2

print("chicknes : ", chickens)
print("dogs : ", dogs)