# # def second_largest(nums):
# #     unique = sorted(set(nums))
# #     if len(unique) < 2:
# #         return None
# #     return unique [-2]


# # print(second_largest([1,2,3,3,4,5]))


# # def find_duplicates(lst):
# #     seen = set()
# #     duplicates = set()
# #     for i in lst:
# #         if i in seen:
# #             duplicates.add(i)
# #         else:
# #             seen.add(i)    
# #     return duplicates

# # print(find_duplicates([1,2,3,4,4,]))

# # def remove_duplicates(lst):
# #     return set(lst)
# # print(remove_duplicates([1,2,3,4,4,]))

# # def remove_duplicates(lst):
# #     seen = set()
# #     result = []
# #     for i in lst:
# #         if i not in seen:
# #             seen.add(i)
# #             result.append(i)
# #     return result   

# # print(remove_duplicates([1,2,3,4,2,1])) 

# # def rotate_left(lst,k):
# #     if not lst:
# #         return lst   
# #     k = k % len(lst) 
# #     return lst[k:] + lst[:k]
# # print(rotate_left([1,2,3,4,5], 2))


# # def max_min(nums):
# #     if not nums:
# #         return None
# #     smallest =nums[0]
# #     largest = nums[0]
# #     for n in nums:
# #         if n<smallest:
# #             smallest = n 
# #         elif n > largest:
# #             largest = n 
# #     return smallest,largest 
# # print(max_min([1,2,3,4,5]))


# # def power(x,n):
# #     if n == 0:
# #         return 1
# #     if n<0:
# #         return 1/power(x,n)
# #     return x * power(x,n-1)

# # print(power(4,5))


# # Write a function with a default argument for a greeting message.

# def greet(a, name="shreya"):
#     return f" {a} {name}"
# a = greet("hi")
# # print(a)




# file = open("file.txt","r") 

with open ("file.txt","w") as f:
    f.write("hello")
