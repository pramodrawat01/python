# # # Write a Python function that takes a list and returns a new list with unique elements of the first list.
# def unique_ele (l) :
#     new_list = []
    

#     for i in l :
#         # use membership operators whenever required
#         if i not in new_list : 
#             new_list.append(i)
        

#     print("new list " ,new_list)
#     return new_list

# sorted_list = unique_ele([4,2,4,2,5,1,5,5,2,6])
# print(sorted_list)

# -------------------------------------------------------------------------------------------------------------------------------------

#Problem-2: Write a Python function that accepts a hyphen-separated sequence of words as parameter and returns 
# the words in a hyphen-separated sequence after sorting them alphabetically.

# def separate (s) :
#     new_string = s.split("-")
#     new_string.sort()
#     return new_string


# print(separate("red-yellow-green-black-white"))


# -------------------------------------------------------------------------------------------------------------------------------------
# Problem 3: Write a Python function that accepts a string and calculate 
# the number of upper case letters and lower case letters.
# def calc (s) :
#     upper = 0
#     lower = 0
#     print(s)
#     for i in s :
#         # if i == " " : 
#         #     continue  # skips white spaces
#         # if i == i.upper() :
#         #     upper += 1
#         # else :
#         #     lower +=1
#         if i.isupper() : 
#             upper += 1
#         elif i.islower() :
#             lower += 1
#     print("upper : ", upper,)
#     print('lower : ', lower)
#     print(s)
#     return None

# calc('This is now the joke to do perfor A deficult Task')


# -------------------------------------------------------------------------------------------------------------------------------------
# Problem 4: Write a Python program to print the even numbers from a given list.
# Sample List : [1, 2, 3, 4, 5, 6, 7, 8, 9]
# Expected Result : [2, 4, 6, 8]

# def evenNum(l) : 
#     for i in l :
#         if i % 2 == 0 :
#             print(i)

#     return None

# evenNum([2,4,15,5,3,6,7,3,6])






# -------------------------------------------------------------------------------------------------------------------------------------
# Problem 5: Write a Python function to check whether a number is perfect or not.
# A Perfect number is a number that is half the sum of all of its positive divisors (including itself).
# eg- 6 = 1+2+3+6 / 2  ( all the posotive devisior )
# perfect numbers - 6, 28 , 496, 8128.........


# def checkPerfectNumber( num ) :
#     sum = 0
#     for i in range(1, num+1) :
#         if num % i == 0 :
#             sum += i  

#     # check number is perfect or not
#     if sum/2 == num :
#         return True
#     else : return False

# print(checkPerfectNumber(496))





# -------------------------------------------------------------------------------------------------------------------------------------
#Problem-6: Write a Python function to concatenate any no of dictionaries to create a new one.
# Sample Dictionary :
# dic1={1:10, 2:20}
# dic2={3:30, 4:40}
# dic3={5:50,6:60}
# Expected Result : {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

# dic1={1:10, 2:20, 3:330}
# dic2={3:30, 4:40}
# dic3={5:50,6:60}

# def createDist(*args):
#     new_dect = {}
#     for i in args :
#         new_dect.update(i.items())

#     return new_dect

# print( "one combined dectionary : " , createDist(dic1,dic2, dic3))





# -------------------------------------------------------------------------------------------------------------------------------------
# Problem-7 Write a python function that accepts a string as input and returns the word with most occurence.
# Input: hello how are you i am fine thank you
# output : you - 2

# def mostOccurence(s) :
#     new_str = s.split(" ")
#     mostOccu = new_str[0]
#     countMostOccu = 0

#     for i in new_str :
#         count = 0
#         for j in new_str :
#             if j == i :
#                 count += 1

#             if count > countMostOccu :
#                 mostOccu = j
#                 countMostOccu = count
                            

#     return f"{mostOccu} - {countMostOccu}"
    
# print(mostOccurence('i know you i he she i i she she she she'))




# -------------------------------------------------------------------------------------------------------------------------------------
#Problem-8 Write a python function that receives a list of integers and prints out a histogram of bin size 10
# Input:
# [13,42,15,37,22,39,41,50]
# Output:
# {11-20:2,21-30:1,31-40:2,41-50:3}


def printHistogram(l) :
    print(l)
    histo = {}
    min_num = min(l)
    max_num = max(l)
   
    min_range = (min_num // 10) * 10 + 1
    max_range = min_range + 9

    while min_range <= max_num :
        count = 0

        for i in l :
            if min_range <= i <= max_range :
                count += 1

        histo[ min_range, max_range] = count

        min_range += 10
        max_range += 10

    print(histo)


printHistogram([13,42,15,37,22,39,41,50, 98])