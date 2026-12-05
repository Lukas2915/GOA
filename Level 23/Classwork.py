# 1) შექმენით რიცხვების მასივი სახელად numbers სადაც გექნებათ მინიმუმ 10
# ნებისმიერი რიცხვი, თქვენი დავალებაა შექმნათ ახალი evens მასივი სადაც შემოკლებული for ციკლის დახამრებით ჩასვამთ ყველა ლუწ რიცხვს numbers მასივიდან, ასევე შექმენით 
# ეორე მასივი სახელად odd სადაც შემოკლებული for ციკლის დახმარებით ჩასვამთ ყველა კენტ რიცხვს numbers მასივიდან.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [number for number in numbers if number % 2 == 0]

odd = [number for number in numbers if number % 2 != 0]

print(evens)
print(odd)



try:
  print(len(3745))
except:
  print("Error")
finally:
  print("Save")