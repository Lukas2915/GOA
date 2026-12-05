# CodeWars 7kyu:
#2) https://www.codewars.com/kata/566fc12495810954b1000030/train/python
def nb_dig(n, d):
    numbers = []
    dublet = 0

    for num in range(n + 1):
        numbers.append(num ** 2)
        dublet += str(num ** 2).count(str(d))
    return dublet

#3) https://www.codewars.com/kata/545a4c5a61aa4c6916000755/train/python
def gimme(input_array):
    sort_array = sorted(input_array)
    array = sort_array[len(input_array) // 2 ]
    return input_array.index(array)

#4) https://www.codewars.com/kata/511f11d355fe575d2c000001/train/python
def two_oldest_ages(ages):
    top = []
    for i in (sorted(ages)[-2:]):
        top.append(i)
    return top

#5) https://www.codewars.com/kata/5b180e9fedaa564a7000009a/train/python
def solve(s):
    upper = sum(1 for x in s if x.isupper())
    lower = sum(1 for x in s if x.islower())
    
    return s.lower() if upper <= lower else s.upper()

# 6) https://www.codewars.com/kata/54ff0d1f355cfd20e60001fc/train/python
def factorial(n):
    result = 1
    if n < 0 or n > 12 :
        raise ValueError("Number is invalid")
        
    for num in range(1, n + 1):
        result *= num
        
    return result


# CodeWars 6kyu:
# 7) https://www.codewars.com/kata/514b92a657cdc65150000006/train/python
def solution(number):
    total = 0
    for num in range(number):
        if num % 3 == 0 or num % 5 == 0 :
            total += num
    return total

#8) https://www.codewars.com/kata/5264d2b162488dc400000001/train/python
def spin_words(sentence):
    words = sentence.split()
    result = []

    for word in words:
        if len(word) >= 5:
            result.append(word[::-1] )
        else:
            result.append(word)

    return " ".join(result)