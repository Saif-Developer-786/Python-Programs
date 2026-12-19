# f=open("results.txt")
# data=f.read()
# f.close()

# # TO HANDLE FILENOTFOUNDERROR....
# try:
#      f=open("results.txt")
#      data=f.read()
#      print(f"File 1 :\n{data}")
#      f.close()
# except FileNotFoundError:
#     print("File Not Found...")

# print()

# try:
#     f=open("C:\\Users\\Admin\\Desktop\\all vs code projects\\test\\practice.txt")
#     f=open(r"C:\Users\Admin\Desktop\all vs code projects\test\practice.txt")
#     data_1=f.read()
#     print(f"File 2 : \n{data_1}")
#     f.close()
# except FileNotFoundError:
#     print("File Not Found....")
# print()
# print(data,data_1)

# print()
# f=open("C:\\Users\\Admin\\Desktop\\all vs code projects\\test\\practice.txt")
# data_2=f.read(4)
# print(data_2)
# f.close()
# print()

# f=open("results.txt")
# d=f.readline()
# print(d)
# d=f.readline()
# print(d)
# d=f.readline()
# print(d)

# print()

# try:
#      f=open("results.txt")
#      data=f.read()
#      print(f"File 1 :\n{data}")
#      f.close()
# except FileNotFoundError:
#     print("File Not Found...")
# finally:
#     f.close()

# print()

# f=open("results.txt")
# print(f.read(5))
# f.seek(3)
# print(f.read(1))
# print(f.tell())
# f.close()

# print()

# f=open("xyz.txt",mode="w")
# f.write("Saif")
# f.close()

# print()

# # ADDING MORE TEXT IN FILE....

# f=open("xyz.txt")
# data=f.read()
# print(data)
# f.close()

# f=open("xyz.txt",mode="w")
# f.write(data.upper())
# f.write("\nJamadar")
# f.close() 

# print()

# f=open("xyz.txt",mode="w")
# data=f.read()
# pos=data[3]
# f.write()

# print()

# # ADDING NEW TEXT TO ANOTHER FILE
# f=open("xyz.txt")
# data=f.read()
# f.close()
# pos=data.find("\n")
# print(data)
# print(pos)

# f=open("results.txt",mode="w")
# f.write(data[0:pos])
# f.write("This is the new line\n")
# f.write(data[pos+1:])
# f.close()

# # ADDING MULTIPLE LINE IN FILES....

# print()

# f=open("Students.txt",mode="w")
# f.write("Saif\n")
# f.write("Juned\n")
# f.write("Ali\n")
# f.close()

# print()

# students=["Saif\n","Juned\n","Ali\n"]
# f=open("Students.txt",mode="w")
# f.writelines(students)
# f.close()

# APPEND FUNCTION ADD TEXT AT THE END....
# f=open("Students.txt",mode="a")
# f.write("Sneha")
# f.close()

# #CONTEXT MANAGER....
# print()

# with open("Students.txt",mode="a") as f:
#     f.write("Sneha")

# r+ mode .....
# with open("Students.txt",mode="r+") as f:
#     print(f.read())
#     f.write("\nSneha")s

# w+ mode.....

with open("Students.txt",mode="w+") as f:
    f.write("Rahul\nAmit")
    f.seek(0)
    print(f.read())
     