# 1 https://www.codewars.com/kata/539ee3b6757843632d00026b/train/python
def capitals(word):
    upper_word = []
    for i in range (len(word)):
        if word[i].isupper():
            upper_word.append(i)
    return upper_word
            

# 2 https://www.codewars.com/kata/57cc981a58da9e302a000214/train/python
def small_enough(array, limit):
    return max(array) <= limit

# 3 https://www.codewars.com/kata/52f3149496de55aded000410/train/python
def sum_digits(n : int) -> int:
    total = 0
    for i in str(abs(n)):
        total += int(i)
    return total

# 4 https://www.codewars.com/kata/511f11d355fe575d2c000001/train/python
def two_oldest_ages(ages):
    top = []
    for i in (sorted(ages)[-2:]):
        top.append(i)
    return top

# 5 https://www.codewars.com/kata/5a3dd29055519e23ec000074/train/python
def check_exam(arr1, arr2):
    total = 0

    for i in range(len(arr1)):
        if arr2[i] == "" :
            total += 0
        elif arr1[i] == arr2[i] :
            total += 4
        else:
            total -= 1

    return max(0, total)


