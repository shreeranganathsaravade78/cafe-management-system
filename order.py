from menu import display_menu,get_item

def take_order():
    orders = []
    
    while True:
        display_menu()
        
        item_no = int(input("Enter item number (0 to finish) :"))
        
        if item_no ==0 :
            break
            
        item = get_item(item_no)
        
        if item:
            name,price = item
            quantity = int(input(f"Enter Quantity for {name}:"))
            orders.append((name,price,quantity))
            print(f"{quantity} {name}s added successfully.\n")
            
        else:
            print("Invalid Item Number!")
            
    
    return orders