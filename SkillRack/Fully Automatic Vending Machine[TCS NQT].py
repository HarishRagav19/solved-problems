menu = {
    "Coffee": [
        "Espresso Coffee",
        "Cappuccino Coffee",
        "Latte Coffee"
    ],
    "Tea": [
        "Plain Tea",
        "Assam Tea",
        "Ginger Tea",
        "Cardamom Tea",
        "Masala Tea",
        "Lemon Tea",
        "Green Tea",
        "Organic Darjeeling Tea"
    ],
    "Soups": [
        "Hot and Sour Soup",
        "Veg Corn Soup",
        "Tomato Soup",
        "Spicy Tomato Soup"
    ],
    "Beverages": [
        "Hot Chocolate Drink",
        "Badam Drink",
        "Badam-Pista Drink"
    ]
}

order = 'T'
item_no = 4

order_name = ''
if order.lower()=='t':
    order_name = 'Tea'
elif order.lower()=='c':
    order_name = 'Coffee'
elif order.lower()=='s':
    order_name = 'Soups'
elif order.lower()=='b':
    order_name = 'Beverages'
else:
    order_name = None

if order_name == None:
    print("Invalid")
else:
    try:
        print(f"Enjoy your {menu[order_name][item_no-1]}")
    except IndexError:
        print("Invalid")

