import colorama
from colorama import Fore, Back, Style, init

def menu():
    init(autoreset=True)
    print(Fore.GREEN + '''╔══════════════════════════════════════════════╗
║                                              ║
║        📚  LIBRARY MANAGEMENT SYSTEM  📚     ║
║                                              ║
╚══════════════════════════════════════════════╝''')

    print(Style.BRIGHT + Fore.CYAN + '''1. Add Book
2. View Book
3. Search Book
4. Register User
5. Issue Book
6. Exit ''')

def read_book():
    """This is the function to nearly read the file"""
    with open ("Book_Data.txt","r") as f:
        book_data=f.readlines()
    return book_data

def add_book():
        """This is add book function. It takes book id , book name , author name , quantity as input"""
        book_data=read_book()
        print(Fore.BLUE + "---ADD BOOK---")
        book_name=input("Enter Book Name :: ").strip().title()
        for i in book_data:
            if book_name in i:
                print(Fore.GREEN + "This Book Already Exists...")
                print(Fore.RED + "Terminating the Function Please Use Update Function....")
                return False 
        book_id= len(book_data) + 1
        
        # while True:      # BOOK ID KO AUTOMATIC GENERATE KAR LIYA AAB ISKI JARURAT NHI HAI.......
        #     book_id=input("Enter Book ID :: ").strip()
        #     if book_id.isdigit():
        #         book_id=int(book_id)
        #         break
        #     else:
        #         print(Fore.RED + "Inavlid Book ID Enter Only Numbers...")
        book_author=input("Enter Author Name :: ").strip().title()
        print(Fore.GREEN + "Book ID is :: ",book_id)

        error_message = Fore.RED + "Invalid Quantity Entered it must be Greater than 0"
        while True:
            book_quantity=input("Enter Quantity :: ").strip()
            if book_quantity.isdigit():
                if int(book_quantity) > 0:
                    book_quantity=int(book_quantity)
                    break
                else:
                    print(error_message)
            else:
                print(error_message)
        print(Fore.YELLOW + f'{"BOOK ADDED SUCCESFULLY..... " : ^100}')

       
        #     file.write(f"{book_id} , {book_name} , {book_author} , {book_quantity} \n")

def view_book():
    print(Fore.BLUE + "---Available Books---")
    with open("Book_Data.txt","r") as f:
        book_data = f.readlines()    
        if len(book_data) == 0:
            print(Fore.RED + "There is no Book in DataBase to View")
        else:
            for i in book_data:
                i = i.replace("\n", "")
                i = i.split()
                if len(i)>=4:
                    print(Fore.CYAN + f"Book Id : {i[0]} | Book Name : {i[1]} | Book Author : {i[2]} | Book_Quantity : {i[-1]} ")

def search_book():
    book=input(Fore.CYAN + "Enter a Book Name : ").strip().title()
    book_data=read_book()
    for i in book_data:
        if book in i:
            print(Fore.GREEN + "Book Founded : ",book)
            if book not in i:
                print(Fore.RED + "Sry No Book Found of This Name")
        
if __name__=="__main__": # IF WE WRITE THIS IN ANY TEXT THIS WILL NOT RUN IN ANOTHER MODULE WHEN WE IMPORT THIS MODULE IN THAT MODULE......
    while True:
        menu()
        choice=input("Enter your Choice Between 1 to 6 :: ")
        if choice=="1":
            add_book()
        elif choice=="2":
            view_book()
        elif choice=="3":
            search_book()
        elif choice=="4":
            print(Fore.BLUE + f"Choice = Register User")    
        elif choice=="5":
            print(Fore.BLACK + f"Choice = Issue Book")    
        elif choice=="6":
            print(Fore.YELLOW + Style.BRIGHT + "THANK FOR USING OUR SYSTEM...VISIT AGIN")
            break
        else:
            print(Fore.RED + "Invalid Choice Entered .....")
