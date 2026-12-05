#2 
fruits = ("apple", "banana", "strawbery", "MANGO", "watermelone", "orange")

print (f"""
firt's element {fruits[0]}
second element {fruits[2]}
thirtd element {fruits[-1]}
""")


#3
students_list = ("Lukas Shatski", "Napaleon Bonapart", "Anatoli Karpov", "Avtandil Gabelaia", "Luka Gurashvili")
students_check = input("please enter student OS :  ")

if students_check not in students_list :
    print("Invalid student name!")
else :
    print (f"{students_check} is in students list")
    
    
#4
numbers = (5, 2, 8, 5, 3, 5, 9, 2,)

check_number = int(input("Enter a number: "))

count_number = numbers.count(check_number)
index_number = numbers.index(check_number) if check_number in numbers else -1

print(f"number {check_number} appears {count_number} times. ")
print(f"first appearance index:  {index_number} ")


#5
cities = ("Tbilisi", "Batumi", "Mosciv", "Paris", "London", "Kutaisi")

print(" First three cities : ", cities[:3])

print(" Last three cities : ", cities[-3:])

print(" Full tuple : ", cities)