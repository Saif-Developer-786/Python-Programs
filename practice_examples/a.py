# import of specific function only from the file....

from b import greet_1,greet_2
greet_1()
greet_2()
print()

# Alias giving nickname to import file and function which is going to be .....

import password_checker_utils as saif
result=saif.check_password_strength()
print("Password Strength :: ",result)
print()


from b import greet_1,greet_2 as gt1,gt2
gt1()
gt2()
