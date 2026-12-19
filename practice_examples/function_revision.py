# DEFINING FUNCTION.....

def atm_instruction():
    print("Insert Your Card")
    print("Enter your Pin")
    print("Select Transaction")
    print("Enter amount")
    print("Transaction Successfull...")
    print("Visit Again...")
atm_instruction()
print()

def table():
    number=int(input("Enter any number"))
    for i in range(1,11):
        print(f"{number} * {i} = {number*i}")
table()
print()

# PARAMETER AND ARGUMENT......

def greet(name):
    print(f"Welcome to the Club : {name}...")
greet("Saif")
greet("Juned")
print()

def check_voting(age):
    if age>=18:
        print("You're Eligible to Vote")
    else:
        print("Not Eligible Sorry...")
check_voting(30)
check_voting(17)
print()

def get_tax_value():
    return 18
tax=get_tax_value()
print(f"Tax Rate : {tax}")
print()

def max_value():
    list=[100,20,102,304,4320]
    return max(list)
max_value_in_list=max_value()
print(max_value_in_list)
print()

def calculate_bill(price,quantity):
    return price*quantity
total=calculate_bill(500,25)
print(total)
print()

def calculate_percentage(obtained_marks,total_marks):
    return (obtained_marks/total_marks)*100
percentage=calculate_percentage(410,500)
print(f"You have acheived in 10 : {percentage}%...")
print()

def get_grade(marks):
    if marks>=90:
        return "A"
    elif marks>=75:
        return "B"
    elif marks >=50:
        return "C"
    else:
        return "D"
grade=get_grade(60)
print(f"You Have Assigned to {grade} Grade...")
print()

def calculate_cab_fare(km):
    base_fare=50
    per_km=5
    return base_fare+km*per_km
total_fare=calculate_cab_fare(10)
print("Your Total Fare : {total_fare}Rs..")
print()

def calculate_total(price,quantity):
    return price*quantity
def calculate_discount(total):
    if total>5000:
        return total*0.20
    elif total>2000:
        return total*0.10
    else:
        return total*0.5

total=calculate_total(100,20)
discount=calculate_discount(total)
final_bill=total-discount

print(f"Cart Total : Rs.{total}")
print(f"Discount : Rs.{discount}")
print(f"Final Bill : Rs.{final_bill}")
print()

def atm_withdrawal(balance,amount):
    if amount<=balance:
        return balance-amount
    else:
        return "Insufficient Balance"
remaining_balance=atm_withdrawal(1000,700)
print(f"Remaining Balance : {remaining_balance}")
remaining_balance=atm_withdrawal(1000,1200)
print(f"Remaining Balance : {remaining_balance}")
print()

# POSITIONAL ARGUMENTS....

def student(name,branch):
    print(f"Name : {name}")
    print(f"Branch : {branch}")
student("Saif","Cse(Data Science)")
print()

# KEYWORD ARGUMENTS....
def create_account(name,city,age,is_student):
    print(name,city,age,is_student)
create_account(name="Saif",age=18,city="Pune",is_student=True)

# DEFAULT ARGUMENT....

def delivery(name,city="Pune"):
    print(f"{name} : {city}")
delivery("saif")
delivery("Juned")
print()

# *ARGS(ARGUMENTS) ......

def order_food(*items):
    print("Your Order : ")
    for item in items:
        print(item)
order_food("Burger","Sandwich","Pizza","Chinese")

print()

def average_marks(*marks):
    return sum(marks)/len(marks)
average_marks(10,20,40,50,30,220,2)
average_marks(10,20,40,50,30,220,210,20,40,50,30,220,210,20,40,50,30,220,2)

print()

def cart_total(*prices):
    total=0
    for price in prices:
        total_bill=total+price
    return total_bill
print(cart_total(500,200,1020,30230,103220))

# *KWARGS(KEYWORD ARGUMENTS).....

def create_product(**details):
    for key,value in details.items():
        print(f"{key} : {value}")
create_product(
    name="Laptop",
    brand="HP",
    Stock=109,
    Rating=4.5
)

def hotel_booking(**details):
    for key,value in details.items():
        print(f"{key} : {value}")
hotel_booking(
    Name="Saif",
    Room="Deluxe AC",
    Members=2,
    Floor=7,
    Room_no=711
)
print()

def customer_order(customer,*items,**details):
    print(f"Welcome {customer}....")
    for i in items:
        print(f"Items Added to Cart : {items}")
    print("Other Details")
    for key,value in details.items():
        print(f"{key} : {value}")

customer_order(
    "Saif",
    "Pizza",
    "Burger",
    "Coke",
    Payment="UPI"
    Table=5
)
print()

def student_report(name,*marks,**details):
    print(f"Student Name : {name}")
    average_marks=sum(marks)/len(marks)
    print(f"Average Marks : {average_marks}")
    if average_marks>=40:
            print("Congrats You're Pass the Exam")
    else:
            print("Better Luck Next Time..You can do it!")
    print("Extra Details...")
    for key,value in details.items():
        print(f"{key} : {value}")

student_report("Saif",
               80,
               90,
               76,
               Branch="CSDS",
               Division="B")
