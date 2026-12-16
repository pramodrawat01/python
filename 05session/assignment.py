# # Join Tuples if similar initial element
# test_list = [(5, 6), (5, 7), (5, 8), (6, 10), (7, 13)] 

# result_list = []
# for i in test_list :

#     inni = i[0]
#     # print(test_list.index(i))
#     for j in range(test_list.index(i), len(test_list)) : 
#         # print('ttt',test_list[j][0])
#         newTpl = ()
#         if inni == test_list[j][0] : 
#             newTpl = i + test_list[j]
#             result_list.append(newTpl)


# print(result_list)




#        ------------2 ---------------------
# Shortlist Students for a Job role
# Ask user to input students record and store in tuples for each record. Then Ask user to input three things he wants in the candidate- Primary Skill, Higher Education, Year of Graduation.

# Show every students record in form of tuples if matches all required criteria.

# It is assumed that there will be only one primry skill.

# If no such candidate found, print No such candidate
# Enter No of records- 2
# Enter Details of student-1
# Enter Student name- Manohar
# Enter Higher Education- B.Tech
# Enter Primary Skill- Python
# Enter Year of Graduation- 2022
# Enter Details of student-2
# Enter Student name- Ponian
# Enter Higher Education- B.Sc.
# Enter Primary Skill- C++
# Enter Year of Graduation- 2020

# Enter Job Role Requirement
# Enter Skill- Python
# Enter Higher Education- B.Tech
# Enter Year of Graduation- 2022

# no_of_records = int( input('Enter no of records '))
# student_data = []
# for i in range(1, no_of_records + 1) : 
#     print("Enter details of student - ", i)
#     s_name = input('enter student name - ')
#     s_higher_edu = input("enter higher education - ")
#     s_skill = input('enter 1 skill : ')
#     s_grad_year  = input('enter year of graduation : ')
#     student_data.append((s_name, s_higher_edu, s_skill, s_grad_year))

# print(student_data)

# print("enter jor role requirements -")
# req_skill = input('enter skill - ')
# req_h_edu = input('enter higher education - ')
# req_year_of_gradu = input("enter year of graducation - ")

# matched_std = 0
# for i in student_data : 
#     if i[1] == req_h_edu and i[2] == req_skill and i[3] == req_year_of_gradu :
#         print()
#         print('shortlisted students - ')
#         print(i)
#         matched_std += 1

# if matched_std == 0 :
#     print("NO such candidate")

# # print(student_data)




# SETS
 # 1-----------------------------------------
# #Write a program to find set of common elements in three lists using sets.
# ar1 = [1, 5, 10, 20, 40, 80]
# ar2 = [6, 7, 20, 80, 100]
# ar3 = [3, 4, 15, 20, 30, 70, 80, 120]

# print(list[set(ar1) & set(ar2) & set(ar3)])


# 2- --------------------------------------------------
#  Write a program to count unique number of vowels using sets in a given string. 
# Lowercase and upercase vowels will be taken as different.'
# eg - Str1 = "hands-on data science mentorship progrAm with live classes at affordable fee only on CampusX"

# # use of membership operator
# vows = []
# str1 = input('enter a string : ')
# for i in str1 : 
#     if i in 'aeiou' or i in 'AEIOU' :
#         if i not in vows :
#                 vows.append(i)
# print(vows)

# print('no of unique vowels : ', len(vows))




