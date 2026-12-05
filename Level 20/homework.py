#2 
fruits = {
 "apple",
 "watermelon",
 "orange",
 "strawbery",
 "banana",
 "pear"
}

new_fruit = input("Enter new fruit: ")
fruits.add(new_fruit)

print(fruits)

#3
students_list = {
"Lukas Shatski", "Ahmalat Kamorhabduliahman", "Luka Gurashvi",
"Giorgi Lukhava", "Nino Elisashvili"
}

student_search = input("Enter student OS: ")
if student_search not in students_list :
    print(f"Student {student_search} is not in the list!")
else :
    print(f"Student {student_search} is in the list!")
    
#4
numbers = {15, 16, 67, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
num = int(input("Please enter remove number: "))

if num not in numbers :
    print(f"This number are not in the list")
else :
    numbers.remove(num)
    print(f"{num} deleted from the numbers list")
    print(numbers)

#5
animals = {
    "lion", "elephant", "tiger",
    "wolf", "dog", "cat"
}

print(f"animal count: {len(animals)}")
print(f"animal list: {animals}")
print()
new_animal = input("Please enter new animal: ")
animals.add(new_animal)

print(f"animal count: {len(animals)}")
print(f"animal list: {animals}")

#6
colours = {
    "green", "blue", "yellow", "brown", "pink"
}
print(colours)
print()
new_colour1 = input("Please enter first new color: ")
new_colour2 = input("Please enter second new color: ")

if new_colour1 in colours or new_colour2 in colours:
    print("first or second colour are in the list!")
else :
    colours.add(new_colour1)
    colours.add(new_colour2)
    print()
    print("new colours list: ",colours)
    

#7 codewars - https://www.codewars.com/kata/57a5b0dfcf1fa526bb000118/train/python
def distinct(seq):
    result = []
    
    for num in seq:
        if num not in result:
            result.append(num)
            
    return result

#8 codewars - https://www.codewars.com/kata/57cc975ed542d3148f00015b/train/python
def check(seq, elem):
    for value in seq:
        if value == elem:
            return True
    
    return False

#9 codewars - https://www.codewars.com/kata/56676e8fabd2d1ff3000000c/train/python
def check(seq, elem):
    for value in seq:
        if value == elem:
            return True
    
    return False

#10 codewars - https://www.codewars.com/kata/53dc54212259ed3d4f00071c/train/python
def sum_array(a):
    sum_numbers = 0
    
    for num in a:
        sum_numbers += num
    
    return sum_numbers