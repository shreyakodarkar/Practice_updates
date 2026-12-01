# # create a function to sum, create a function to check even num and create a fun to chech the largest of three numbers

# # Q1. 

# # def add(a,b):
# #     return a+b
# # result = add(10,20)
# # print(result)

# # # Q2.
# # def fun(n):
# #     if n%2==0:
# #         return "even"
# #     else:
# #         return "odd"
# # result = fun(8)
# # print(result)

# # Q3.
# # def fun(a,b,c):
# #     if a>=b and a>=c:
# #         return "a is greater"
# #     elif b>=c and b>=a:
# #         return " b is greater"
# #     else:
# #         return "c is great"
# # result = fun(40,10,50)
# # print(result)

# # to create a fun that accepts list and to find sum of it

# # def sum_list(number):
# #     total = 0
# #     for i in number:
# #         total = total+i
# #     return total
    
# # print(sum_list([1,2,3,4,5]))   

# # create a recursive fun to calculate a factorial
# def fact(n):
#     if n == 0:
#         return 1
#     return n*fact(n-1)
# n = int(input("enter the number"))
# # print (fact(n))
 

#to check the palindrome 

# def palindrome(n):
#     total = " "
#     for i in n:
#         total = i + total
#     return (total)
# print(palindrome("mum")) 

# def add (a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# def div(a,b):
#     return a/b

# print (add(5,4))
# print (div(10,2))


# def cal(a,b):
#     return a+b,a-b,a*b,a/b
# values = cal(50,10)
# add, sub, mul, div = values
# print(add)

# def display_student(**kwargs):
#     result = " "
#     for key,value in kwargs.items():
#         result = result + f" {key}:{value}\n"    
#     return result
# details = display_student (name ="shreya", age=21, city="karwar")
# print(details)        

# def num(*args):
#     total = 0
#     for i in args:
#         total = total +i 
#     return (total)
# values = num(1,2,3,4)   
# print(values)

# def greet (name = "shreya "):
#     print ("hello ", name )
# greet (" hi")

# def sim_int(p, r = 4, t=1):
#     return (p*r*t)/100
# print(sim_int(1000))
# print (sim_int (100,r=10))

# def check(n):
#     if n<=1:
#         return "retry"
#     for i in range (2,n):
#         if n%i==0:
#             return "not a prime number"
        
#     return "is prime num"
# print(check(8))

def fact(n):
    total = 1 
    for i in range (1,n+1):
        total = total * i
    return total
print(fact(5))