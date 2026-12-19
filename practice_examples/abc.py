import colorama
from colorama import Fore, Back, Style, init
with open("Book_Data.txt","r") as f:
    book_data = f.readlines()    
    if len(book_data) == 0:
        print(Fore.RED + "There is no Book in DataBase to View")
    else:
        for i in book_data:
            i = i.replace("\n", "")
            i = i.split()
            if len(i)>=4:
                print(Fore.CYAN + f"Book Id : {i[0]} Book Name : {i[1]}  Book Author : {i[2]} Book_Quantity : {i[-1]} ")
            # else:
            #     print(Fore.RED + "Invaild information")