import openpyxl
import os
import time 
import uuid

from rich.console import Console
console = Console()
from pyfiglet import figlet_format
from getpass import getpass


from rich.progress import track
from datetime import datetime
from rich.table import Table


'''=========================================================================
                        INITIALIZATION BASIC FUNCTIONS                                      
   =========================================================================='''


file_name = "bank_info.xlsx"

bank_name = figlet_format("SAIF BANK")




'''=========================================================================
                          EXCEL FILE CREATION                                      
   =========================================================================='''




def create_excel_file():

   '''This function creates excel file named bank_info.xlsx . If it does not exists.... AND WE USE OS MODULE TO SEE IF FILE EXISTS OR NOT.'''
   
   if not os.path.exists(file_name):
      
      wb = openpyxl.Workbook()
      sheet = wb.active

      sheet.title = "Bank Records"

      headers = ["Account No." , "Name",	"PIN", "Transaction ID", "Transaction Type","Amount" ,
               "Previous Balance",	"Current Balance", "Date-Time"]
      
      sheet.append(headers)

      wb.save(file_name)
      wb.close()
      console.print("[bold cyan] Exxel Database Created Successfully[/bold cyan]")

    # SOME ANOTHER METHODS
   #  for i in range(1,10):
   #      sheet.cell(row=1,column=i).value="Saif"





'''=========================================================================
                          PROGRESS BAR FUNCTIION                                      
   =========================================================================='''


def progress_bar(val=1):

   for _ in track(range(val), description="Processing..."):
    time.sleep(1)





   '''=========================================================================
                          CREATE ACCOUNT FUNCTION                                      
   =========================================================================='''



def create_account():

   console.print("\n[bold cyan]Create Account[/bold cyan]")

   name = input("Enter Your Name : ")

   acc_no = input("Enter Your Account Number : ")

   if not acc_no.isdigit() or len(acc_no) != 12:
      err_msg("Account Number")
      return
   
   if acc_no == "exists":
      pass

   pin = getpass("Create Your 4 Digit PIN : ")

   if len(pin) != 4 or not pin.isdigit():
      err_msg("PIN")
      return

   try:
      opening_bal = float(input("Enter Your Opening Balance : "))

      if opening_bal < 0:
         err_msg("Opening Balance")
         return
      
   except ValueError:
      err_msg("Value Entered")
      return
   
   transaction_id = str(uuid.uuid4())[:8]

   previous_balance = "0.0"

   current_balance = opening_bal

   date_time = curr_date()

   wb = openpyxl.load_workbook(file_name)
   sheet = wb.active

   sheet.append([acc_no,name,pin,transaction_id,"Opening",opening_bal,previous_balance,current_balance,date_time])
   
   wb.save(file_name)
   wb.close()

   progress_bar(5)
   print()

   console.print("[bold yellow] Account Created Successfully!!! [/bold yellow]")





   '''=========================================================================
                          LOGIN ACCOUNT FUNCTION                                      
   =========================================================================='''





def login():

   console.print("[bold yellow] LOGIN [/bold yellow]")

   acc_no = input("Enter Your Account Number : ")

   pin = getpass("Enter Your 4 Digit PIN : ")

   wb = openpyxl.load_workbook(file_name)
   sheet = wb.active

   for row in sheet.iter_rows(min_row=2 , max_col=3 , values_only=True):

      if (row[0] == acc_no) and (row[2] == pin) :
         user_name = row[1]
         break

   wb.close()

   print("Verifying Account....")

   progress_bar(5)
   print()

   console.print(f"[bold green] LOGIN SUCCESSFULL..[/bold green]")

   console.print(f"Welcome [purple] {user_name} [/purple]")
   print()

   sub_menu(acc_no)

   print("[bold magenta] Thank You Visit Again [/bold magenta]")




   '''=========================================================================
                          GET CURRENT BALANCE                                      
   =========================================================================='''



def get_balance(acc_no):

   wb = openpyxl.load_workbook(file_name)
   sheet = wb.active

   current_balance = None

   for row in sheet.iter_rows(min_row=2,values_only=True):

      if str(row[0]) == str(acc_no): 
         current_balance = row[7]

   wb.close()
   return current_balance 




   '''=========================================================================
                          GET USER NAME AND PIN                                      
   =========================================================================='''



def get_user_details(acc_no):

   wb = openpyxl.load_workbook(file_name)
   sheet = wb.active

   name = None

   pin = None

   for row in sheet.iter_rows(min_row=2,values_only=True):

      if str(row[0]) == str(acc_no):
         name = row[1]
         pin = row[2]
         break

   wb.close()
   return name,pin 





'''=========================================================================
                          ERROR MESSAGE FUNCTION                                      
   =========================================================================='''

def err_msg(error):

   console.print(f"[bold red] Invalid {error} Try Again...[/bold red]")






'''=========================================================================
                          DATE AND TIME FUNCTION                                     
   =========================================================================='''


def curr_date():

   '''This function returns current date and time in the format of DD-MM-YYYY HH:MM:SS'''

   now = datetime.now()
   formatted_1 = now.strftime("%d/%m/%Y %H:%M:%S")

   return formatted_1





   '''=========================================================================
                          CHECK BALANCE FUNCTION                                      
   =========================================================================='''




def check_balance(acc_no):

   current_balance = get_balance(acc_no)
   
   console.print(f"[bold magenta] Your Current Balance is : ₹{current_balance} [/bold magenta]")
   print()





   '''=========================================================================
                          DEPOSIT MONEY FUNCTION                                      
   =========================================================================='''





def deposit_money(acc_no):

   print()

   console.print("[bold yellow] DEPOSIT MONEY [/bold yellow]")

   try:
      deposit_amount = float(input("Enter Amount to Deposit : "))

      if deposit_amount <= 0:
         err_msg("Deposit Amount")
         return
      
   except ValueError:
      err_msg("Value Entered")
      return

   previous_balance = get_balance(acc_no)

   new_balance = previous_balance + deposit_amount

   name , pin = get_user_details(acc_no)

   if name is None:
      console.print("[red]Seems Data is corrupted name and pin doesn't exists but account does.[/red]")
      return

   transaction_id = str(uuid.uuid4())[:8]

   date_time = curr_date()

   wb = openpyxl.load_workbook(file_name)
   sheet = wb.active

   sheet.append([acc_no,name,pin,transaction_id,"Deposit",deposit_amount,previous_balance,new_balance,date_time])

   wb.save(file_name)
   wb.close()

   print("Depositing Money....")

   progress_bar(5)

   console.print(f"[bold green] ₹{deposit_amount}[/bold green] [green]Deposited Successfully[/green]")

   console.print(f"New Balance: [bold blue]₹{new_balance}[/bold blue]")
   print()





   '''=========================================================================
                          WITHDRAW MONEY FUNCTION                                      
   =========================================================================='''




def withdraw_money(acc_no):

   console.print("[bold yellow] WITHDRAW MONEY [/bold yellow]")

   previous_balance = get_balance(acc_no)

   try:
      withdraw_amount = float(input("Enter Withdrawal Amount : "))

      if withdraw_amount <= 0:
         err_msg("Withdrawal Amount")
         return
      
   except ValueError:
      err_msg("Value Entered")
      return

   if withdraw_amount > previous_balance:
      console.print("[bold red] Insufficient Balance [/bold red]")
      return

   new_balance = previous_balance - withdraw_amount

   name , pin = get_user_details(acc_no)

   transaction_id = str(uuid.uuid4())[:8]

   date_time = curr_date()

   wb = openpyxl.load_workbook(file_name)
   sheet = wb.active

   sheet.append([acc_no,name,pin,transaction_id,"Withdraw",withdraw_amount,previous_balance,new_balance,date_time])

   wb.save(file_name)
   wb.close()

   console.print("Processing Withdrawal [yellow]...[/yellow]")

   progress_bar(5)

   console.print(f"[bold green] ₹{withdraw_amount}[/bold green] [green] Withdrawn Successfully[/green]")

   console.print(f"Remaining Balance : [bold blue] {new_balance} [/bold blue]")





   '''=========================================================================
                          TRANSACTION HISTORY FUNCTION                                      
   =========================================================================='''






def transaction_history(acc_no):

   wb = openpyxl.load_workbook(file_name)
   sheet = wb.active

   table = Table(title = "Transaction History ")

   table.add_column(" Transaction ID ")
   table.add_column(" Type ")
   table.add_column(" Amount ")
   table.add_column(" Previous ")
   table.add_column(" Balance ")
   table.add_column(" Date ")

   found = False

   for row in sheet.iter_rows(min_row=2, values_only=True):

      if str(row[0]) == str(acc_no):

         found = True

         table.add_row(
            str(row[3]),
            str(row[4]),
            f"₹{row[5]}",
            f"₹{row[6]}",
            f"₹{row[7]}",
            str(row[8])
         )

   wb.close()

   if found:
      console.print(table)

   else:
      err_msg("Input No Transaction Found")



   
   

   '''=========================================================================
                          FOR LOGIN ACCOUNT SUB MENU FUNCTION                                      
   =========================================================================='''





def sub_menu(acc_no):

   while True:
      console.print("""BANKING OPTIONS
      1. Check Balance
      2. Deposit Money
      3. Withdraw Money
      4. Transaction History
      5. Logout
      """)

      choice = input("Enter Choice : ")

      if choice == "1":
         check_balance(acc_no)

      elif choice == "2":
         deposit_money(acc_no)

      elif choice == "3":
         withdraw_money(acc_no)

      elif choice == "4":
         transaction_history(acc_no)

      elif choice == "5":
         break

      else:
         err_msg("Choice")



   

'''=========================================================================
                        MAIN PROGRAM 
   ============================================================================'''





if __name__ == "__main__":

   create_excel_file()

   while True:
      console.print(f"[green]{bank_name}[/green]")
      print()

      console.print("[bold cyan]Welcome to Saif Banking System..[/bold cyan]")

      print("""1. Create Account
2. Login
3. Exit""")
      
      print()

      choice = console.input("[bold purple]Enter your Choice :: [/bold purple]")

      if choice == "1":
         create_account()

      elif choice == "2":
         login()

      elif choice == "3":
         break

      else:
         err_msg("Choice")

