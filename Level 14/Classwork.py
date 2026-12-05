

num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
total = 0

for i in num:
    total += i ** 2

print("Sum of squares is", total)


# 2. Sum of even and odd numbers

num = [3, 7, 12, 5, 22, 9, 11, 4, 21, 13, 16]

even_sum = 0
odd_sum = 0

for i in num:
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print("Even numbers sum:", even_sum)
print("Odd numbers sum:", odd_sum)




count = int(input("Enter your number: "))

number = []

for i in range(count):
    num = int(input(f"Enter {i + 1} number: "))
    number.append(num)

print("Your numbers are:", number)

maximum = number[0]
minimum = number[0]

for i in range(1, count):
    if number[i] > maximum:
        maximum = number[i]

    if number[i] < minimum:
        minimum = number[i]

print("Maximum:", maximum)
print("Minimum:", minimum)



n = int(input("Enter student's number: "))
scores = []

for i in range(n):
    while True:
        score = int(input(f"Input student's {i + 1} score: "))

        if 0 <= score <= 100:
            scores.append(score)
            break
        else:
            print("ERROR! Enter score from 0 to 100")

passed = 0
failed = 0

for score in scores:
    if score >= 60:
        passed += 1
    else:
        failed += 1

average = sum(scores) / len(scores)

print("Scores:", scores)
print("Passed:", passed)
print("Failed:", failed)
print("Average score:", average)