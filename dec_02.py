# create a calculator using match function

# num1 = int (input("enter a number: "))
# operator = input(" enter a operator +,_,*,/: ")
# num2 = int (input("enter a number: "))

# match operator:
#     case "+":
#         print(num1 +num2)
#     case "-":
#         print(num1-num2)
#     case "*":
#         print(num1*num2)
#     case "/":
#         if num2==0:
#             print("zero division error")
#         else:
#             print(num1/num2)     

# Q2.  
# n = int(input("enter the number"))
# num = 0
# n = int(input("enter the number:"))
# while n != 0:
#     num = num + n
#     n = int(input("enter the number"))

# print(num)





# n = int(input("enter the student marks: "))

# if n >= 90:
#     print("outstanding")
# elif n >= 80 and n<=90:
#     print("excellent")    
# elif n >= 60 and n<=80:
#     print("pass")
# else:  
#     print(" fail")


# different approach :
# use while loop

# to find greatest of 3 
a = 1 
b = 2
c = 3

# def greater(a,b,c):
#     if a >= b and a>=c:
#         return "a"
#     elif b>=a and b>=c:
#         return "b"
#     else:
#         return "c"
    
# a = greater(10,20,30)
# print(a)
          
    
# from f to celsius
# c/5 = (f-32)/5 >>>>>>> c = 5*(f-32)/9 >>>>for f to c viceversa       
# 
# def f_C(f):
#     return 5*(f-32)/9
# f = int(input("enter the number"))
# c = f_C(f)
# print(f"{round(c,2)} deg celsius")

# def pattern(n):
#     if (n==0):
#         return 
#     print("*"*n)
#     pattern(n-1)
# pattern(3)

# def say_Hello():
#     print("hello")

# def my_decorator(fun):
#     def wrapper():
#         print("starting")
#         fun()
#         print("finish")
#     return wrapper    

# @my_decorator
# def name():
#     print("hello")
# name()          


# def greet_decorator(fun):
#     def wrapper():
#         print("good morning!")
#         fun()
#         print("have a nice day")
#     return wrapper  

# @greet_decorator
# def name():
#    print("shreya")

# name()



# multiplication table:
# n = int(input("enter a number : "))
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")
    
# sum of even numbers
# even = 0
# for i in range(1,101):
#     if i%2 == 0:
#         even = even +i
# print(even)

# pattern printing
# n = int(input("enter the number: "))
# for i in range(1,n+1):
#     print("*"*i)

# n = 12345
# total = 0
# while n>0:
#     n = n//10
#     count = count +1
# print(count)   
# 
# 
# palindrome using while loop:
# n = 121
# palindrome = 0
# while n > 0:
#     num = n%10
#     palindrome = palindrome *10 + num
#     n = n //10
#     if n == palindrome :
#         print("palindrome")
#     else:
#         print("not a palindrome") 

def num (n):
    if n<2:
        return "not a prime number"
    for i in range(2,n):
        if n%i ==0 :
            return "not a prime number"
        else:
            return "is a prime number"

a = num(10)
print(a) 
