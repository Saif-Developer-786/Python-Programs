# CSV FILE READING.......

import csv

# with open("students.csv","r") as file:
#     data=csv.reader(file)

#     for row in data:
#         print(row)

# SKKING HEADER OR ANY ROW.........    

# with open("students.csv","r") as file:
#     data=csv.reader(file)
#     next(data)

#     for row in data:
#         print(row)

# ACCESSS SPECIFIC ROWS..........

with open("students.csv","r") as file:
    data=csv.reader(file)
    next(data)

    for row in data:
        print(row[1])