#1
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numbers2xd = []
numbers_filter = []

numbers2xd = list(map(lambda n : n ** 2, numbers))
numbers_filter = list(filter(lambda n: n % 2 != 0, numbers2xd))
print(numbers2xd)
print(numbers_filter)

#2 args
def calculate_total(*args):
    numbers2xd = list(map(lambda n: n ** 2, args))
    numbers_filter = list(filter(lambda n: n % 2 != 0, numbers2xd))
    return numbers_filter

result = calculate_total(1, 2, 3, 4, 5, 6, 7)
print(result)

#2 **kwargs
def squar(**kwargs):
    numbers = list(kwargs.values())
    numbers2xd = list(map(lambda n: n ** 2, numbers))
    return numbers2xd

result = squar(a=2, b=3, c=4 )
print(result)