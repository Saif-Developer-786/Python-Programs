# # import os 

# # var=os.path.exists(r"C:\Users\SAIF JAMADAR\OneDrive\Desktop\all vs code projects\Build_projects\Banking_App\self_bank\a.py")
# # print(var)

# from rich.console import Console

# console = Console()

# console.print("[green]Login Successfull[/green]")
# console.print("[bold cyan]Current Balance: ₹5000[/bold cyan]")



# from pyfiglet import figlet_format

# # library to format oue=r py bank baneer ..........................

# var=figlet_format("SAIF BANK")

# console.print(f"[green]{var}[/green]")



# import emoji 

# print(emoji.emojize(":bank:"))
# print(emoji.emojize(":credit_card:"))
# print(emoji.emojize(":money_bag:"))
# print(emoji.emojize(":dollar_banknote:"))


# from getpass import getpass

# pin = getpass("Enter PIN: ")
# print(type(pin))
# print(pin)


# from pwinput import pwinput
# pin = pwinput("Enter PIN: ", mask="*")
# print(pin)

# from rich.progress import track
# import time 

# for _ in track(range(20), description="Processing..."):
#     time.sleep(0.03)

# import uuid
# print(uuid.uuid4())

# def progress_bar(val=1):
#    for _ in track(range(val), description="Processing..."):
#     time.sleep(1)

# progress_bar(1)



from datetime import datetime

now = datetime.now()

# Format: DD/MM/YYYY HH:MM:SS
formatted_1 = now.strftime("%d/%m/%Y %H:%M:%S")
print("Formatted 1:", formatted_1) 
# Output: 02/11/2026 23:05:43


