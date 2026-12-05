#1    შექმენით person ობიექტი სადაც გექნებათ განთავსებული მინიმუმ 5 თქვენთვის 
# სასურველი კუთვნილება, შემდგომ ტერმინალში გამოიტანეთ მთლიანი ობიექტი, 
# მარტო keys, მარტო values და შემდგომ აბსოლიტურად ყველა key და value (.items())

# person ობიექტი (dictionary) მინიმუმ 5 კუთვნილებით
person = {
    "name": "Lukas",
    "age": 16,
    "city": "Tbilisi",
    "king": "King Tamar",
    "Number": "67 Aura"
 }
print("\n All person :  ")
print(len(person))

print("\n Only keys :  ")
print(person.keys())

print("\n Only values:")
print(person.values())

print("\n TOTAL key:value:")
print(person.items())


#2   შექმენით ობიექტი სახელად book, მასში გქონდეთ მინიმუმ 5 კუთვნილება, თქვენი დავალებაა,
# რომ ამ ობიექტში შეცვალოთ რაიმე 2 კუთვნილება და დაამატოთ კიდევ 2 ახალი კუთვნილება,
# ასევე წაშალეთ რაიმე ერთი კუთვნილება ობიექტიდან, საბოლოოდ ტერმინალში გამოიტანეთ მთლიანი ობიექტი.

book = {
    "title": "Fahrenheit 451",
    "Autor": "Ray Bradbury",
    "year": 1951 ,
    "pages": "500+",
    "epic?": "of course"
}

print("Book Info :  ")
print(book)

book[ "pages" ] = 350
book[ "epic" ] = "total epic"

book[ "Autor_Two" ] = "Ray Bla-bla-bla"
book[ "Autor_Country" ] = "USSR"

del book["year"]
print("\n Total :  ")
print(book) 