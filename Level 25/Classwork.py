#1
amount = int(input( "enter amount of numbers : " ))
number = []
for j in range(amount):
    while True:
        try:
            num = int(input(f"enter number {j + 1 } : " ))
            number.append(num)
            break
        
        except ValueError:
            print("Invalid input! Try again.")

print("list: ", number)


#2
tickets = int(input("how many tikets do you want to buy: "))
prices = []

for i in range(tickets):
    while True:
        try:
            age =int(input(f"Enter age of person {i + 1}: "))

            if age < 0:
                print("age can't be negative! try next time!")
                continue

            if age < 6:
                price =5
            elif age <17:
                price = 10
            else:
                price  = 15
            prices.append(price)
            break

        except ValueError:
            print("Invalid input! Enter a number.")

print("Ticket prices:")
for price in prices:
    print(price , "--> GEL")

print("total price: ", sum(prices), " GEL")