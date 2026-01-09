# file=open("string.txt","w")
# data=("Java is an extremely transferable programming"
# " language used across platforms and different types of"
# " devices, from smartphones to smart TVs. It's used for "
# "creating mobile and web apps, enterprise software, Internet of"
# " Things (IoT) devices, gaming, big data, distributed, and cloud-based"
# " applications among other types.")
# file.write(data)
# file.close()

# file=open("string.txt","a")
# file.close()

# class project:
#     def __init__(self):  
#         self.projectname = "Project Name=work of Ai and ML"
#         self.__password = "Password=8881212" 
#         self._budget = "Budget=10 cr" 

#     def showdata(self):
#         print(self.__password) 



# d = project()
# print(d.projectname)
# print(d._budget)
# d.showdata()


# class team_a(project):
#     pass


# t = team_a()
# print(t._budget)
# print(team_a.__dict__)
# print(team_a.__doc__)
# print(team_a.__name__)
# print(team_a.__module__)

# def function(a,b):
#     print(a+b)
# num1=int(input("enter the value of a:"))
# num2=int(input("enter the value of b:"))
# function(num1,num2)

# import math
# squre_root=math.sqrt(4)
# print("squre root of 4 is:",squre_root)
# print("squre root of 9 is:",math.sqrt(9))
# power=pow(2,3)
# print("2 to the power 3 is:",power)

# class student:
#     def __init__(self,phy,chem,math):
#         self.phy=phy
#         self.chem=chem
#         self.math=math
#         self.percentage=str((self.phy+self.chem+self.math)/3)+"%"
         
#         @property
#         def percentage(self):
#             return str((self.phy+self.chem+self.math)/3)+"%"

# s1=student(98,89,78)
# print(s1.percentage) 

# s1.phy=78
# print(s1.percentage)


# def addition(x,z):
#     return x+z
# def subtraction(x,z):
#     return x-z
# def multiplation(x,z):
#     return x*z
# def division(x,z):
#     return x/z
# print([1,2,3]+[4,5,6])
# print(type(34.89))
# print(type(SyntaxWarning))

#using dunder function(oops)
# class complex:
#     def __init__(self,real,imag):
#         self.real=real
#         self.imag=imag

#     def showNumber(self):
#         print(self.real,"i +",self.imag,"j")

#     def __add__(self,num2):
#         newReal=self.real+num2.real
#         newImag=self.imag+num2.imag
#         return complex(newReal,newImag)
    
#     def __sub__(self,num2):
#         newReal=self.real-num2.real
#         newImag=self.imag-num2.imag
#         return complex(newReal,newImag)


# num1=complex(4,5)
# num1.showNumber()

# num2=complex(99,89)
# num2 .showNumber()

# num3=num1+num2
# num3.showNumber()

# num3=num1-num2
# num3.showNumber()

#exmple
# class circle():
#     def __init__(self,radius):
#         self.radius=radius

#     def area(self):
#         return (22/7)*self.radius**2

#     def perimeter(self):
#         return 2*(22/7)*self.radius
        
# c1=circle(98)
# print(c1.area())
# print(c1.perimeter())

# class employee():
#     def __init__(self,role,department,salary):
#         self.role=role
#         self.department=department
#         self.salary=salary

#     def showInfo(self):
#         print("role=",self.role,self.department,self.salary)
    
# class Engineer(employee):
#     def __init__(self,name,age):
#             self.name=name
#             self.age=age
#             super().__init__("engeineer","IT","132500")


# engg1=Engineer("Ravi singh",20)
# engg1.showInfo()

#MODEULE QUSTION 
# def additon(x,y):
#     return x+y
# def subtraction(x,y):
#     return x-y
# def multiplication(x,y):
#     return x*y
# def division(x,y):
#     return x/y

# import numpy as np
# arr=np.array([1,2,3,4,5])
# print(arr)

# import numpy as np
# arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
# print(arr)


# import panda as pd
# import numpy as py
# info=np.array(['R','A','Y','S','T','E'])
# a=pd.Series(info)
# print(a)

# import panda as pd
# import numpy as np 

# info = np.array(['R', 'A', 'Y', 'S', 'T', 'E'])
# a = pd.Series(info)
# print(a)

#Graphs
# import matplotlib.pyplot as plt
# import numpy as np

# xpoints=np.array([0,100])
# ypoints=np.array([0,1000])

# plt.plot(xpoints,ypoints)
# plt.show()

# info1=input("name: ")
# info2=input("age:")

#Illustrate a program in python to print the sum of first and last digit of a five digit number.
# number=int(input("ente the five digit number:"))
# last_digit=number%10
# first_digit=number//10000
# sum_digits=first_digit+last_digit
# print("sum of first digit and last digit is:",sum_digits)

#1.Write a program to compute distance between two points accepted from the user.
# x1=int(input("enter the value of x1:"))
# x2=int(input("enter the value of x2:"))
# y1=int(input("enter the value of y1:"))
# y2=int(input("enter the value of y2:"))
# distance=(x2-x1)**2+(y2-y1)**2
# result=distance**0.5
# print("Distance between two point is:",result)
                         #or
# import math
# x1=int(input("enter the value of x1:"))
# x2=int(input("enter the value of x2:"))
# y1=int(input("enter the value of y1:"))
# y2=int(input("enter the value of y2:"))
# distance=math.sqrt((x2-x1)**2+(y2-y1)**2 )  
# print("the distance between two point is:",distance)    

#2.Write a program to calculate the area of a triangle. 
# base=int(input("enter the value of base:"))
# hight=int(input("enter the hight:"))
# area_of_trangle=0.5*base*hight
# print("area of trangle is:",area_of_trangle)    

# 3.An ATM contains Indian Currency notes of 100,200,500 and 2000.
# Write a python program which calculates and displays the minimum
# number of notes required to be dispensed to meet the user’s requirement.
# amount=int(input("enter the amount to withdraw:"))
# if amount%100!=0:
#     print("Amount should be multiple of 100")
# else:
#     notes_2000=amount//2000
#     amount=amount%2000

#     notes_500=amount//500
#     amount=amount%500

#     notes_200=amount//200
#     amount=amount%200

#     notes_100=amount//100
#     amount=amount%100
# print("Minimum number of notes requred")
# if notes_2000:
#      print("2000 notes:",notes_2000)
# if notes_500:
#      print("500 notes:",notes_500)     
# if notes_200:
#      print("200 notes:",notes_200)
# if notes_100:
#      print("100 notes:",notes_100)

#Linear search
# def linear_search(key,arr):
#     for i in range(len(arr)):
#         if arr[i]==key:
#             return i
#     return -1
# arr=[10,20,30,40,50]
# key=int(input("enter the element to search:"))

# index=linear_search(key,arr)
# if index!=-1:
#     print(f"element found at index {index}")
# else:
#     print("element not found")    

#1.Python program to create a function that takes a list and returns the largest number in it.
# def find_largest(numbers):
#     return max(numbers)
# print("The max number is:",find_largest([10,20,30,40,50]))


# 2.Python program to create a class BankAccount with private attributes __balance and methods to deposit, withdraw, and get balance.
# class BankAccount:
#     def __init__(self, balance=0):
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Insufficient funds")

#     def get_balance(self):
#         return self.__balance

# account = BankAccount(1000)
# account.deposit(500)
# account.withdraw(200)
# print(account.get_balance())

# 3.Python program to create a function that accepts variable-length arguments using *args and returns their sum.
# def sum_numbers(*args):
#     return sum(args)
# print(sum_numbers(1,2,3,4,5))

# 4.Python program to implement multi-level inheritance: Organism → Animal → Dog. Each class should have a unique method.
# class Organism:
#     def breathe(self):
#         print("Breathing...")

# class Animal(Organism):
#     def move(self):
#         print("Moving...")

# class Dog(Animal):
#     def bark(self):
#         print("Barking...")

# d = Dog()
# d.breathe()
# d.move()
# d.bark()
# 5.Python program to create a function that accepts keyword arguments using **kwargs and prints them.
# def print_info(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")
# print_info(Name="Ravi singh",Age=20,city="kanpur")

# 6.. Python program to create  a class Calculator that can perform addition, subtraction, multiplication, and division.
# class Calculator:
#     def add(self, a, b):
#         return a + b
#     def subtract(self, a, b):
#         return a - b
#     def multiply(self, a, b):
#         return a * b
#     def divide(self, a, b):
#         if b != 0:
#             return a / b
#         else:
#             return "Cannot divide by zero"

# calc = Calculator()
# print(calc.add(5, 3))
# print(calc.divide(10, 2))
# 7.Python program to create a function that counts how many vowels are in a given string.
# def count_vowels(s):
#     count=0
#     for char in s.lower():
#         if char in 'aeiou':
#             count+=1
#     return count
# print(count_vowels("aeiouaeiou"))        
# 8.Python program to design a class Student with a constructor that accepts roll number, name, and marks. Add a method to print the result.
# class student:
#     def __init__(self,roll,name ,marks):
#         self.roll =roll 
#         self.name=name
#         self.marks=marks
#     def print_result(self):
#         print(f"Roll number={self.roll},Name={self.name},marks={self.marks}")
# s1=student(101,"Ravi singh",98)
# s1.print_result()            
# 9.Python program to make a function that checks whether a string is a palindrome.
# def is_palindrome(s):
#     return s==s[::-1]
# print(is_palindrome("racecar"))
# print(is_palindrome("hello"))

# 10.Python program to create a class Rectangle with methods to compute area and perimeter.
# class rectangle():
#     def __init__(self,l,b):
#         self.l=l
#         self.b=b
#     def area_rectangle(self):
#         return self.l*self.b
#     def perimeter_rectangle(self):
#         return 2*(self.l+self.b)
# a=rectangle(5,4)
# print("area of rectangle:",a.area_rectangle()) 
# print("perimeter of rectangle:",a.perimeter_rectangle())   

# # 11.Python program to create  a function that returns both the minimum and maximum from a list.
# def find_max_min(number):
#     return max(number),min(number)
# print(find_max_min([10,20,30,40,50]))

# # 12.Python program to create a class Person with attributes name and age. Write a method display() to print the details.
# class Persion:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age 
#     def display(self):
#         print(f"Name={self.name},Age={self.age}")  
# p=Persion("Ravi",20)
# p.display()                                                                           
# # 13.Python Program to create  a function to reverse a string without using slicing ([::-1]).
# # Example: reverse("hello") → "olleh"
# def reverse_string(s):
#     result=""
#     for char in s:
#         result=char+result
#     return result
# print(reverse_string("Ravi Singh"))    

# # 14.Python Program to create a base class Animal with a method speak(). Inherit it in Dog and Cat classes and override the method.
# class Animal:
#     def speak(self):
#         print("Animal speaks")

# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")

# class Cat(Animal):
#     def speak(self):
#         print("Cat meows")

# d = Dog()
# c = Cat()
# d.speak()
# c.speak()

# # 15.Python Program to create a function that returns True if a number is prime, else False.
# # Example: is_prime(7) → True
# def prime_number(num):
#     if num<2:
#         return False
#     for i in range(2,int(num**0.5)+1):
#         return False
#     return True
# print(prime_number(7))
# print(prime_number(2))

# # 16.Python Program to create a class Employee that stores name and salary. Add a method apply_bonus() to increase salary by a given percentage.
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def apply_bonus(self, percentage):
#         self.salary += self.salary * (percentage / 100)

# emp = Employee("Rahul", 50000)
# emp.apply_bonus(10)
# print(emp.salary)

# # 17.Python Program to use filter() to get only even numbers from a list.
# numbers=[1,2,3,4,5,6,7,8]
# even_numbers=list(filter(lambda x:x%2==0,numbers))
# print(even_numbers)

# # 18. Python Program to design a class ShoppingCart with methods to add_item(), remove_item(), and total_price()
# class ShoppingCart:
#     def __init__(self):
#         self.items = {}

#     def add_item(self, item, price):
#         self.items[item] = price

#     def remove_item(self, item):
#         if item in self.items:
#             del self.items[item]

#     def total_price(self):
#         return sum(self.items.values())

# cart = ShoppingCart()
# cart.add_item("Book", 200)
# cart.add_item("Pen", 50)
# cart.remove_item("Book")
#print(cart.total_price())

# Numpy
# import numpy as np
# arr=np.array([1,2,3,4])
# print(arr*2)

#Pandas
# import pandas as pd
# data = {'Name': ['A', 'B'], 'Marks': [85, 90]}
# df = pd.DataFrame(data)
# print(df)

#Matplotlib
# import matplotlib.pyplot as plt
# x=[1,2,3,4]
# y=[4,3,2,1]
# plt.plot(x,y)
# plt.show()

#Binary Search
# def binary_search(arr, key):
#     low = 0
#     high = len(arr) - 1

#     while low <= high:
#         mid = (low + high) // 2

#         # Check if key is present at mid
#         if arr[mid] == key:
#             return mid  # Found at index mid

#         # If key is greater, ignore left half
#         elif arr[mid] < key:
#             low = mid + 1

#         # If key is smaller, ignore right half
#         else:
#             high = mid - 1

#     return -1  # Key not found


# # Main program
# arr = [5, 10, 15, 20, 25, 30, 35, 40]
# key = int(input("Enter the element to search: "))

# # Perform binary search
# result = binary_search(arr, key)

# # Output result
# if result != -1:
#     print(f"Element found at index {result}")
# else:
#     print("Element not found in the list.")

# Dictionary comprehension
# squares = {x: x*x for x in range(1, 11)}
# print(squares)

# square=lambda x:x*x
# print(square(5))
# print(square(10))
# print(square(15))
# print(square(20))

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# number=int(input("enter the number:"))
# print(factorial(number))  

# grade=["c","D","A","A","B","B","A"]
# grade.sort()
# print(grade)

# class A:
#     value1="welcome to class A"
# class B:
#     value2="welcome to class B"
# class C(A,B):
#     value3="welcome to class C"
# c1=C()
# print(c1.value1)
# print(c1.value2)
# print(c1.value3)    

# Qustion Using matplotlib plot a comparison plot of following two expressions
# (assume data if any required)
# y = x2 + 2x vs z = sin(y)
# import numpy as np
# import matplotlib.pyplot as plt

# # Generate x values
# x = np.linspace(-10, 10, 400)  # 400 points between -10 and 10

# # Calculate y and z
# y = x**2 + 2*x
# z = np.sin(y)

# # Plotting
# plt.figure(figsize=(10, 6))

# # Plot y
# plt.plot(x, y, label='y = x^2 + 2x', color='blue')

# # Plot z
# plt.plot(x, z, label='z = sin(y)', color='green')

# # Add title and labels
# plt.title('Comparison of y = x^2 + 2x and z = sin(y)')
# plt.xlabel('x')
# plt.ylabel('Values of y and z')

# # Show legend
# plt.legend()

# # Show grid
# plt.grid(True)

# # Display the plot
# plt.show()

# Solve the following system of linear equations using the linalg module of
# NumPy. Also check correctness of the solution.
# 2x + 3y + z = 13
# x - y + 2z = 7
# 3x + 4y + z = 22
# import numpy as np
# A = np.array([
#     [2, 3, 1],
#     [1, -1, 2],
#     [3, 4, 1]
# ])
# B = np.array([13, 7, 22])
# X = np.linalg.solve(A, B)
# print(X)
# check = np.allclose(np.dot(A, X), B)
# print(check)

#Qus=Bubble sort
# def bubble_sort(arr):
#     n=len(arr)
#     for i in range(n):
#         swapping=False
#         for j in range(0,n-i-1):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#                 swapping=True
#         if not swapping:
#             break
#     return arr
# arr=[64,34,25,12,22,11,90]
# sorted_arr=bubble_sort(arr)
# print("sorted arr is:",sorted_arr)   

# Develop a program that analyzes a provided list to determine the
# frequency of each item and then displays the item that occurs most
# frequently.
# def find_most_frequent_item(lst):
#     frequency = {}  

#     for item in lst:
#         if item in frequency:
#             frequency[item] += 1
#         else:
#             frequency[item] = 1

#     most_frequent_item = max(frequency, key=frequency.get)
#     count = frequency[most_frequent_item]

#     print("Item frequencies:", frequency)
#     print(f"The most frequent item is '{most_frequent_item}' with {count} occurrences.")

# sample_list = [1, 2, 3, 2, 4, 2, 5, 1, 1, 1]
# find_most_frequent_item(sample_list)

# #Qus
# import numpy as np
# arr=np.array([1,2,3,4,5])
# result=np.all(arr)
# print(result)


# n = int(input("How many terms? "))
# a, b = 0, 1
# for _ in range(n):
#     print(a, end=" ")
#     a, b = b, a + b
# list=['abcd',786,2,23,'john',70.2]
# tinylist=[123,'Ram']
# print(list+tinylist)
