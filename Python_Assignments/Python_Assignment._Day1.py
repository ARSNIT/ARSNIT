#Check whether a person is eligible for voting and has valid registration.
name = "Arti"
age = 20
print(name == "Arti" and age == 20)

#Check whether a day is Saturday or Sunday
day = "Saturday"
week = 7
print(day == "Saturday" or week == 6)


#Check whether a number is between 10 and 100.
number = 50
print(number > 10 and number < 100)
print(not number == 10)
print(not number == 40)
print(number <=10 or number >100)
print(not number == 50) 
print(number < 10 and number > 100)


#Check whether a student passed in both Maths and Science.
maths = 75
science = 80
if(maths >=30 and science == 80):
    print("Student passed in both Maths and science")
elif(maths < 30 or science >= 50):
    print("Student is passed in either maths or science")
else:
    print("Student faile in both maths and science")

#Check whether a number is not equal to zero
number = 5
print(not number == 0)
print(not number == 5)

#Create a login system using username and password.
username = "Arti"
password = "Straw12345"

input1 = input("Enter a username: ")
input2 = input("Enter a password: ")

if(input1 == username and input2 == password):
    print("Login successful")
elif(not input1 == username and input2 == password):
    print("Invalid username or password")
else:
    print("Invalid login details")


#Check whether a customer is eligible for a discount based on membership or purchase amount.
membership = True
purchase_amount = 120
print(not membership and purchase_amount < 120)
print(not membership or purchase_amount < 120)
print(not membership or purchase_amount <= 120)
print(membership and purchase_amount == 120)


