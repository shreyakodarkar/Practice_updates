# Print numbers from 1 to 50.
# Print all even numbers from 1 to 100.
# Calculate the sum of numbers from 1 to n.
# Calculate the factorial of a given positive integer.
# Print the multiplication table of a given number.
# Count the number of vowels in a string.
# Count how many times a given character appears in a string.
# Find the largest number in a list without using max().
# Find the smallest number in a list without using min().
# Calculate the sum of all numbers in a list.
# Count the number of positive, negative, and zero values in a list.
# Reverse a string using a loop.
# Check whether a string is a palindrome using a loop.
# Find a target value in a list and use break when it is found.
# Use a loop's else clause to print a message when a target value is not found.
# Display the index and value of every item using enumerate().
# Combine two lists of names and marks using zip().
# Print a right-angled triangle pattern using nested loops.
# Find all pairs of values from two lists using nested loops.
# Remove duplicate values from a list while preserving the original order, without using set().


# 1)
# for i in range(51):
#     print(i)

# 2)
# for i in range(101):
#     if i%2==0:
#         # print(i)

# 3)
# n = int(input("enter the number: "))
# count = 0
# for i in range(1,n):
#     count = count + i
# print(count)    

# 4)
# n = int(input("enter the number: "))
# factorial = 1
# for i in range (1,n+1):
#     factorial = factorial * i
# print(factorial)

# 5)
# n = int(input("enter the number: "))
# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")

# 6)
# word = "shreya is good girl"
# vowels = 0
# for ch in word:
#     if ch in "aeiou":
#         vowels = vowels + 1
# print(vowels)

# 7)
# word = "i like myself"
# count = 0
# for ch in word:
#     if ch in "i":
#         count =count +1
# print(count)

# 8)
# num = [1,2,3,6,4,5,]
# large = num[0]
# for i in num:
#     if i>large:
#         large = i
# print(large)        

# 9)
# num = [10, 9,8,7,6,5]
# small = num[0]
# for i in num:
#     if i < small:
#         small = i
# print(small)

# 10)
# n = [10,20,60,30]
# count = 0
# for i in n:
#     count = count + i
# print(count)

# 11)
# n = [10,22,-33,44,0,55]
# for i in n:
#     if i > 0:
#         print("positive")
#     elif i < 0:
#         print("negative")
#     else:
#         print("zero")  

# 12)
# word = "shreya"
# result = " "
# for i in word:
#     result = i + result
# print(result)    

# 13)
# word = "maam"
# palindrome = " "
# for i in word:
#     palindrome = i + palindrome
# print(palindrome)

# n = [10,15,30,50,11]
# for i in n:
#     if i==15:
#         break
# print(i)    

# n = [10,20,30,40,50]
# for i in n:
#     if i==35:
#         break
# else: 
#     print("number not found")        

# num = [2,3,4,5,6,8]
# for i, v in enumerate(num , start =1):
#     print(i,v)

# lis_1 = ["shreya","shweta","prachi"]
# lis_2 = [15,39,77]
# for i, n in zip(lis_1,lis_2):
#     print (i,n)

# # right angled triangle
# n = int(input("enter the number"))
# for i in range(1,n+1):
#     for j in range(i):
#         print("*", end = " ")
#     print()    

# n = [10,20,30,40,20,40,50]
# duplicate = []
# for i in n:
#     if i not in duplicate:
#         duplicate.append(i)
# print(duplicate)        

# import requests
# url = "https://jsonplaceholder.typicode.com/posts"
# r = requests.get(url+"/1")
# print(r.url)
# print(r.text)
# print(r.ok)
# print(r.content)
# print(r.elapsed)
# print(r.encoding)
# print(r.status_code)
# print(r.json())
# print(r.raise_for_status)

# r=requests.post(url,json={"title":"hello","body":"My post","usedId":1})
# print(r.status_code)
# print(r.json())

# r = requests.put(url+"/1",json ={"title":"hello",})
# print(r.status_code)
# print(r.json())

# r = requests.patch(url + "/1", json={"title":"hi","body":"My post","usedId":1})
# print(r.status_code)
# print(r.json())

# r = requests.delete(url+"/1")
# print(r.status_code)

# r = requests.head(url+"/1")
# print (r.headers)


try:
    r = request.get("url",timeout=5)
    r.raise_for_status()
except request.exception.timeout: 
    print("server too slow")
except request.exception.connectionerror:
    print("network problem")
except request. exceptions.httpError as e:
    print("bad status:" e.response.status_code)
except requests.exceptions.requestexception as e :
    print("other error",e)               