#1 codewars https://www.codewars.com/kata/57356c55867b9b7a60000bd7/train/python

def basic_op(operator, value1, value2):
    #your code here
    if operator == '*':
        return value1 * value2
    
    elif operator == '-':
        return value1 - value2
    
    elif operator == '+':
        return value1 + value2
    
    elif operator == '/':
        return value1 / value2

#2 codewars https://www.codewars.com/kata/57eadb7ecd143f4c9c0000a3/train/python
def abbrev_name(name):
    
    first, second = name.split(" ")
    return f"{first[0].upper()}.{second[0].upper()}"

name = "Lukas Shatski"

#3 codewars https://www.codewars.com/kata/555086d53eac039a2a000083/train/python
def lovefunc( flower1, flower2 ):
    first_even = flower1 % 2 == 0
    second_even = flower2 % 2 == 0
    return first_even != second_even
