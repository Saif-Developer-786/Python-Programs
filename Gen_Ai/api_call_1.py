import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1")
print(response.status_code)
print(response.text)

# USING FOR LOOP FOR MULTIPLE API RECORDS...

for i in range(3):
    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{i}")
    print(response.status_code)
    print(response.text)

def get_book():
    response = requests.get('https://potterapi-fedeperin.vercel.app/en/books')
    books = response.json()
    return books

var = get_book()
print(type(var))

print("\n"*4)
print(var)


response = requests.get("https://api.bigbookapi.com/search-books?query=books+about+wizards")
var = response.json()

if (response.status_code == 401) or (response.status_code == "401"):
    print(var["message"])


response =  requests.get("https://jsonplaceholder.typicode.com/users/1")
data = response.json()
print(data["name"])
print(data["email"])