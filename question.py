# write a programe to count the even and odd digit in a number

# n = int(int(input("Enter a number: "))

# even = 0
# odd = 0

# while n > 0:

#     digit = n % 10
#     if digit % 2 == 0:
#         even = even + 1
#     else:
#         odd = odd +1
#     n = n // 10

# print( even)
# print(odd)

 

# n =(int(input("Enter a number: "))

# product = 1
# for a in n:
#     product = product * int(a)

# print(product)


# n = "786"
# small = 9
# for i in n :
#     if int(i) < small:
#         print(i)
#         small = int(i)
# print (small)


# n = int(int(input("enter a number"))
# remainder = n%2
# print(remainder)


# n = dict(int(input("enter a number"))
# print (type(n))

# n = int(int(input("enter a number"))
# m = int(int(input("enter a number"))
# greater = n>m
# print(greater)

# n = int(int(input("enter a number"))
# m = int(int(input("enter a number"))
# average = (n+m)/2
# print(average)
    
# n = int(int(input("enter a number"))
# square = n*n
# print(square)     
# 
# marks = int(input("Enter your marks")   
# print("Good afternoon",marks)               

# letter = ''' dear <|marks|>,
# # you are selected!
# # <|date|>'''

# latter1 = letter.replace ("<|marks|>","shreya").replace("<|date|>","28 nov 2026")
# print (latter1)

# marks = " shreya  is good girl"
# print(marks.find("  "))

# marks = " shreya  is good girl"
# print(marks.replace("  "," "))

# letter = "dear harry, \n\tthis python course is nice.\n thanks!"
# print(letter)

# marks = []
# f1 = int(input("enter student's marks"))
# marks.append(f1)
# f4 = int(input ("enter student's your marks"))
# marks.append(f4)
# f2 = int(input ("enter student's your marks "))
# marks.append(f2)
# f3 = int(input ("enter student's your marks"))
# marks.append(f3)
# marks.sort()
# print(marks)

# a = (2,3,5,"shreya")
# a[3] = "shrs"
# print[a]

# n = int(input("enter in a number"))
# for i in range (1,11):
#     print(f"{n}x{i}={n*i}")

# l= ["harry","sohan","sachin","shreya"]
# l2 = []
# for name in l:
#     if name.startswith("s"):
#         l2.append(name)
# print(l2)        

# n = int(input("enter a number"))
# for i in range(2,n):
#     if(n%i)==0:
#         print("number is not a prime number")
#     else:
#         print("number is a prime number")    

# i = 1
# while i<=100:
#     print(i)
#     i+=1

# i = 100
# while i >=1:
#     print(i)
#     i = i-1

# n = int(input("enter a number"))
# i = 1 
# while i<=10:
#     print(f"{n}x{i}={n*i}")
#     i=i+1


# l = [1,4,9,16,25,36,64,81,100]
# for i in l:
#     print(i)

# l = [1,4,9,16,25,36,64,81,100]
# idx = 0 
# while idx < len(l):
#     print(l[idx])
#     idx = idx+1


# n = (1,4,9,16,25,36,64,81,100)
# x=36
# while i<len(n):
#     if (n[i]) ==x:
#         print("found")
#         i =i+1

# def add(a,b):
#     return a+b
  
# addition = add(8,5) 
# print (addition)     

# def sum():
#     sum = 0
#     for i in range(1,10):
#         sum = sum+i
#         print(sum)


# def num(n):
#     print(id(num))    
#     return n+5
# print(id(num))
# n = int(input("enter the value: "))
# total = num(n)
# print(total,id(total))

# def num(n):
#     total = 0
#     count = 0
#     for i in n:
#         total = total + i
#         count = count+1
#     mean = total/count
#     return mean
# n = [1.3,4.5,6.8,3.4]
# print(num(n))

# def calfact(num):
#     fact = 1
#     for i in range (num,0,-1):
#         fact = fact * i
#     print(fact)  
# num = int(input("enter a number: "))      
# calfact(num)   
# 
# def name(first, last):
#     return first + last
# full = name("shreya","kodarkar")
# print (full)

# def calcpow(a):
#     return a*a
# expo = calcpow(8)
# print(expo)

# def cal(l,b):
#     area = l*b
#     peri = 2*(l+b)
#     return(area,peri)
# l = int(input("enter the value"))
# b = int(input("enter the value"))
# area, peri = cal(l,b)
# print (f" the area is {area}and perimeter is {peri}")

num = 5
def myFun():
    global num
    num = 10 

myFun()
print (num)

