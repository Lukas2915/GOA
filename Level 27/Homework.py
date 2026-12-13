#2
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squar_numbers = list(map(lambda x: x ** 2, numbers))
print("Original numbers list: ", numbers)
print("Squar-numbers ** 2: ", squar_numbers)

#3
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

filter_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Original numbers list: ", numbers)
print("Filter even numbers list: ", filter_numbers)

#4
def calculator_sum(*args):
    total = sum(args)
    return total

print(calculator_sum(1, 35, 1, 61, 67, 67, 67))
print(calculator_sum(1, 2, 3, 4, 5, 6, 7, 8))

  
#5
def student_info(**kwargs):
    print("student info: ")
    print()

    for keys, values in kwargs.items():
        print(f"{keys}: {values}")

student = {
    "name": "Lukas",
    "username": "Shatski",
    "age": 16,
    "job": "developer"
}

student_info(**student)