def greet():
    print("Welcome To The Party....")
    return "Thank for your visit...."
greet()
print(greet())
print()
def numbers(x,y,z):
    print("The Addition of Given Numbers : ",x+y+z)
numbers(100,302,210)

# Defining function for help function

count=20
def attendance():
    """This Function is Used for Global Counting"""
    global count
    count=count+1
attendance()
attendance()
attendance()
attendance()
print(count)
print()
help(attendance)
print()

#Assingning a default value to argument

def add(num1,num2,num3=0,num4=0,num5=0):
    print("The Addition of Numbers : ",num1+num2+num3+num4+num5)
add(10,20)
def mul(num1,num2,num3=1,num4=1,num5=1):
    print("Multiplication of Numbers :",num1*num2*num3*num4*num5)
mul(23,44)
print()
def delivery(name,city="Pune"):
    print(f"{name} : {city}")
delivery("Saif")
print()
def calculate_price(price,tax=18):
    print(price+price*18/100)
p=int(input("Enter the Price more than 100 : "))
while p<100:
    p=int(input("Enter the Price more than 100 : "))
calculate_price(p)
print()

#Printing of n arguments at a time

def add(*n):
    print(f"Addition of Numbers : {sum(n)}")
add(1,2,3,4,5,6,67,7,8,8,33)
add(1,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,33)
add(1,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,33)
add(1,2,3,4,5,6,67,7,8,8,33,2,12,13,34,34,1,21)
add(1,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,33)
add(1,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,33)
add(1,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,331,2,3,4,5,6,67,7,8,8,3)
print()
def name(*arg):
    for i in arg:
        print(f"Welcome to the Club {i}")
name("Saif","Juned","Talha","Haider","Yaseen","Ali","Hasan","Hussain")
print()
def make_ticket(user,*tool,level="Read",expires="90 Days"):
    print(f"[TICKET] : {user} | {tool} | {level} | {expires}")
make_ticket("Saif","Github")
make_ticket("Juned","AWS")
make_ticket("Ali","Jira",expires=30)
make_ticket("Sumaiya","Git","JIra","AWS","Slack",level="Manager")
print()
# USE (* FOR TUPLE) AND USE (** FOR DICTIONARY)....
def make_ticket(user,*tool,level="Read",expires="90 Days",**details):
    print(f"[TICKET] : {user} | {tool} | {level} | {expires} | extra : {details}")
make_ticket("Saif","Git","JIra","AWS","Slack",level="Manager",department="cseds",collge="VIT")
