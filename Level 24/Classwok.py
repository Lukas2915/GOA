# 1) https://www.codewars.com/kata/54edbc7200b811e956000556/train/python 
                                       # (.count() მეთოდი არ გამოიყენოთ)
def count_sheeps(sheep):
#     true = 0 
#     false = 0
    total = 0 
    for i in sheep:
        if i == True:
            total += 1

#         elif i == False:
#             false += 1
    return total

# 2) https://www.codewars.com/kata/5648b12ce68d9daa6b000099/train/python
def number(bus_stops):
    people = 0
    #[x, y], [a, b], [z, w] 
    #return [x-y] + [a-b] + [z-w] 
    for i in bus_stops:
        people += i[0] - i[1]
    return people

# 3) https://www.codewars.com/kata/5813d19765d81c592200001a/train/python
def dont_give_me_five(start,end):
    total = 0
    for i in range(start, end + 1):
        if "5" not in str(i):
            total += 1 
    return total

# 4) https://www.codewars.com/kata/545a4c5a61aa4c6916000755/train/python
def gimme(input_array):
    sort_array = sorted(input_array)
    array = sort_array[len(input_array) // 2 ]
    return input_array.index(array)