import re
# s = "python 3.13"
# print(re.match(r"\d+",s))
# print(re.search(r"\d+",s))
# print(re.fullmatch(r"\d+",s))
# print(re.fullmatch(r"\d+", "2026"))

# print(re.fullmatch(r"[6-9]\d{9}", "9876543210"))

# pattern = r"[6-9]\d{0-9}"
# test = ["12346789","9830846201",]
# for i in test:
#     print(i,"->", bool(re.fullmatch(pattern,i)))   

# sent = "Order 12 costs 450 and order 7 costs 99"
# print (re.findall(r"\d+",sent))

# contact = "asha@yahoo.com today"
# m = re.match(r"(\w+)@(\w+)\.com (\w+)",contact)
# # if m:
# #     print(m.groups())
# # else:
# #     print("not found")    
# print(m[1])
# print(m[2])


# text = "10-20, 30-40"
# print(re.findall(r"\d+-\d+", text))
# print (re.findall(r"(\d+)-\d+",text))
# print(re.findall(r"(\d+)-(\d+)",text))
# print(re.findall(r"(?:\d+)-d+",text))

# turn = "too    many    spaces"
# print(re.sub(r"\s+"," ",turn))
# num = "abc123def45"
# print(re.sub(r"\d+","",num))
# pincode = "083821"
# print(re.fullmatch(r"\d{6}",pincode))

# word = "running and jumping while reading"
# print(re.findall(r"\b\w+ing\b", word))

# name = "Mr. Rao and Mrs. Sen met Ms. Das"
# print (re.findall(r"\b[Mr|Mrs]\w+", name))



text = '''shreya is a good girl
and i like to talk to her,
she is very sweet.'''
        

# line = set()
# count = 0
# with open ("sample.txt","r") as f:
#     # f.write(text)
#     for i in f:
#         if i in line:
#             count = count +1
#         else:
#             line.add(i)    
# print (count)
        
with open ("sample.txt","r") as f:
    content = f.read().lower()
print(content.count("and"))    