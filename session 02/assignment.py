# Problem 1: Write a program that will give you in hand monthly salary after deduction on CTC - HRA(10%), DA(5%), PF(3%) and taxes deduction as below:

# Salary(Lakhs) : Tax(%)

# Below 5 : 0%
# 5-10 : 10%
# 10-20 : 20%
# aboove 20 : 30%

ctc = int(input('enter your ctc in lpa'))
tax = 0
if ctc < 500000 : 
    tax = 0
elif 500000 < ctc <= 1000000 : 
    tax = 10
elif 1000000 < ctc < 2000000 : 
    tax = 20
else : 
    tax = 30

print("tax u pay : ", tax, "%")

# the deduction is hra + da + pf
deduction = 10 + 5 + 3 + tax
print("allowence + tax : ", deduction)
inhand_Annual = ctc - (deduction / 100 ) * ctc
monthly_inHand = inhand_Annual / 12

print("this is your in Hand salary : ", inhand_Annual)
print("this is your monthly in Hand salary : ", monthly_inHand)


