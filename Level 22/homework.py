#2
phone = {
    "brand": "Samsung",
    "model": "Galaxy A36 5G PRO",
    "price": 1100,
    "color": "Awesome Lavender",
    "storage": "256GB",
    "ram": "8GB",
    "is_5g": True }
print()

new_phone = {
    "brand": "Samsung",
    "model": "Galaxy A36 5G",
    "price": 900,
    "made" : "Korea",
    "storage": "128GB",
    "ram": "8GB",
    "is_8g": False }

print("First phone:")
for key, value in phone.items() :
    print( f"  {key}: {value}" )

print("\nSecond phone:")
for key, value in new_phone.items() :
    print( f"  {key}: {value}" )
    
#3
game = {
    "name": "Minecraft Java",
    "genre": "sandbox",
    "developer": "Mojang",
    "created": 2009,
    "platform": "PC"
}
game.update({
    "mode": "Survival" ,
    "online": True ,
    "rating": 10
})
print(game)


#4
countries = {
    "Georgia": "Tbilisi",
    "France": "Paris",
    "Germany": "Berlin",
    "Japan": "Tokyo",
    "Italy": "Rome" }

for country, capital in countries.items():
    print(f"{country} --> {capital}")

print()
print(f"Capital of Georgia: {countries["Georgia"]}")


#5 

scores = {"Lukas"  : 99.99,    
           "Saba"  : 70, 
           "Gio"   : 53,
           "Kote"  : 87,
           "Nino"  : 69 }

for student, score in scores.items():
    if score >= 80 :
        print("the best students : ",student,score, " #score")
print()
print("score list ->  ")
print(scores)