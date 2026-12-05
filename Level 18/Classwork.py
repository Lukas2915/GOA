# products = ['ball', 'gloves']
# colors = ['red', 'blue']
# for i in products :
#   for j in colors:
#     print(j, i)
# while True :
#     print("range products ")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
#1 https://www.codewars.com/kata/5715eaedb436cf5606000381/train/python
# You get an array of numbers, return the sum of all of the positives ones.

# Example [1, -4, 7, 12] => 1 + 7 + 12

def positive_sum(arr):
    total = 0
    for num in arr :        
        if num > 0 :
            total += num
    return total
    
    
    
#2 https://www.codewars.com/kata/515e271a311df0350d00000f/train/python
#     Complete the square sum function so that it squares each number passed into it
#     and then sums the results together.
# For example, for [1, 2, 2] it should return 9 because 

    
def square_sum(numbers):
    total = 0
    
    for number in numbers:
        total += number ** 2
            
    return total
numbers =  [ 1, 2, 2, ]
print(numbers)

#3 https://www.codewars.com/kata/54ff3102c1bad923760001f3/train/python
def get_count(sentence):
    total = 0
    for word in sentence :
        if word in "aeiou":
            total += 1        
    return total

sentence = "saba"

#4 https://www.codewars.com/kata/55908aad6620c066bc00002a/train/python
# Check to see if a string has the same amount of 'x's and 'o's. 
# The method must return a boolean and be case insensitive. The string can contain any char.
# Examples input/output:
# XO("ooxx") => true
# XO("xooxx") => false
# XO("ooxXm") => true
# XO("zpzpzpp") => true // when no 'x' and 'o' is present should return true
# XO("zzoo") => false

def xo(s):
    x_total = 0
    o_total = 0
    
    for word in s.lower():
        if word == "x":
            x_total += 1
        elif word == "o" :
            o_total += 1
    
    return x_total == o_total
s = "ooxx"
