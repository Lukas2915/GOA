
#1) https://www.codewars.com/kata/57356c55867b9b7a60000bd7/train/python
# Your task is to create a function that does four basic mathematical operations.
# The function should take three arguments - operation(string/char), value1(number), value2(number).
# The function should return result of numbers after applying the chosen operation.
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


#2) https://www.codewars.com/kata/57eadb7ecd143f4c9c0000a3/train/python
# Write a function to convert a name into initials. This kata 
# strictly takes two words with one space in between them.
# The output should be two capital letters with a dot separating them.
# It should look like this:

# Sam Harris => S.H
# patrick feeney => P.F

name = "Lukas Shatski"
def abbrev_name(name):
    
    first, second = name.split(" ")
    return f"{first[0].upper()}.{second[0].upper()}"


#3) https://www.codewars.com/kata/555086d53eac039a2a000083/train/python
def lovefunc( flower1, flower2 ):
    first_even = flower1 % 2 == 0
    second_even = flower2 % 2 == 0
    return first_even != second_even
