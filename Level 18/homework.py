#1 https://www.codewars.com/kata/582cb0224e56e068d800003c/train/python
#Nathan loves cycling.
# Because athan knows it is important to stay hydrated,
# he drinks 0.5 litres of water per hour of cycling.

# You get given the time in hours and you need to
# return the number of litres Nathan will drink, rounded down.

time = 2
def litres(time):
    litres = int(time / 2 )

    return print(litres)

#2 https://www.codewars.com/kata/555086d53eac039a2a000083/train/python
# Timmy & Sarah think they are in love, but around where they live, 
# they will only know once they pick a flower each. 
# If one of the flowers has an even number of petals and 
# the other has an odd number of petals it means they are in love.
# Write a function that will take the number of petals
# of each flower and return true if they are in love and false if they aren't.

first_even = ()
second_even = ()

def lovefunc( flower1, flower2 ):
    first_even == flower1 / 2 == 0
    second_even == flower2 / 2 == 0
    return first_even and second_even
    
#3) https://www.codewars.com/kata/5583090cbe83f4fd8c000051/train/python
#Given a random non-negative number, you have to return the digits
# of this number within an array in reverse order.

def digitize(n):
    digit = []
    if n > 0 :
        for num in reversed(str(n)) :
            digit.append(int(num))
    elif n == 0 :
        digit = [0]
        
        return digit
    
# 4) https://www.codewars.com/kata/546e2562b03326a88e000020/train/python
def square_digits(num):
    str_num = str(num) # გადაგვყავს სტრინგებში
    result = "" # ცვლადი სადაც დავამატებთ შედეგს 
    
    # str_num ზე for loop ით გადავლა რადგან შევეხოთ ყველა რიცხვს 
    for digit in str_num:
        squared = int(digit) ** 2 # აქ ხდება str ს int ად გადაცევა და შემდეგ კვადრატში აყვანა
        result += str(squared)  # რიცხვის დამატება result ცვლადში  
        
    return int(result) 

# 5) https://www.codewars.com/kata/52fba66badcd10859f00097e/solutions/python
def disemvowel(string_):
    total = ""
    for char in string_ :
        if char.lower() not in "aeiou":
            total += char
    return total