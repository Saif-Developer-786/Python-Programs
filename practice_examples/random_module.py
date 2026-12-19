# Import of extraoridinary library from gogle

import random

while True:
    print(random.randint(1,10))

    dice=random.randint(1,6)
    print(dice)
    students=["Saif","Juned","Ali","Talha","Haider"]
    print(random.choice(students))
    var=int(input("Enter vale==1 : "))
    if var==1:
        break