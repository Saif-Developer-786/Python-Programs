# # from main import *
# # print(help(add_book))
# # print(help(read_book))
# def read_book():
#     with open("Book_Data.txt","r") as f:
#         book_data=f.readlines()
#     return book_data

# def view_book():
#     book_data=read_book()
#     if len(book_data)==0:
#         print("THere is no book in datan=base to view")
#     else:
#         for i in book_data:
#             i=i.replace("\n","")
#             i=i.split()
#             print(f"Book ID : {i[0]} | Book Name : {i[1]} | Book Author : {i[2]} | Quantity : {i[3]}")
# view_book()





    # if len(book_data) == 0:
    #     print(Fore.RED + "There is no Book in DataBase to View")
    # else:
    #     for i in book_data:
    #         i = i.replace("\n", "")
    #         i = i.split()
    #         print(Fore.CYAN + f"Book Id : {i[0]} Book Name : {i[1]}  Book Author : {i[2]} Book_Quantity : {i[-1]} ")



def read_book():
    with open("Book_Data.txt","r") as f:
        book_data=f.readlines()
    return book_data

def search_book():
    book=input("enter a book name : ").strip().title()
    book_data=read_book()
    for i in book_data:
        if book in i:
            print("Book Founded : ",book)
            book_id=len(book_data) + 1
            print(f"book_author : {i[2]}")
            print(f"Quamtity : {i[3]}")
            if book not in i:
                 print("Sry no book found")

search_book()

# def register():
#     book_data=read_book() 
#     book_id=len(book_data) + 1
#     print("Book_ID : ",book_id)
#     user_name=input("Enter User Name : ").strip().title()
#     mobile_number=int(input("Enter User Mobile Number : "))
#     if len(mobile_number)==9:
#         print(mobile_number)
#     print("User Registration Successfully..........")

# register()