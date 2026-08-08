def print_receipt(oreders,subtotal,gst,total):
    
    print("\n" + "=" * 35)
    print("               CAFE RECEIPT")
    print("="*35)
    
    for name,price,quantity in oreders:
        item_total = price*quantity
        print(f"{name:<10} {price:<5} X {quantity:<3} ₹ {item_total:<5}")
        
    print("-"*35)
    
    print(f"{"Subtotal  :"} ₹{subtotal:.2f}")
    print(f"{"GST(5%)   :"} ₹{gst:.2f}")
    print(f"{"Total     :"} ₹{total:.2f}")
    
    print("="*35)
    print("      Thank You! Visit Again")
    print("="*35)
    
def save_receipt(orders,subtotal,gst,total):
    
    with open("recepit.txt", "a" , encoding="utf-8") as f:
        f.write("="*35 + "\n")
        f.write("CAFE RECEIPT\n")
        f.write("="*35 + "\n")
        
        for name,price,quantity in orders:
            item_total = price*quantity
            f.write(f"{name:<10} {price:<5} X {quantity:<3} ₹ {item_total:<5}\n")
            
        f.write("="*35 + "\n")
        f.write(f"Subtotal :  ₹{subtotal}\n")
        f.write(f"GST(5%)  :  ₹{gst}\n")
        f.write(f"Total    :  ₹{total}\n")
        f.write("="*35 + "\n\n")
        
    