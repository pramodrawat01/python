# Q-5: Problem 5
# Statement: A university wants to automate their admission process. Students are admitted based on the marks scored in the qualifying exam. A student is identified by student id, age and marks in qualifying exam. Data are valid, if:

# Age is greater than 20
# Marks is between 0 and 100 (both inclusive)
# A student qualifies for admission, if

# Age and marks are valid and
# Marks is 65 or more
# Write a python program to represent the students seeking admission in the university. The details of student class are given below.

# solution :::::::::::::::::::::
class Student :

    def __init__(self):
        self.__student_id = None
        self.__marks = None
        self.__age = None

    def get_student_id (self):
        return self.__student_id

    def get_marks(self):
        return self.__marks

    def get_age(self):
        return self.__age

    def set_student_id(self, id):
        self.__student_id = id

    def set_marks(self, makrs):
        self.__marks = makrs

    def set_age(self, age):
        self.__age = age

    def validate_age(self, age):
        if age > 20 :
            return True
        else : False

    def validate_marks(self, marks):
        if 0 < marks < 100 :
            return True
        else : False

    def check_qualification(self):
        if self.validate_age(self.__age) and self.validate_marks(self.__marks) :
            if self.__marks > 65 :
                return True
            else :return False
        return False


    

s1 = Student()
s1.set_student_id(929002)
s1.set_age(23)
s1.set_marks(73)

print("student id : ", s1.get_student_id())
print("student age : ", s1.get_age())
print("student marks : ", s1.get_marks())

isQualified = s1.check_qualification()
print("Am I qualified for the admitioun ? ", isQualified)