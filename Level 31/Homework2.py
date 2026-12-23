#codewars 7 Kye:
#1 https://www.codewars.com/kata/511f11d355fe575d2c000001/train/python
def two_oldest_ages(ages):
    return sorted(ages)[-2:]

#2 https://www.codewars.com/kata/5a3dd29055519e23ec000074/train/python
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