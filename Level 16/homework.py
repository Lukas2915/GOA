# 2
def check_number(num) :
    if num > 0 :
        result = "positive"
    elif num < 0 :
        result = "negative"
    else :
        result = "zero"
    return result
numm = int(input("plese enter your number: "))
print(check_number(numm))

#3
def calculate_sum(number):
    totall = 0
    for i in range(1, number + 1):
        totall += i

    return totall
print(calculate_sum(5))

#4
def calculator(num1, num2, func):
    if func == ("/"):
        return num1 / num2
    elif func == ("+"):
        return num1 + num2
    elif func == ("-"):
        return num1 - num2
    elif func == ("*"):
        return num1 * num2 
    else :
        raise TypeError("Type Error!")
print(calculator(15, 25, "/"))

#5 
def password_checker(passwords):
    password = str(passwords)
    min_symbols = 8
    min_num = 1
    min_letter = 1

    if len(password) <= min_symbols:
        return "error: your password is short!"

    if not any(char.isdigit() for char in password):
        return False

    if not any(char.isalpha() for char in password):
        return False

    return True

passwords = "password2415"
print(password_checker(passwords))