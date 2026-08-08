
# Dictionary containing menu items
# Format is item_number : (item_name, price)

menu = {
    1: ("Coffee", 80),
    2: ("Tea", 40),
    3: ("Burger", 150),
    4: ("Pizza", 250),
    5: ("Sandwich", 120),
    6: ("French Fries", 100)
}


def display_menu():
    # display menu
    print("\n========== CAFE MENU ==========")

    for item_no,(name,price) in menu.items(): #tuple unpacking and using
        print(f"{item_no}. {name:<15} - ₹{price}") # name:<13 this is for format specification
        
    print("0. Finish Order")
    print("===============================\n")



def get_item(item_no):
    return menu.get(item_no)
