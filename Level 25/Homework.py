#2
try:
    age = int(input("Please enter your age: "))

    if age <= 0 or age > 120:
        raise ValueError

except ValueError:
    print("Value Error! Please enter a valid age!")

else:
    print(f"your age is: {age}")
    print("age is valid!")

finally:
    print("program has finished!")
    
#3 
numbers = []

for _ in range(5):
    try:
        number = int(input("Please enter your number: "))
        
        numbers.append(number)
    except ValueError:
        raise ValueError("Invalid Value!")
    else:
        print(sum(numbers) / len(numbers))
    finally:
        print("Data verification is complete.")
        
#4
products = {
    "Laptop": 5,
    "Phone": 10,
    "Tablet": 3,
    "Headphones": 8,
}

def sell_product(product_name, quantity):
    if product_name not in products:
        raise KeyError("Product does not exsit")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0!")

    if quantity > products[product_name]:
        raise ValueError("Now enugh products in strock!")

    products[product_name] -= quantity

    print(f"Successfully sold {quantity} - {product_name}")


while True:
    try:
        product_name = input("Enter product name (or 'exit'): ")

        if product_name.lower() == 'exit':
            break

        quantity = int(input("Enter quantity: "))

        sell_product(product_name, quantity)

    except KeyError as e:
        print("Error:", e)
    except ValueError as e:
        print("Error:", e)
    else:
        print("Transaction comleted successfully")
    finally:
        print("Transaction finished")
        print("--------------------")



for product, quantity in products.items():
    print(f"{product}: {quantity}")