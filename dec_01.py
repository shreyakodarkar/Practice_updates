# def count_vowels(text):
#     vowels = 0
#     for i in text.lower():
#         if i in "aeiou":
#             vowels = vowels + 1
#     return vowels
# print(count_vowels("shreya"))

# def get_student():
#     student = {"name": "shreya","age": 22,"course":"bsc"}
#     return student

# result = get_student()  
# print(result)


# def get_min_max(numbers):
#     max = numbers[0]
#     min = numbers[0]
#     for i in numbers:
#         if i > max:
#             max = i
#         if i < min:
#             min = i    
#     return max,min        

# high , low = get_min_max([10,7,9,11,7])
# print(low)

# def calculate_square(number):
#     def square(value):
#         return value * value
#     return square(number)

# print (calculate_square(6)) 

# def cal_num(a,b):
#     def add():
#         return a+b
#     def multiply():
#         return a*b
#     return add(), multiply()
# total = cal_num(2,3)
# print(total)
    
# def format_name(first , second):
#     def name():
#         return (first + " "+second).upper()
#     return name()
# full_name = format_name("shreya","kodarkar")
# print(full_name)


# def check_number(number):
#     def div():
#         if number %5==0:
#             return "divisible by 5"
#         else:
#             return "not divisible by 5"
#     return div()

# num = check_number(2)
# print(num)

# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b

# def calculate(operation, a,b):
#     return(operation(a,b))

# print(calculate(add,10,20))  

# def sum_to(n):
#     if n==0:
#         return 0
#     return n + sum_to(n-1)

# print(sum_to(4))

# def fact(n):
#     if n ==0:
#         return 1
#     return n *fact(n-1)

# print (fact(2))

def num(n):
    if n == 0:
        return 0
    return (n% 10)+ num(n//10)

print(num(5))    