### que1

# class bankacccount:
#     def __init__(self):
#         self.__balance = 10000
#     def deposit(self,amount):
#         self.__balance += amount
#         print("newbalance", self.__balance)
#     def withdraw(self,amount):
#         if amount > self.__balance:
#             print('insufficient balance')
#         else:
#             self.__balance -= amount
#             print('balance ', self.__balance)
#     def get_Balance(self):
#         print("balnce", self.__balance)

# acc = bankacccount()
# acc.deposit(5000)
# acc.withdraw(1000)
# acc.get_Balance()

###QUE2

# class person:
#     def walk(self):
#         print("person walks")

#     def talk(self):
#         print("person talks")

# class teacher(person):
#     def teach(self):
#         print('teacher teaches')

# class student(person):
#     def study(self):
#         print('students are studying')

# t = teacher()
# s = student()

# t.talk()
# t.walk()
# t.teach()

# s.walk()
# s.talk()
# s.study()


###qu4

# class InvalidAgeError(Exception):
#     pass
# class InvalidMarksError(Exception):
#     pass

# try:
#     name = input("enter ur name ")
#     age = int(input("enter ur age "))
#     marks = int(input('enter ur marks'))

#     if age < 15 or age > 30:
#         raise InvalidAgeError('invalid age')
#     if marks < 0 or marks > 100:
#         raise InvalidMarksError('invalid mark')
    
# except InvalidAgeError as e:
#     print(e)
# except InvalidMarksError as e:
#     print(e)
# except ValueError:
#     print("invalid value")

# finally:
#     print('reqisterd')


###que 5
# filename = input("Enter file name: ")

# file = open(filename, "r")
# data = file.read()

# if data == "":
#     print("File is empty!")
# else:
#     print("Total lines:", len(data.split("\n")))

# file.close()

###Que6

# try:
#     filename = input("Enter file name: ")

#     with open(filename, "r") as file:
#         data = file.read()

#         if data == "":
#             print("File is empty!")
#         else:
#             print("Total lines:", len(data.split("\n")))

# except FileNotFoundError:
#     print("File does not exist!")

# finally:
#     print("Operation complete!")



###que 7

# students = {"Rahul", "Aman", "Priya", "Neha", "Rahul", "Aman"}
# print(students)

# students.add("Riya")
# students.add("Karan")

# print(students)

# marks = {
#     "Rahul": 80,
#     "Aman": 65,
#     "Priya": 55,
#     "Neha": 90
# }

# for name, mark in marks.items():

#     if mark >= 75:
#         print(name, "- Distinction")

#     elif mark >= 60:
#         print(name, "- Pass")

#     else:
#         print(name, "- Fail")



###que 8
# import os

# file = open("employees.txt", "w")
# file.write("Rahul - 30000\n")
# file.write("Aman - 35000\n")
# file.write("Priya - 40000\n")
# file.write("Neha - 45000\n")
# file.write("Riya - 50000\n")
# file.close()

# file = open("employees.txt", "r")
# print(file.read())
# file.close()

# file = open("employees.txt", "a")
# file.write("Karan - 55000\n")
# file.write("Anjali - 60000\n")
# file.close()

# file = open("employees.txt", "r")
# print(file.read())
# file.close()

# if os.path.exists("employees.txt"):
#     print("File exists")
#     os.remove("employees.txt")
#     print("File deleted")
# else:
#     print("File does not exist")

###QUE 9
# import json

# students = [
#     {"name": "Rahul", "age": 20, "city": "Delhi", "course": "Python", "marks": 85},
#     {"name": "Aman", "age": 21, "city": "Mumbai", "course": "Java", "marks": 65},
#     {"name": "Priya", "age": 19, "city": "Pune", "course": "C++", "marks": 90},
#     {"name": "Neha", "age": 22, "city": "Indore", "course": "AI", "marks": 75}
# ]

# with open("students.json", "w") as file:
#     json.dump(students, file, indent=4)

# with open("students.json", "r") as file:
#     data = json.load(file)

# for student in data:
#     if student["marks"] > 70:
#         print(student)

# print("Total students:", len(data))



###que 10
import requests
import json

try:
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)

    if response.status_code == 200:
        users = response.json()

        for user in users:
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("Phone:", user["phone"])
            print()

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Total users fetched:", len(users))

    else:
        print("Failed to fetch data")

except Exception as e:
    print("Error:", e)