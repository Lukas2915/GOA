 #append()
fruits = ["apple", "banana"]
fruits.append("orange")
# ["apple", "banana", "orange"]


 #clear()
numbers = [1, 2, 3]
numbers.clear()


 #copy()
numbers = [1, 2, 3]
new_numbers = numbers.copy()


 #count()
numbers = [1, 2, 2, 3, 2]
numbers.count(2)
# 3


 #extend()
a = [1, 2]
a.extend([3, 4])
# [1, 2, 3, 4]


 #index
fruits = ["apple", "banana", "orange"]
fruits.index("banana")
# 1

 
 #insert
numbers = [1, 2, 4]
numbers.insert(2, 3)
# [1, 2, 3, 4]


 #pop()
numbers = [10, 20, 30]
numbers.pop()
# deleted (30) 


 #remove()
numbers = [10, 20, 30, 20]
numbers.remove(20)
# [10, 30, 20]


 #reverse()
numbers = [1, 2, 3]
numbers.reverse()
# [3, 2, 1]


 #sort()
numbers = [3, 1, 2]
numbers.sort()
# [1, 2, 3]

numbers.sort(reverse=True)
# [3, 2, 1]


#len()
numbers = [10, 20, 30, 40]
print(len(numbers))
# 4 