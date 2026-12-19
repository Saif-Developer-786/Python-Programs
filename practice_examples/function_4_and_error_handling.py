def banner():
      print("-"*50)
      print(" CALCULATOR APP ")
      print("1. Add")
      print("2. Sub")
      print("3. Exit")
      print("-"*50)

while True:
   banner()

   choice=int(input("Enter Choice between 1 to 3 : "))
   if choice==3:
       break


# TRY AND EXCEPT FUNCTION AND ERROR HANDLING
while True:
    try:
        number=int(input("Enter number : "))
        result=100/number
        print(result)
        break
    except ValueError:
        print("Please Enter Only Number")
    except ZeroDivisionError:
        print("Number Can't be Zero")









