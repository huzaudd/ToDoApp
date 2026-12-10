password = input('please insert a password')

is_long_enough = len(password) > 7
contains_capitalize = any(char.isupper() for char in password)
contains_number = any(char.isnumeric() for char in password)

if is_long_enough and contains_capitalize and contains_number :
    print('strong password')
else:
    print('week password')