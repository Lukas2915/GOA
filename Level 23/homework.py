#2
numbers_list = []
for i in range(10):
    num = int(input(f"Please enter {i + 1}-th number: "))
    numbers_list.append(num)
    even_list= [num for num in numbers_list if num % 2 == 0]
print(f"numbers list --> {numbers_list}")
print(f"numbers even list --> {even_list}")

#3
words = ["apple", "banana", "tbilisi", "telavi", "saba"]

upper_words = [word.upper() for word in words]
capitalize_words = [word.capitalize() for word in words]

print(f"""
    {upper_words} --- `upper()`
    {capitalize_words} --- `capitalize()`
    
      """)

#4
try:
    num1 = int(input("Please enter first number: "))
    num2 = int(input("Please enter second number: "))
    
    result = num1 / num2 
    print("result --> ", result)
except ValueError:
    print(("ERROR 0010 - Enter only NUMBERS!"))
except ZeroDivisionError :
    print(("ERROR 0067 - You CANNOT devide by zero!"))

#5
try:
    age = int(input("Please enter your age: "))
    print(f"""
    in 5 year you'll be {age + 5}!
          """)
except ValueError:
    print ("ERROR 0010 - Enter only number")
except TypeError:
    print ("ERROR 0015 - TypeError!")
    