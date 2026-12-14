# def welcome():
#     print("welcome shreya")
# welcome()

# def greet():
#     print("hello")
# greet()

# def add_number(a,b):
#     print(a+b)
# add_number(10,20)

# def calculate_total(maths,science,english):
#     total = maths+science+english
#     print(total)
# calculate_total(80,20,30)    

# def add_numbers(a,b):
#     return a+b
# result = add_numbers(10,20)    
# print(result *2)

# def square_num(number):
#     return number*number
# n = square_num(4)
# print(n)

# def greet(name="student"):
#     print("hello",name)
# greet()
# greet("shreya")

# def tax(price , tax=18):
#     return price+tax/100

# a = tax(100,10) 
# print(a)   


# def student_details(name,age,city):
#     print(name,age,city)
# values = student_details("shreya",12,"bangalore")
# # print(values)    

# def palindrome(word):
#     total = " "
#     for i in word:
#         total= i +total
#     return(total)
# value = palindrome("1221")
# print(value)  

# def add (a,b):
#     result = a+b
#     return result
# print(add(10,2))

# def calculate (a,b):
#     total =a+b
#     difference = a-b
#     return total,difference

# print(calculate(1111111,4))

# def calculate (a,b):
#     return a+b, a*b
# total, product = calculate(1,2)
# print(total) 
# print(product) 

# def get_numbers():
#     return [10,20,30,40]
# numbers = get_numbers()
# print(numbers) 

# def get_dict():
#     return {"name":"anu", "age":"22","course":"bio"}
# student= get_dict()
# print(student["name"])    

# def calculate_square_and_cube(number):
#     def square(value):
#         return value **2
#     def cube(value):
#         return value **3
#     print("square:",square(number))
#     print("cube:",cube(number))    
# calculate_square_and_cube(3)


# def double(number):
#     return number*2

# def apply_to_list(functions,numbers):
#     result =[]
#     for number in numbers:
#         result.append(functions(number))  
#     return result 
# values = [1,2,3,4] 
# print(apply_to_list(double,values))      

# def my_decorator(func):
#     def wrapper():
#         print("hi shreya")
#         func ()
#         print("have a good day!")
#     return wrapper

# @my_decorator
# def name():
#     print("how r u?")
# name()    
            
# class Student:
#     pass
# s1 = Student()
# s2= Student()
# print(s1)


# class Student:
#     def __init__(self,name,marks):
#         self.name= name
#         self.marks=marks 
# s1= Student ("ravi",85)
# s2 = Student("asha",92) 

# print(s1.name,s1.marks)

# class Student:
#     def __init__(self,name):
#         self.name =name
#         # self.place = place
#     def greet(self):
#         print("hello,i m",self.name)
# s1 = Student("ravi")    
# s1.greet()

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def score(self):
        if self.marks >=90:
            return "a" 
        elif self.marks >=80:
            return "b"
        else:
            return "fail"   
s1 = Student("ravi",90)
print(s1.score())                  
