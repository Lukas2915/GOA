#1
def add(a, b):
    return a + b

def mullt(a, b,  func):
    return func(a, b) * 2
result = 0
print(result, " old")
result = mullt(14, 84, add)
print(result, " new")
