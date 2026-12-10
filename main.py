
# import requests
# url = "https://api.github.com/users/octocat"



# reponse = requests.get("url",timeout=5)
# data = reponse.json()

# print("name:", data["name"])
# print("public repos:" , data )

with open ("sample.txt", "r") as file:
    print (file.tell())
    file.read(5)
    print(file.tell())
    file.seek(0)

    # handling error :
    try: 
        with open ("missing.txt","r") as f:
            print(f.read())  
    except FileNotFoundError:
        print("file has not been found")
    except PermissionError:
        print ("permission denied")        
    



