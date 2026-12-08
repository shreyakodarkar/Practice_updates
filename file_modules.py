
lines = ("i am vvery happy ,\n" 
"and i liked today it was fun,\n"
"and enjoyed it")
with open ("data.txt", "r+") as f:
#     count = 0
#     for i in f:
#         count =count + 1
# print(count)
    # data = f.write(lines)
    # print(data)
    # data_01 = f.readlines()
    # print (len(lines))

    # text = f.read()
    # words = text.split()
    # # print(words.count("and"))
    # # print (len(words))
    #  print(f.readlines)
    # number = 1 
    # for i in f:
    #     print(f"{number}: {i.strip()}")
    #     number = number+1

    # text = f.readlines()
    # print(text)
    # longest = max(text,key = len)
    # print(longest)

   text = f.readline()
   for letter in f:
       if letter.startswith("a"):
           print(letter)
    



    
    