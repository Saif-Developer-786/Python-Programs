# CSV FILE READING AND EXECUTING IT..........

import csv

# with open("students_sample.csv","r") as file:
#     data=csv.reader(file)
#     for i in data:
#         print(i)

# EXXECUTE SPECIFIC ROW FROM CSV FILE........

# with open("students_sample.csv","r") as file:
#     data=csv.reader(file)
#     for row in data:  
# # ALL ELEMENTS IN LIST IN STRING DATA TYPE..........
#         if row[0]=="1005":
#             print(row)

# ERROR DEKHNE KE LIYE PRINT STATEMENT RANDOM JAGAH DALE AUR DEKHE PRINT HO RAHA HAI YA NHI.........

# AGAR 1 ROW DELETE KARNA HOO THO ......

# with open ("students_sample.csv","r") as file:
#     data=csv.reader(file)
#     for row in data:
#         if row[2]=="Python":
#             print(row[1])

# with open ("students_sample.csv","r") as file:
    # data=csv.reader(file)
    # for row in data:
    #     count=0
# 
#         if count==0:
#             count=count+1
#             continue
#         else:
#             print(row[1])

# TOTAL FEES CALCULATING WITH DATA................

# total=0
# with open("students_sample.csv","r") as file:
#     data=csv.reader(file)
#     next(data)
#     for row in data:
#         total=total+int(row[4])
#     print("Total Fees Collected :",total)


# CSV INWRITER MODE............

# with open("Write.csv","w",newline="") as file:
#     data=csv.writer(file)

#     data.writerow("saif")
#     data.writerow("Juned")
#     data.witerow("Ali")

# WRITING 40000 LINES AT A TIME........

# with open("Write.csv","w",newline="") as file:
#     data=csv.writer(file)

#     for i in range(10000):
#        data.writerow(["Name","Class","Language"])
#        data.writerow(["Saif",12,"Python"])
#        data.writerow(["Juned",9,"C"])




with open("Write.csv","w",newline="") as file:
    data=csv.writer(file)

    for i in range(100):
       data.writerow(["Name","Class","Language"])
       data.writerow(["Saif",12,"Python"])
       data.writerow(["Juned",9,"C"])
       data.writerow(["Ali",5,"Error"])
       data.writerow(["Talha",7,"Error"])

  
# SPECIFIC ROW PRINT KARNE HO THO............


with open("error_students.csv","w",newline="") as file:
    data=csv.writer(file)
    with open("Write.csv","r")as file:
        reader=csv.reader(file)
        for row in reader:
            if len(row)==3 and row[2].title()=="Error":
                data.writerow(row)
            

