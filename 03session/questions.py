#nested loops - loop inside loop 
# print all pairs from 1 to 4

# for i in range(1,5) : 
#     for j in range (1,5)  : 
#         print("(", i, j, ")")


# patterns questions
# star pattern
# rows = int (input("enter rows"))

# for i in range(1, rows+1) : 
#     for j in range(1, i+1) : 
#         print('*', end="")

#     print()



# number pattern

# rows = int(input('enter number of rows : '))

# for i in range(1, rows+1) : 
#     for j in range(1, i + 1) : 
#         print(j, end = "")
#     for k in range(i-1, 0, -1) : 
#         print(k , end = "")
#     print()




# loop control statements
# break  - break code flow  
# continue - skips the iteration
# pass - 


# lower = 3
# upper = 57
# for i in range(lower, upper + 1) :
#     isPrime = True
#     for j in range(2, i) : 
#         if i % j == 0 :
#             isPrime = False
#     if isPrime : 
#         print(i)


# lower = 3
# upper = 57
# for i in range(lower, upper + 1) :
    
#     for j in range(2, i) : 
#         if i % j == 0 :
#             break
#     else :  
#         print(i)


# s = 'hello world'
# print(s[5::-1])


# indexing 
# positive indexing and negative indexing
# s = 'hello world'
# print(s[4])


# # slicing
# print(s[1 : 5 : 2])