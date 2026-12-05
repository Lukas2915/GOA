#2
def my_map(numbers, function):
    new_map = []
    
    for i in numbers:
        result = function(numbers)
        new_map.append(result)
    return new_map       

def multy (x) :
    return x * 2 
def squar (x) :
    return x ** 2


#3
def my_filter(numbers, function):
    new_map = []
    
    
#4
add = lambda x, y: x + y
#print(add(125, 215))
num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))

print(add(num1, num2))


#5
count = lambda word : len(word)
words = ["muther", "father", "GOA", "sister", "brother"]

for i in words:
    print(f"{i} - { count(i) } symbols")


#6
list_square2 = lambda x: x ** 2
numbers = []
for i in range(5):
    number = int(input(f"input number {i + 1}: "))
    numbers.append( number )
    print(f"{ number } --> {list_square2(number) } ")

for number in numbers:
    print(f"{ number } --> {list_square2(number) } ")
    
    
#7
maximum = lambda a, x : a if a > x else x
#print(maximum(15, 23))
numbers = []

for num in range(1, 3):
    number = (int(input(f"Enter Number {num}-th: "))) 
    #მე გადავწყვიტე 2 რიცხვი გამომეტანა forloop მაგრამ შეიძლებოდა 2 inpuy-ით
    numbers.append(number)
print(maximum(numbers[0], numbers[1]))
    
    
#7-7 ( me-8-ve )
words = ['apple', 'Napaleon', 'car', 'H2SO4', 'phone']

first_letter = lambda word: word[0]
result = []
for word in words:
    result.append(first_letter(word))

print(result)
result = list(map(lambda word: word[0], words))
print(result)